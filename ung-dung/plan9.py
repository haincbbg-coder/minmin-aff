"""Local campaign planner. Times are civil time in Vietnam. No platform calls."""
from collections import defaultdict, Counter
from datetime import datetime,date,timedelta
from hashlib import sha256
import re
import unicodedata


def require(test, explanation):
    if not test:
        raise ValueError(explanation)


def fold(value):
    plain=unicodedata.normalize('NFD',str(value).lower().replace('đ','d'))
    return ' '.join(''.join(c for c in plain if not unicodedata.combining(c)).split())


def parse(text):
    """A small, explicit grammar. Never treat arbitrary text as approval to send."""
    s=fold(text)
    require(len(s)<=500,'Lệnh dài quá 500 ký tự.')
    totals=re.findall(r'\btong(?: cong)?\s*(\d+)\s*(?:bai|post|video)\b',s)
    s=re.sub(r'\btong(?: cong)?\s*\d+\s*(?:bai|post|video)\b',' ',s)
    def one(pattern):
        n=set(re.findall(pattern,s))
        require(len(n)<2,'Có nhiều con số cho cùng một mục. Hãy ghi mỗi mục một lần.')
        return int(n.pop()) if n else None
    per=one(r'\b(\d+)\s*(?:bai|post|video)\b')
    days=one(r'\b(\d+)\s*ngay\b')
    count=one(r'\b(\d+)\s*(?:tai khoan|kenh|trang|page|fanpage)\b')
    require(per and days and 1<=per<=12 and 1<=days<=90,'Ghi rõ số bài mỗi ngày (1–12) và số ngày (1–90).')
    require(count is None or 1<=count<=500,'Số kênh từ 1 đến 500.')
    require(all(int(v) in (per*days,per*days*(count or 1)) for v in totals),'Tổng số bài không khớp số ngày và số bài mỗi ngày.')
    require(not re.search(r'\b(?:khong|huy|dung lai|xoa)\b',s),'Không dùng lệnh phủ định hoặc lệnh hủy để lập lịch.')
    return dict(per=per,days=days,count=count)


def validate(req,now):
    ch=req.get('channels')
    require(isinstance(ch,list) and 1<=len(ch)<=500 and all(isinstance(x,str) for x in ch)
            and len(ch)==len(set(ch)),'Chọn các kênh khác nhau.')
    for k,limit in [('per',12),('days',90),('count',500)]:
        require(type(req.get(k)) is int and 1<=req[k]<=limit,'Kiểm tra số kênh, ngày và bài.')
    require(req['count']>=len(ch),'Số kênh yêu cầu ít hơn số đã chọn. Bỏ bớt kênh hoặc sửa mục tiêu.')
    for k,maximum in [('rate',100),('fee',10**10)]:
        require(type(req.get(k)) in (int,float) and 0<=req[k]<=maximum,'Kiểm tra điều kiện hoa hồng.')
    require(isinstance(req.get('q'),str) and len(req['q'])<=120,'Từ khóa tối đa 120 ký tự.')
    require(isinstance(req.get('title'),str) and 1<=len(req['title'].strip())<=90,'Tên chiến dịch từ 1 đến 90 ký tự.')
    require(isinstance(req.get('start'),str) and re.fullmatch(r'\d{4}-\d\d-\d\d',req['start']),'Ngày cần đúng định dạng.')
    start=date.fromisoformat(req['start'])
    require(0<=(start-date.fromisoformat(now[:10])).days<=366,'Chọn ngày bắt đầu từ hôm nay đến một năm tới.')
    hours=req.get('times')
    require(isinstance(hours,list) and len(hours)==req['per'] and all(isinstance(h,str) and
            re.fullmatch(r'(?:[01]\d|2[0-3]):[0-5]\d',h) for h in hours) and len(set(hours))==len(hours),
            'Mỗi bài một khung giờ khác nhau, dạng 08:00.')
    return start


