"""Windows 0.9 campaign coordinator. Durable previews, atomic drafts, explicit dispatch."""
from collections import Counter
from datetime import date,timedelta
from pathlib import Path
from contextlib import closing
import hashlib,json,sqlite3,re,threading
import board7 as b
import source7 as src
import live8, muse8, bridge, markets_api, plan9
from board7 import need

HERE=Path(__file__).resolve().parent
work=threading.Lock()


def inject(html):
    marker='go(location.hash==='
    before,sep,after=html.rpartition(marker)
    nav="[14,'Điều hành tự động','zap'],"
    if not sep or nav not in before or 'if(i===14){home8();' not in before:
        raise ValueError('Thiếu giao diện MinMin Affiliate 0.8.1.')
    before=before.replace(nav,nav+"[15,'Chiến dịch','date'],",1)
    before=before.replace('if(i===14){home8();','if(i===15){campaign9.open();window.scrollTo(0,0);return}if(i===14){home8();',1)
    before=before.replace('class="kbd">0.8.1</span>','class="kbd">0.9</span>')
    before=before.replace("b8('Bàn duyệt video','go(13)')","b8('Chiến dịch','go(15)')+b8('Bàn duyệt video','go(13)')",1)
    before=before.replace('const e=m.example','const e=campaign9.seed||m.example',1)
    return before+'\n'+(HERE/'campaign9.js').read_text('utf-8-sig')+'\n'+sep+after


def profile_map():
    from browser8 import fb
    return {k:('FB' if k in fb else '') for k in src.DATA['pages'] if k=='SP' or re.fullmatch(r'F\d+',k)}


def tables(c):
    c.execute('create table if not exists campaigns9(id text primary key,stamp text,phase text,config text,plan text)')
    c.execute('create table if not exists assignments9(video text primary key,plan_id text,stamp text)')


def encoded(d):
    return json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(',',':'))


def ref(c,ident):
    r=c.execute('select * from campaigns9 where id=?',(ident,)).fetchone()
    need(r,'Không thấy chiến dịch trong sổ trên máy.')
    return dict(id=ident,phase=r['phase'],stamp=r['stamp'],config=json.loads(r['config']),**json.loads(r['plan']))


def index():
    profiles=profile_map()
    with b.lock,b.db() as c:
        tables(c)
        book=b.records(c)
        data=b.refresh()
        recent=[dict(id=r[0],phase=r[1],title=json.loads(r[2])['title'],stamp=r[3])
                for r in c.execute('select id,phase,config,stamp from campaigns9 order by rowid desc limit 80')]
        today=date.fromisoformat(b.now()[:10])
        channels=[]
        for ch,net in profiles.items():
            pool=[x for x in data.values() if x['c']==ch and x['id'] not in book and not x['reason']]
            channels.append(dict(id=ch,name=src.DATA['pages'][ch][0],free=len(pool),
                                 skus=len({x['sku'] for x in pool}),net=net))
    try:
        shops=Counter(x['site'] for x in markets_api.status())
        counts={s:shops[s] for s in ('tiktok','shopee')}
    except ValueError:
        counts={'shopee':None,'tiktok':None}
    info=muse8.loginfo()[0]
    return dict(channels=channels,history=recent,now=b.now(),tomorrow=(today+timedelta(days=1)).isoformat(),
                stops=bool(muse8.stop()),api=counts,muse=info,source=len(data))


def material(x):
    t=src.content(x)
    return dict(x,body=t['caption'],short=t['short'],tags=t['tags'])


def digital(x):
    try:
        f=x['_file']
        if f and f.is_file() and f.stat().st_size>1000:
            return b.digest(f)
    except OSError:
        pass
    return ''


def used(data,book):
    # Older drafts may have no fingerprint, or a fingerprint for the dubbed clip only.
    blocked={x.get('fingerprint') for x in book.values() if x.get('fingerprint')}
    blocked.update(digital(x) for x in data.values() if x['id'] in book or x.get('used'))
    blocked.discard('')
    return blocked


