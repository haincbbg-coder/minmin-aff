"""Read-only affiliate API adapters. No browser sessions or publication endpoints."""
from datetime import datetime, timezone, timedelta
from decimal import Decimal
import accounts_aff
import os, hashlib, hmac, json, time, re
from urllib.parse import urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler

VN = timezone(timedelta(hours=7))
CONFIG = {
    'shopee': ('SHOPEE_APP_ID','SHOPEE_SECRET','SHOPEE_ACCOUNT'),
    'tiktok': ('TIKTOK_APP_KEY','TIKTOK_SECRET','TIKTOK_ACCOUNT','TIKTOK_CREATOR_TOKEN')
}


def settings(site):
    return [os.getenv('MINMIN_'+k, '').strip() for k in CONFIG[site]]


def accounts():
    found={}
    for site in CONFIG:
        creds=settings(site)
        if all(creds):
            found[site,creds[2]]=(creds,False)
    for x in accounts_aff.load():
        creds=[x['app'],x['secret'],x['account']]
        if x['site']=='tiktok':
            creds.append(x['token'])
        found[x['site'],x['account']]=(creds,x.get('auto',False))
    return found


def status():
    return [dict(site=s,account=k,auto=auto) for (s,k),(_,auto) in accounts().items()]


class Direct(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def post(url, body, headers):
    req = Request(url, data=body, headers={'Content-Type':'application/json', **headers}, method='POST')
    try:
        with build_opener(Direct()).open(req,timeout=20) as response:
            raw=response.read(10_000_001)
            if len(raw)>10_000_000:
                raise ValueError()
            data=json.loads(raw,parse_float=str)
    except Exception:
        raise ValueError('Không đọc được sàn. Kiểm tra mạng, quyền API hoặc hạn token. Chưa cập nhật sổ.') from None
    if not isinstance(data,dict) or data.get('errors') or str(data.get('code',0))!='0' or not isinstance(data.get('data'),dict):
        raise ValueError('Sàn từ chối yêu cầu. Kiểm tra quyền Affiliate, tài khoản và phiên bản API.')
    return data['data']


def pack(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode()


def shopee(creds,kind,query,start,end,cursor,page):
    app,secret,_=creds
    if kind=='offers':
        name='productOfferV2'
        args='keyword:'+json.dumps(query,ensure_ascii=False)+',page:'+str(page)+',limit:50'
        fields='itemId productName shopName priceMin ratingStar commissionRate commission sales productLink offerLink'
        info='hasNextPage'
    else:
        name='conversionReport'
        args='purchaseTimeStart:%d,purchaseTimeEnd:%d,limit:100' % (start,end-1)
        if cursor:
            args+=',scrollId:'+json.dumps(cursor)
        fields='conversionId purchaseTime utmContent netCommission orders{orderStatus items{itemId}}'
        info='hasNextPage scrollId'
    body=pack({'query':'{'+name+'('+args+'){nodes{'+fields+'} pageInfo{'+info+'}}}'})
    ts=str(int(time.time()))
    sig=hashlib.sha256((app+ts).encode()+body+secret.encode()).hexdigest()
    res=post('https://open-api.affiliate.shopee.vn/graphql',body,
             {'Authorization':f'SHA256 Credential={app},Timestamp={ts},Signature={sig}'})[name]
    info=res['pageInfo']
    token=None
    if info['hasNextPage']:
        token=str(page+1) if kind=='offers' else info['scrollId']
        if not token:
            raise KeyError('scrollId')
    return res['nodes'],token


def tiktok(creds,kind,query,start,end,cursor,page):
    app,secret,_,token=creds
    path='/affiliate_creator/'+('202405/open_collaborations/products/search' if kind=='offers' else '202410/orders/search')
    params=dict(app_key=app,timestamp=str(int(time.time())),page_size='20' if kind=='offers' else '100')
    if cursor:
        params['page_token']=cursor
    body=pack(({'title_keywords':[query]} if query else {}) if kind=='offers' else
              {'create_time_ge':start,'create_time_lt':end})
    target=path+''.join(k+params[k] for k in sorted(params))
    msg=(secret+target).encode()+body+secret.encode()
    params['sign']=hmac.new(secret.encode(),msg,hashlib.sha256).hexdigest()
    data=post('https://open-api.tiktokglobalshop.com'+path+'?'+urlencode(params),body,{'x-tts-access-token':token})
    return data['products' if kind=='offers' else 'orders'],data.get('next_page_token')


def money(obj, field='amount'):
    if not obj or obj.get(field) in ('',None):
        return ''
    if obj.get('currency')!='VND':
        raise ValueError('Chỉ hỗ trợ đối soát bằng VND. Không ghi dữ liệu khác tiền tệ.')
    s=re.sub(r'₫|đ|VND|\s','',str(obj[field]),flags=re.I)
    s=s.split('-')[0] if field=='amount' and re.fullmatch(r'[\d.,]+-[\d.,]+',s) else s
    if re.fullmatch(r'\d{1,3}(?:[.,]\d{3})+',s):
        s=s.replace('.','').replace(',','')
    if not re.fullmatch(r'\d+(?:[.,]\d{1,2})?',s):
        raise ValueError('Không nhận diện được số tiền VND trên sàn.')
    return s.replace(',','.')


def normalize(site,kind,account,x):
    common=dict(san=site,tai_khoan=account)
    if kind=='offers':
        common['ngay']=datetime.now(VN).date().isoformat()
        if site=='shopee':
            yield dict(**common,ma_sp=x['itemId'],ten=x['productName'],shop=x.get('shopName') or '',
                       gia_vnd=x.get('priceMin'),ty_le_phan_tram=Decimal(str(x['commissionRate']))*100,
                       hh_vnd=x.get('commission'),da_ban=x.get('sales'),diem=x.get('ratingStar'),
                       link=x.get('productLink') or '',link_aff=x.get('offerLink') or '')
        else:
            c=x.get('commission') or {}
            notes=[]
            if x.get('has_inventory') is False:
                notes.append('Hết hàng')
            if '-' in str(c.get('amount','')):
                notes.append('Hoa hồng thấp nhất trong khoảng')
            yield dict(**common,ma_sp=x['id'],ten=x['title'],shop=(x.get('shop') or {}).get('name',''),
                       gia_vnd=money(x.get('sales_price'),'minimum_amount'),
                       ty_le_phan_tram=Decimal(str(c['rate']))/100 if c.get('rate') is not None else '',
                       hh_vnd=money(c),da_ban=x.get('units_sold'),diem='',link=x.get('detail_link') or '',
                       link_aff='',note=' · '.join(notes))
        return
    ts=x['purchaseTime' if site=='shopee' else 'create_time']
    common.update(ngay=datetime.fromtimestamp(int(ts),VN).date().isoformat(),gia_tri_vnd='',hoan_vnd='',ty_le_phan_tram='')
    if site=='shopee':
        # One net commission belongs to the entire conversion, even with multiple shops.
        ids={str(i['itemId']) for o in x['orders'] for i in o.get('items',[])}
        cancelled=bool(x['orders']) and all(o['orderStatus']=='CANCELLED' for o in x['orders'])
        yield dict(**common,ma_giao_dich=x['conversionId'],ma_dong='CONV',ma_sp=next(iter(ids)) if len(ids)==1 else '',
                   sub_id_hoac_video=x.get('utmContent') or '',trang_thai='cancelled' if cancelled else 'pending',
                   hh_du_kien_vnd=x.get('netCommission'),hh_chot_vnd='')
    else:
        state={'SETTLED':'confirmed','REFUNDED':'refunded','CANCELLED':'cancelled','CANCELED':'cancelled'}.get(x['status'],'pending')
        for sku in x['skus']:
            yield dict(**common,ma_giao_dich=x['id'],ma_dong=sku['id'],ma_sp=sku['product_id'],
                       sub_id_hoac_video=sku.get('content_id') if sku.get('content_type')=='VIDEO' else '',
                       trang_thai=state,hh_du_kien_vnd=money(sku.get('estimated_commission')) if state=='pending' else '',
                       hh_chot_vnd=money(sku.get('actual_commission')) if state=='confirmed' else '')


def fetch(site,kind,query,start,end,account):
    creds,_=accounts().get((site,account),([],False))
    if not creds or not all(creds):
        raise ValueError('Chưa cấu hình quyền API cho sàn này. Có thể nhập CSV ngay.')
    result=[]
    cursor=None
    reader=shopee if site=='shopee' else tiktok
    for page in range(1, 4 if kind=='offers' else 51):
        try:
            rows,cursor=reader(creds,kind,query,int(start.timestamp()) if start else None,
                               min(int(end.timestamp()),int(time.time())+1) if end else None,cursor,page)
            for x in rows:
                result.extend(normalize(site,kind,creds[2],x))
        except (KeyError,TypeError,AttributeError,ArithmeticError,OverflowError,IndexError):
            raise ValueError('Sàn trả dữ liệu khác cấu trúc dự kiến. Chưa ghi dữ liệu.') from None
        if not cursor:
            break
    if kind=='orders' and cursor:
        raise ValueError('Quá nhiều đơn. Chọn khoảng ngày ngắn hơn. Chưa ghi dữ liệu.')
    return result,bool(cursor)