def brief(row,ordinal):
    """Use only descriptive text already associated with this video."""
    subject=row['short'].strip()[:75].strip(' .,-')
    require(subject,'Thiếu tên sản phẩm.')
    fashion=row['c']!='SP'
    prompts=(
        ['{p} phối cùng phụ kiện đơn giản, chị sẽ chọn màu gì?',
         'Nếu thử {p}, chị sẽ xem dáng lúc đứng hay lúc bước đi trước?',
         'Chị sẽ diện {p} vào dịp nào?',
         'Với {p}, chị thích phối cùng túi sáng màu hay tối màu?',
         'Cùng xem {p} ở góc gần. Chị để ý màu hay cách phối trước?',
         'Chị sẽ chọn giày bệt hay giày cao gót khi phối {p}?',
         'Chọn {p} làm quà, chị sẽ hỏi số đo nào trước?',
         'Nếu có {p} trong tủ, chị sẽ phối lại món nào mình đang có?']
        if fashion else
        ['{p} có hợp với chỗ bạn định dùng? Cùng xem kỹ hình dáng trong video nhé.',
         'Trước khi chọn {p}, bạn muốn xem kỹ chi tiết nào nhất?',
         'Bạn ưu tiên điều gì khi so các mẫu {p}?',
         'Khi chọn {p}, nhớ đối chiếu phân loại trên giỏ với mẫu trong hình nhé.',
         'Có ai đang tìm {p} không? Xem cận cảnh rồi so với nhu cầu nhà mình nhé.'])
    first=row.get('body','').split('\nBài có liên kết')[0].strip()
    line=first if not ordinal and first else prompts[(ordinal-1)%len(prompts)].format(p=subject)
    if ordinal>len(prompts):
        line+=' '+['So lại thông số trong trang sản phẩm nhé.','Chị nhớ xem kỹ phân loại trước khi đặt nhé.' if fashion else 'Xem từng lựa chọn trong giỏ nhé.'][(ordinal//len(prompts))%2]
    caption=line+'\nBài có liên kết tiếp thị.'
    tags=['#'+w for w in re.findall(r'#(\w+)',row['tags']) if fold(w)!='tiepthilienket']
    focus=''.join(re.findall(r'[a-z0-9]+',fold(subject))[:3])
    if focus:
        tags.append('#'+focus[:28])
    tags=' '.join(list(dict.fromkeys(tags))[:4]+['#tiepthilienket'])
    comment='' if not fashion else ('Chị xem đúng mẫu '+subject+' trong liên kết tiếp thị này nhé. [LINK]')
    require(not re.search(r'https?://|www\.|\[LINK\]',caption,re.I),'Tên sản phẩm có đường dẫn. Cần kiểm tra.')
    return dict(caption=caption,tags=tags,comment=comment)


def eligible(row,req):
    if row.get('reason') or row.get('used') or row.get('hold'):
        return False
    if any(req[k] and (row.get(k) is None or row[k]<req[k]) for k in ('rate','fee')):
        return False
    parts=fold(' '.join(str(row.get(k,'')) for k in ['sku','name','topic','id','url']))
    return all(w in parts for w in fold(req['q']).split())


def choose(req,now,inventory,book,planned,fingerprint,profile):
    start=validate(req,now)
    # Enforce actual channel scope. A numerical target never manufactures accounts.
    channels=req['channels']
    require(all(ch in profile for ch in channels),'Kênh không thuộc kho hiện tại.')
    size=req['days']*req['per']
    pools=defaultdict(list)
    taken=set()
    busy=defaultdict(set)
    seen=set()
    captions=set()
    daily=set()
    usage=Counter()
    rejects=Counter()
    def minute(slot):
        dt=datetime.fromisoformat(slot)
        return dt.toordinal()*1440+dt.hour*60+dt.minute
    def occupy(ch,slot):
        taken.add((ch,slot))
        if profile.get(ch):
            m=minute(slot)
            busy[profile[ch]].update(range(m-1,m+2))
    for ch,d,h in planned:
        if ch in profile:
            occupy(ch,d+'T'+h)
    for b in book.values():
        if b.get('fingerprint'):
            seen.add(b['fingerprint'])
        if b.get('status')!='hold':
            occupy(b['c'],b['slot'])
            daily.add((b['c'],b['slot'][:10],b['sku']))
            captions.add(fold(b.get('caption','')))
            usage[b['c'],b['sku']]+=1
    for x in inventory:
        ch=x['c']
        if ch not in channels or x['id'] in book or not eligible(x,req):
            continue
        pools[ch].append(x)
    for ch in channels:
        pools[ch].sort(key=lambda x:(-(x.get('fee') or 0),-(x.get('rate') or 0),x['id']))
    available={ch:len(pools[ch]) for ch in channels}
    out=[]
    hours=sorted(req['times'])
    for di in range(req['days']):
        day=(start+timedelta(days=di)).isoformat()
        for hi,hour in enumerate(hours):
            t=datetime.fromisoformat(day+'T'+hour)
            ceiling=day+'T'+hours[hi+1] if hi+1<len(hours) else None
            for ch in channels:
                if not pools[ch]:
                    continue
                shared=profile[ch]
                if t.isoformat(timespec='minutes')<=now:
                    rejects['Đã qua giờ']+=1
                    continue
                slot=None
                for shift in range(0,60):
                    candidate=(t+timedelta(minutes=shift)).isoformat(timespec='minutes')
                    if candidate[:10]!=day or (ceiling and candidate>=ceiling):
                        break
                    if (ch,candidate) not in taken and (not shared or minute(candidate) not in busy[shared]):
                        slot=candidate
                        break
                if not slot:
                    rejects['Trùng lịch']+=1
                    continue
                for x in sorted(pools[ch],key=lambda y:usage[ch,y['sku']]):
                    sku=x['sku']
                    if (ch,day,sku) in daily:
                        continue
                    pools[ch].remove(x)
                    digest=fingerprint(x)
                    if not digest or digest in seen:
                        rejects['Trùng hoặc mất tệp']+=1
                        continue
                    try:
                        for offset in range(24):
                            fields=brief(x,usage[ch,sku]+offset)
                            if fold(fields['caption']) not in captions:
                                break
                        else:
                            rejects['Trùng nội dung']+=1
                            continue
                    except ValueError:
                        rejects['Kiểm tra nội dung']+=1
                        continue
                    captions.add(fold(fields['caption']))
                    seen.add(digest)
                    occupy(ch,slot)
                    daily.add((ch,day,sku))
                    usage[ch,sku]+=1
                    out.append(dict(id=x['id'],sku=sku,name=x['name'],c=ch,slot=slot,sig=x['sig'],
                                    digest=digest,fee=x.get('fee'),rate=x.get('rate'),url=x['url'],**fields))
                    break
    actual=Counter(r['c'] for r in out)
    return dict(rows=out,target=size*req['count'],absent=req['count']-len(channels),
                missing=size*req['count']-len(out),reasons=dict(rejects),
                counts=[dict(channel=ch,available=available[ch],made=actual[ch],goal=size) for ch in channels])