def build(req):
    need(isinstance(req,dict),'Thiếu yêu cầu chiến dịch.')
    req={k:req.get(k) for k in ('title','channels','count','days','per','start','times','fee','rate','q')}
    plan9.validate(req,b.now())
    with b.lock,b.db() as c:
        tables(c)
        profiles=profile_map()
        data=b.refresh(True)
        book=b.records(c)
        reserved=used(data,book)
        def check(x):
            fp=digital(x)
            return '' if fp in reserved else fp
        plan=plan9.choose(req,b.now(),(material(x) for x in data.values() if not x['reason']),
                          book,src.DATA['planned'],check,profiles)
        for x in plan['rows']:
            draft=b.base(data[x['id']],x['slot'])
            x.update(links=draft['links'],sub=draft['sub'])
        ident=hashlib.sha256(encoded([req,plan]).encode()).hexdigest()[:24]
        c.execute('insert or ignore into campaigns9 values(?,?,?,?,?)',(ident,b.now(),'preview',encoded(req),encoded(plan)))
        return ref(c,ident)


def add(ident):
    live8.guard()
    with b.lock,b.db() as c:
        tables(c)
        p=ref(c,ident)
        if p['phase']=='saved':
            return dict(saved=0,already=True)
        need(p['phase']=='preview' and p['rows'],'Chưa có video để tạo phiếu.')
        data=b.refresh(True)
        book=b.records(c)
        blocked=used(data,book)
        profiles=profile_map()
        daily={(d['c'],d['sku'],d['slot'][:10]) for d in book.values() if d['status']!='hold'}
        occupied={(ch,day+'T'+h) for ch,day,h in src.DATA['planned']}
        occupied.update((d['c'],d['slot']) for d in book.values() if d['status']!='hold')
        gaps=[s for ch,s in occupied if profiles.get(ch)=='FB']
        stamps={plan9.fold(d.get('caption','')) for d in book.values()}
        for row in p['rows']:
            k,slot,ch=row['id'],row['slot'],row['c']
            need(k not in book and slot>b.now() and ch in profiles,'Đã có phiếu, hết giờ hoặc đổi kênh. Lập lại phương án.')
            need((ch,slot) not in occupied and (ch,row['sku'],slot[:10]) not in daily,'Đã trùng khung giờ hoặc sản phẩm trong ngày.')
            if profiles[ch]=='FB':
                need(all(abs((plan9.datetime.fromisoformat(s)-plan9.datetime.fromisoformat(slot)).total_seconds())>=120
                         for s in gaps),'Trùng giờ trên hồ sơ Facebook. Lập lại phương án.')
                gaps.append(slot)
            x=b.check(k,row['sig'])
            fp=digital(x)
            need(fp and fp==row['digest'] and fp not in blocked,'Video đã thay đổi hoặc trùng tệp. Cần lập lại phương án.')
            d=b.base(x,slot)
            need(d['links']==row['links'] and d['sub']==row['sub'] and d['url']==row['url'] and
                 x['sku']==row['sku'] and x['c']==ch,'Đích liên kết hoặc tài khoản đã thay đổi.')
            t=plan9.fold(row['caption'])
            need(t not in stamps,'Nội dung đã có trong sổ.')
            d.update(b.readfields(row),campaign=ident)
            b.persist(c,d,'Nháp chiến dịch · '+p['config']['title'])
            c.execute('insert or replace into assignments9 values(?,?,?)',(k,ident,b.now()))
            blocked.add(fp)
            stamps.add(t)
            daily.add((ch,row['sku'],slot[:10]))
            occupied.add((ch,slot))
        live8.guard()
        c.execute("update campaigns9 set phase='saved' where id=?",(ident,))
        return dict(saved=len(p['rows']),already=False)


