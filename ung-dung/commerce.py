"""MinMin Affiliate · tra hàng và sổ đối soát, độc lập với hàng đợi đăng bài."""
import csv, io, json, re, sqlite3, threading
from contextlib import closing
from datetime import date, datetime, timezone, timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from urllib.parse import urlsplit

try:
    import catalog
except ModuleNotFoundError as exc:
    if exc.name != 'catalog':
        raise
    catalog = None  # Unit tests can run separately from the Windows host.
import markets_api as api

HERE = Path(__file__).resolve().parent
TZ = timezone(timedelta(hours=7))
OFFER = 'san,tai_khoan,ma_sp,ten,shop,gia_vnd,ty_le_phan_tram,hh_vnd,da_ban,diem,link,link_aff,ngay'
ORDER = 'san,tai_khoan,ma_giao_dich,ma_dong,ngay,ma_sp,sub_id_hoac_video,trang_thai,gia_tri_vnd,hoan_vnd,ty_le_phan_tram,hh_du_kien_vnd,hh_chot_vnd'
STATES = ('pending', 'confirmed', 'paid', 'cancelled', 'refunded')
LOCK = threading.Lock()


def inject(html):
    marker = 'go(location.hash==='
    before, sep, after = html.rpartition(marker)
    if not sep or 'if(i===14){home8();' not in before:
        raise ValueError('Không đúng giao diện MinMin 0.8.')
    src = (HERE / 'commerce.js').read_text('utf-8-sig')
    before = before.replace('if(i===14){home8();',
        'if((i===8||i===10)&&!shop9.legacy){shop9.open(i);window.scrollTo(0,0);return}if(i===14){home8();', 1)
    from campaign9 import inject as campaign_view
    return campaign_view(before.replace('class="kbd">0.8</span>', 'class="kbd">0.8.1</span>') + '\n' + src + '\n' + sep + after)


def check(cond, message):
    if not cond:
        raise ValueError(message)


def number(raw, maximum=10**13):
    if raw is None or str(raw).strip() == '':
        return None
    try:
        s = str(raw).strip()
        check(re.fullmatch(r'\d{1,16}(?:\.\d{1,8})?', s), 'Cần số không âm, không phân nhóm hàng nghìn.')
        v = Decimal(s)
        check(0 <= v <= maximum, 'Số ngoài giới hạn.')
        return v
    except InvalidOperation:
        raise ValueError('Số không hợp lệ.') from None