def earnings(rows,book,folder):
    totals={s:None for s in ['pending','confirmed','paid']}
    info=dict(totals=totals,lines=0,unknown=0)
    dbfile=folder/'commerce.sqlite'
    if not dbfile.is_file():
        return info
    labels={}
    def put(k,v):
        labels[k]=v if labels.get(k,v)==v else None
    for x in book.values():
        for tag in x.get('sub',[]):
            put(('shopee',tag),x['id'])
        if x.get('publishedTo')=='TT':
            m=re.search(r'/video/(\d+)',x.get('post') or '')
            if m:
                put(('tiktok',m[1]),x['id'])
    targets={x['id']:x for x in rows if x['state']=='released'}
    with closing(sqlite3.connect(dbfile.resolve().as_uri()+'?mode=ro',uri=True)) as db:
        for body, in db.execute("select body from entries where kind='orders'"):
            x=json.loads(body)
            k=labels.get((x['site'],x['tag']))
            if not k or k not in targets:
                continue
            if (book[k].get('publishedTo')=='TT')!=(x['site']=='tiktok'):
                continue
            item=targets[k]
            state=x['state']
            info['lines']+=1
            item['lines']=item.get('lines',0)+1
            if state not in totals:
                continue
            if x['amount'] is None:
                info['unknown']+=1
                continue
            totals[state]=(totals[state] or 0)+x['amount']
            item.setdefault('amounts',{}).setdefault(state,0)
            item['amounts'][state]+=x['amount']
    return info


def details(ident):
    with b.lock,b.db() as c:
        tables(c)
        p=ref(c,ident)
        book=b.records(c)
        live8.init(c)
        dispatch={json.loads(r[0])['id']:dict(status=r[1],note=r[2]) for r in
                  c.execute("select data,state,note from dispatch8 order by stamp")}
        for row in p['rows']:
            row['state']='preview'
            if p['phase']!='saved':
                continue
            d=book.get(row['id'])
            if not d or d.get('campaign')!=ident:
                row['state']='removed'
                continue
            row.update({k:d.get(k) for k in ('rev','caption','tags','comment','slot','links','sub','post')})
            row.update(state=d['status'],dispatch=dispatch.get(row['id']))
        p['earnings']=earnings(p['rows'],book,b.dbroot)
        p['now']=b.now()
        return p


def batch(o,stop=False):
    need(o.get('confirm') is True,'Chưa xác nhận thao tác lịch.')
    items=o.get('items')
    need(isinstance(items,list) and 0<len(items)<=100 and all(isinstance(x,dict) and
         isinstance(x.get('id'),str) and type(x.get('rev')) is int for x in items)
         and len({x['id'] for x in items})==len(items),'Chọn tối đa 100 phiếu, mỗi mã một lần.')
    if not stop:
        need(o.get('stockOk') is True and o.get('scheduleOk') is True,'Kiểm tra tồn, liên kết và lịch nền tảng.')
        live8.guard()
    with b.lock,b.db() as c:
        tables(c)
        p=ref(c,o['id'])
        need(p['phase']=='saved','Phải lập nháp trước.')
        live8.init(c)
        book=b.records(c)
        allowed={x['id'] for x in p['rows']}
        if not stop:
            b.refresh(True)
        for x in items:
            k=x['id']
            d=book.get(k)
            need(k in allowed and d and d.get('campaign')==o['id'] and x['rev']==d['rev'],'Phiếu đã thay đổi. Kiểm tra lại.')
            if stop:
                row=c.execute("select data from dispatch8 where k=? and state='armed'",('FB-'+k,)).fetchone()
                need(row,'Có lịch đã chạy hoặc đã bị bỏ. Đọc lại trước khi dừng.')
                live8.mark(c,json.loads(row[0]),'cancelled','Đã bỏ lịch chiến dịch tại máy.')
            else:
                need(profile_map().get(d['c'])=='FB','Kênh chưa có ID Facebook.')
                live8.arm(dict(id=k,rev=d['rev'],net='FB',stockOk=True,scheduleOk=True),connection=c)
        if not stop:
            live8.guard()
        return dict(count=len(items))


def suggestion(o):
    """Resolve the exact source and an unused take. Preparation is separate from submission."""
    live8.guard()
    sku=o.get('sku','')
    row,folder,pic=muse8.source(sku)
    need(row[12]==o.get('url'),'Đường dẫn đã khác ảnh tham chiếu trên máy.')
    used_keys=muse8.names()|set(muse8.inbook())
    take=next((str(i) for i in range(1,6) if 'SP75-'+str(i)+'-'+sku not in used_keys),None)
    need(take,'Mã này đã có đủ năm biến thể trong sổ. Không gửi lặp.')
    label=re.sub(r'^\[[^\]]+\]\s*','',row[6]).split(',')[0].split(' - ')[0][:90].strip()
    need(not re.search(r'https?://|@|[|\r\n]',label,re.I),'Kiểm tra lại tên sản phẩm trong kho.')
    noun=' '.join(w.lower() for w in label.split() if w.isalpha())
    noun=' '.join(noun.split()[:3])
    need(len(noun)>=3,'Cần tên hàng mô tả rõ để soạn lời.')
    product='Single physical product from the reference, '+label+'. Preserve the silhouette, exact proportions, materials and finish. No poster or promotional text.'
    moves=[
        'Begin on the front, then ease slightly left, keeping the entire object visible.',
        'Begin at a shallow right angle, carefully settle on the front with the base in frame.',
        'At table height, ease up just enough to show the upper edge. Keep the base planted.',
        'Start on the front-left outline and gently center the phone on the main detail.',
        'Begin on a balanced three-quarter framing. Tilt down to show the item resting on the table.']
    hooks=[
        'Mua qua mạng, có khi chỉ khác một chi tiết nhỏ là mình đã chọn nhầm mẫu rồi.',
        'Cùng một cái tên, sao nhìn hình trong giỏ lại có mấy kiểu khác nhau vậy chị?',
        'Có bao giờ chị xem video thấy vừa ý, đến lúc đặt lại phân vân giữa mấy phân loại chưa?',
        'Chị hay xem hình tổng thể trước, hay tìm ngay chỗ mình quan tâm nhất khi chọn đồ?',
        'Khi hai mẫu nhìn gần giống nhau, em thường để ý hình dáng và màu của từng phần.']
    voice=hooks[int(take)-1]+' Với mẫu '+noun+' này, chị để ý hình dáng tổng thể rồi nhìn kỹ từng phần ở góc gần nhé. Lúc chọn, mình so với hình của từng phân loại, đọc lại thông tin đi kèm rồi hãy quyết định. Em để mẫu trong giỏ hàng để chị tiện đối chiếu nha.'
    if 'may xay thit' in plan9.fold(label) and 'coi inox' in plan9.fold(label):
        voice=hooks[int(take)-1]+' Như chiếc máy xay thịt này, phần cối inox ở dưới, còn cụm máy nằm phía trên nắp. Chị nhìn kỹ chỗ tiếp giáp giữa nắp với miệng cối nhé. Lúc đặt, nhớ so hình dáng và dung tích của từng phân loại trong giỏ hàng cho đúng mẫu mình cần nha.'
    result=dict(sku=sku,take=take,product=product,
                start='Soft window light from the left on a neutral work surface. '+moves[int(take)-1],
                action='Show a natural change in reflection while moving the phone in a narrow arc. Keep every part stationary and fully assembled. No hands, no operation.',
                end='Ease back towards the opening composition. Let the small movement settle through the final second. No freeze frame.',
                voice=voice)
    muse8.validate(result)
    return dict(brief=result)


def handle(o):
    op=o['action']
    if op=='campaign.index':
        return index()
    if op=='campaign.read':
        return details(o.get('id'))
    if op=='campaign.parse':
        return plan9.parse(o.get('text',''))
    if op=='campaign.portal':
        try:
            result=bridge.portal.overview()
            return dict(note='Cổng phản hồi · '+str(len(result['profiles']))+' hồ sơ · '+str(len(result['scripts']))+' kịch bản. Chưa kiểm tra đăng nhập.')
        except (OSError,ValueError,KeyError,TypeError):
            raise ValueError('Cổng Trình Duyệt AI chưa trả được danh sách. Kiểm tra ứng dụng và quyền kết nối. Không có lệnh gửi bài.') from None
    need(work.acquire(False),'Đang xử lý một chiến dịch. Chờ tác vụ hiện tại.')
    try:
        if op=='campaign.muse':
            return suggestion(o)
        if op=='campaign.plan':
            return build(o.get('config'))
        if op=='campaign.save':
            return add(o.get('id'))
        if op in ('campaign.arm','campaign.cancel'):
            return batch(o,op=='campaign.cancel')
        raise ValueError('Lệnh chiến dịch không hợp lệ.')
    finally:
        work.release()