def vnd(raw):
    v = number(raw)
    return None if v is None else int(v.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def ident(s, optional=False):
    s = str(s if s is not None else '').strip()
    if not s and optional:
        return ''
    check(re.fullmatch(r'[\w.\-@|:]{1,160}', s) and not re.fullmatch(r'\d+(\.\d+)?[eE][-+]?\d+', s),
          'Kiểm tra mã và tên tài khoản. Hãy lưu mã dưới dạng văn bản.')
    return s


def day(s):
    try:
        return date.fromisoformat(s).isoformat()
    except (ValueError, TypeError):
        raise ValueError('Ngày theo dạng YYYY-MM-DD.') from None


def base(src):
    site = src['san'].strip().lower()
    check(site in ('shopee', 'tiktok'), 'Sàn phải là shopee hoặc tiktok.')
    return dict(site=site, account=ident(src['tai_khoan']), day=day(src['ngay']))


def url(value, site):
    if not value:
        return ''
    z = urlsplit(value)
    hosts = ('shopee.vn', 'shope.ee') if site == 'shopee' else ('tiktok.com',)
    check(z.scheme == 'https' and z.hostname and z.netloc == z.hostname and
          any(z.hostname == h or z.hostname.endswith('.'+h) for h in hosts) and
          not re.search(r'[\s\\]', value), 'Liên kết sai sàn hoặc thiếu HTTPS.')
    return value


def offer(x, source):
    item = base(x)
    rate = number(x['ty_le_phan_tram'], 100)
    price, fee = vnd(x['gia_vnd']), vnd(x['hh_vnd'])
    calculated = fee is None and price is not None and rate is not None
    if calculated:
        fee = vnd(price * rate / 100)
    name = x['ten'].strip()
    check(name and len(name) <= 600 and len(x['shop']) <= 250, 'Kiểm tra tên sản phẩm và shop.')
    return dict(**item, id=ident(x['ma_sp']), n=name, shop=x['shop'], price=price,
                rate=None if rate is None else float(rate), fee=fee, calculated=calculated,
                sales=vnd(x['da_ban']), rating=None if not x['diem'] else float(number(x['diem'], 5)),
                url=url(x['link'], item['site']), link=url(x['link_aff'], item['site']),
                note=x.get('note', ''), source=source)


def order(x, source):
    item = base(x)
    state = x['trang_thai'].strip().lower()
    check(state in STATES, 'Trạng thái cần là '+', '.join(STATES))
    value, refund = vnd(x['gia_tri_vnd']), vnd(x['hoan_vnd']) or 0
    rate = number(x['ty_le_phan_tram'], 100)
    check(not refund or (value is not None and refund <= value), 'Tiền hoàn vượt giá trị hợp lệ.')
    estimate, final = vnd(x['hh_du_kien_vnd']), vnd(x['hh_chot_vnd'])
    if state in ('refunded', 'cancelled'):
        check(final in (None, 0), 'Đơn hủy hoặc hoàn toàn bộ phải có hoa hồng bằng 0.')
        amount = 0
    elif state == 'pending':
        check(final is None, 'Chưa đối soát thì để trống tiền chốt.')
        amount = estimate
        if amount is None and rate is not None and value is not None:
            amount = vnd((value-refund) * rate / 100)
    else:
        check(final is not None, 'Thiếu tiền sàn xác nhận.')
        amount = final
    tag=str(x['sub_id_hoac_video'] or '').strip()
    check(len(tag)<=512 and not re.search(r'[\r\n\x00]',tag), 'Mã theo dõi không hợp lệ.')
    return dict(**item, ref=ident(x['ma_giao_dich']), line=ident(x['ma_dong']),
                id=ident(x['ma_sp'], True), tag=tag,
                state=state, amount=amount, source=source)


def rows(f):
    if f.is_file():
        with f.open(encoding='utf-8-sig', newline='') as inp:
            yield from csv.DictReader(inp)


def stocks(root):
    goods, warnings = {}, []
    f = root/'POV-Shopee-7500'/'xep-hang.csv'
    if f.is_file() and catalog is not None:
        for raw in catalog.rows(f):
            try:
                r = catalog.offer(raw[5:14])
                match = re.search(r'(20\d{6})\d{6}', raw[14] if len(raw)>14 else '')
                d = datetime.strptime(match[1], '%Y%m%d').date().isoformat() if match else ''
                r.update(site='shopee', account='kho', source='Kho Shopee', day=d, note='')
                goods[key(r)] = r
            except (ValueError, IndexError):
                warnings.append('Bỏ qua dòng Shopee thiếu thông tin.')
    folder = root/'nguon'/'kenh-tong-hop'
    refs = {r['ma']:r for r in rows(folder/'danh-sach-mon.csv')}
    for x in rows(folder/'hoa-hong-ton-26-12.csv'):
        code, note = x['ma'], x['ghi_chu']
        a = refs.get(code, {})
        m = re.match(r'https://shop\.tiktok\.com/view/product/(\d+)(?:\?|$)', a.get('link',''))
        if not m or re.search(r'khác mẫu|không dùng|dừng', note, re.I):
            warnings.append('Đã loại '+code+' do khác mẫu hoặc thiếu liên kết xác thực.')
            continue
        given = re.search(r'mã (\d{10,})', note)
        if given and given[1] != m[1]:
            warnings.append('Đã loại '+code+' do mã không khớp.')
            continue
        r = dict(site='tiktok', account='kho', id=m[1], code=code, n=x['mon'], shop=a.get('shop',''),
                 price=vnd(x['gia']), rate=float(number(x['ti_le'].rstrip('%'),100)),
                 fee=vnd(x['hoa_hong_moi_don']), sales=None, stock=vnd(x['ton_khoang']),
                 url=url(a['link'],'tiktok'), link='', day='2026-12-26', note=note, source='Kho TikTok')
        goods[key(r)] = r
    return goods, list(dict.fromkeys(warnings))


def key(x):
    fields = ('site','account','ref','line') if 'ref' in x else ('site','account','id')
    return json.dumps([x[k] for k in fields], ensure_ascii=False)


def read_csv(kind, text):
    check(isinstance(text,str) and 0 < len(text) <= 9000000, 'Chọn CSV UTF-8, tối đa 9 MB.')
    inp = io.StringIO(text.lstrip('\ufeff'), newline='')
    if kind == 'offers' and text.lstrip('\ufeff').startswith('Mã sản phẩm,'):
        check(catalog is not None, 'Cần bộ đọc CSV của bản Windows.')
        imported = catalog.imports(text)
        return [dict(r,site='shopee',account='kho',source='CSV Shopee',day='',note='') for r in imported['data']], imported['skip']
    header = OFFER if kind == 'offers' else ORDER
    rd = csv.DictReader(inp, delimiter=';' if ';' in inp.getvalue().splitlines()[0] else ',', strict=True)
    check(rd.fieldnames == header.split(','), 'Không đúng cột. Tải mẫu CSV trên màn hình này.')
    data = []
    try:
        for x in rd:
            check(len(x)==len(rd.fieldnames) and None not in x.values(), 'Sai số cột.')
            data.append((offer if kind=='offers' else order)({k:v.strip() for k,v in x.items()}, 'CSV'))
    except (ValueError,csv.Error) as exc:
        raise ValueError('Dòng '+str(rd.line_num)+' · '+str(exc)) from None
    check(data, 'Tệp chưa có dữ liệu.')
    return data, 0


def connect(folder):
    folder.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(folder/'commerce.sqlite', timeout=8)
    db.executescript("""
        create table if not exists entries(kind text,k text,body text,primary key(kind,k));
        create table if not exists stars(k text primary key);
        create table if not exists last_read(site text,account text,stamp text,note text,primary key(site,account));
        create table if not exists history(k text,body text,changed text default current_timestamp);
    """)
    return db


def save(db, kind, data):
    unique = {}
    for r in data:
        k = key(r)
        check(k not in unique or unique[k]==r, 'Có hai dòng khác nhau cùng mã. Hãy kiểm tra lại tệp.')
        unique[k] = r
    n = skipped = 0
    with db:
        db.execute('begin immediate')
        for k,r in unique.items():
            last = db.execute('select body from entries where kind=? and k=?',(kind,k)).fetchone()
            if last:
                prev = json.loads(last[0])
                if r == prev:
                    continue
                if kind == 'orders':
                    p, q = prev['state'], r['state']
                    check(not (prev['id'] and r['id'] and prev['id']!=r['id']), 'Trùng mã giao dịch nhưng khác sản phẩm.')
                    if ((p=='paid' and q in ('pending','confirmed')) or (p=='confirmed' and q=='pending')
                        or (p in ('cancelled','refunded') and q not in ('cancelled','refunded'))):
                        skipped += 1
                        continue
                    db.execute('insert into history(k,body) values(?,?)',(k,last[0]))
                elif r['day'] and prev['day'] > r['day']:
                    skipped += 1
                    continue
            db.execute('insert or replace into entries values(?,?,?)',(kind,k,json.dumps(r,ensure_ascii=False)))
            n += 1
    return dict(changed=n, skipped=skipped, repeated=len(data)-skipped-n)


def tracking(root, folder):
    tags = {}
    def add(site, tag, label):
        if tag:
            k = (site,tag)
            tags[k] = label if tags.get(k,label)==label else 'Trùng mã · cần kiểm tra'
    file = folder/'board.sqlite'
    if file.is_file():
        with closing(sqlite3.connect(file.resolve().as_uri()+'?mode=ro',uri=True)) as b:
            if b.execute("select 1 from sqlite_master where type='table' and name='boards'").fetchone():
                for body, in b.execute('select body from boards'):
                    x=json.loads(body)
                    match=re.search(r'/video/(\d+)',x.get('post','') or '')
                    if match and x.get('publishedTo')=='TT':
                        add('tiktok',match[1],'TikTok · '+x['id'])
                    for tag in x.get('sub',[]):
                        add('shopee',tag,x['c']+' · '+x['id'])
    for x in rows(root/'nguon'/'kenh-tong-hop'/'link-bai-da-dang.csv'):
        m = re.search(r'/video/(\d+)',x['link'])
        if m:
            add('tiktok',m[1],x['kenh']+' · '+x['ma'])
    return tags


def snapshot(db, root, folder):
    products, warnings = stocks(root)
    tags = tracking(root, folder)
    orders = []
    for kind,k,body in db.execute('select kind,k,body from entries'):
        x = json.loads(body)
        if kind == 'offers':
            if k not in products or not x['day'] or x['day']>=products[k]['day']:
                products[k]=x
        else:
            x['post']=tags.get((x['site'],x['tag']), '')
            orders.append(x)
    stars = {r[0] for r in db.execute('select k from stars')}
    for k,x in products.items():
        category,topic='Khác','Chưa phân loại'
        if catalog is not None:
            g = x['g'] if 'g' in x else catalog.group(x['n'])
            category,topic=catalog.rules[g][:2]
        x.update(key=k,star=k in stars,category=category,topic=topic)
    return dict(offers=list(products.values()), orders=orders, warnings=warnings,
                api=sources(db,warnings), today=datetime.now(TZ).date().isoformat(),
                headers=dict(offers=OFFER,orders=ORDER))


def sources(db,warnings):
    try:
        entries=api.status()
    except ValueError as e:
        warnings.append(str(e))
        return []
    for x in entries:
        row=db.execute('select stamp,note from last_read where site=? and account=?',(x['site'],x['account'])).fetchone()
        x['last']=(' · '.join(row) if row else '')
    return entries


def sync(db,site,account,kind,q,start,end):
    records,more=api.fetch(site,kind,q,start,end,account)
    mapped=[(offer if kind=='offers' else order)(r,'API') for r in records]
    return dict(**save(db,kind,mapped),more=more,found=len(records))


def automatic(db):
    if not LOCK.acquire(False):
        return {'done':0}
    done=0
    try:
        now=datetime.now(TZ)
        for x in api.status():
            if not x['auto']:
                continue
            args=x['site'],x['account']
            row=db.execute('select stamp from last_read where site=? and account=?',args).fetchone()
            if row and now-datetime.fromisoformat(row[0])<timedelta(hours=1):
                continue
            end=now.replace(hour=0,minute=0,second=0,microsecond=0)+timedelta(days=1)
            try:
                result=sync(db,*args,'orders','',end-timedelta(days=7),end)
                note=f"Đọc {result['found']} dòng · cập nhật {result['changed']} · bỏ qua {result['skipped']}"
                done+=1
            except Exception:
                note='Đọc đơn chưa thành công. Kiểm tra quyền và token.'
            with db:
                db.execute('insert or replace into last_read values(?,?,?,?)',(*args,now.isoformat(timespec='minutes'),note))
        return {'done':done}
    finally:
        LOCK.release()


SETUP=None


def configure():
    global SETUP
    import subprocess,sys
    if LOCK.locked():
        raise ValueError('Đang đọc sàn. Hãy mở cấu hình khi đọc xong.')
    with LOCK:
        if SETUP is None or SETUP.poll() is not None:
            SETUP=subprocess.Popen([sys.executable,'-B',str(HERE/'accounts_aff.py')],cwd=HERE)
    return {'ok':True}


def handle(o, folder=None, root=None):
    if folder is None:
        import board7
        folder = board7.dbroot
    root = root or (catalog.P if catalog is not None else HERE)
    action = o.get('action')
    with closing(connect(folder)) as db:
        if action=='shop.setup':
            return configure()
        if action=='shop.auto':
            return automatic(db)
        if action=='shop.list':
            return snapshot(db,root,folder)
        if action=='shop.star':
            k=o.get('key')
            check(isinstance(k,str) and 0<len(k)<=600 and type(o.get('on')) is bool, 'Mã không hợp lệ.')
            with db:
                db.execute('insert or ignore into stars values(?)' if o['on'] else 'delete from stars where k=?',(k,))
            return {'ok':True}
        kind=o.get('kind')
        check(kind in ('offers','orders'), 'Sai danh sách.')
        if action=='shop.import':
            data,skip=read_csv(kind,o.get('csv'))
            result=save(db,kind,data)
            result['skipped']+=skip
            return result
        check(action=='shop.sync','Lệnh không hợp lệ.')
        check(LOCK.acquire(False), 'Đang đồng bộ. Vui lòng chờ.')
        try:
            site=o.get('site')
            check(site in ('shopee','tiktok'), 'Chọn một sàn.')
            q=str(o.get('q','')).strip()
            check(len(q)<=120, 'Từ khóa tối đa 120 ký tự.')
            start=end=None
            if kind=='orders':
                start=datetime.fromisoformat(day(o.get('start'))).replace(tzinfo=TZ)
                end=datetime.fromisoformat(day(o.get('end'))).replace(tzinfo=TZ)+timedelta(days=1)
                check(0<(end-start).days<=7 and start<=datetime.now(TZ), 'Chọn từ 1 đến 7 ngày đã qua hoặc hôm nay.')
            return sync(db,site,ident(o.get('account')),kind,q,start,end)
        finally:
            LOCK.release()
