"""Facebook inventory. Only Page fields and the assigned GPM identity are persisted."""
import json, os, re, time, threading
from collections import Counter
import board7 as b
from board7 import need
import source7 as src

UUID = re.compile(r'[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}')
NUM = re.compile(r'[1-9]\d{4,24}')
job = threading.Lock()
active = ''
stop = threading.Event()
candidates = {}
def init(c):
    c.execute("""create table if not exists accounts22 (
        uid text primary key, name text, actor text default '', stamp text default '',
        state text default 'new', note text default '', daily integer default 0, due real default 0)""")
    c.execute("""create table if not exists pages22 (
        uid text, page text, label text, avatar text, post text, shopee text, stamp text,
        present integer, primary key(uid,page))""")
    c.execute("""create table if not exists routes22 (
        page text primary key, uid text, source text, label text)""")
    from browser8 import profiles
    name, uid = profiles['FB']
    c.execute("insert or ignore into accounts22(uid,name) values (?,?)",(uid,name))

def local():
    return {k:v[0] for k,v in src.DATA['pages'].items() if re.fullmatch(r'F\d{2}',k)}

def code(pid):
    from browser8 import fb
    return next((k for k,v in fb.items() if v==pid),'F'+pid)

def routes(c):
    init(c)
    rows = c.execute("""select r.*,a.name,a.state,a.stamp,p.present,p.label current_label,p.post,p.shopee
        from routes22 r join accounts22 a on a.uid=r.uid
        left join pages22 p on p.uid=r.uid and p.page=r.page""")
    return {code(r['page']):dict(uid=r['uid'],profile=r['name'],page=r['page'],label=r['label'],
            source=r['source'],valid=bool(r['present'] and r['state'] in ('ok','partial')
                and r['label']==r['current_label'] and r['post']!='no' and r['shopee']!='no')) for r in rows}

def stamp(route):
    return {k:route[k] for k in ('uid','profile','page','label','source')}

def view(c,book):
    labels=dict(src.DATA['pages'])
    for d in book.values():
        if d.get('route22'):
            labels[d['c']]=[d['route22']['label'],'Facebook']
    return labels

def target(x,d):
    r=d.get('route22')
    if not r:return x
    need(x['c']==r['source'] and code(r['page'])==d['c'] and x['c'] in local(),
         'Nguồn video hoặc Page đã thay đổi. Kiểm tra lại phiếu.')
    return dict(x,c=d['c'])

def ensure(c,d):
    r=routes(c).get(d['c'])
    need(r and r['valid'] and stamp(r)==d['route22'],
         'Page hoặc hồ sơ đã thay đổi. Quét lại trước khi hẹn đăng.')
    return stamp(r)

def snapshot():
    from browser8 import fb
    with b.lock,b.db() as c:
        r=routes(c)
        a=[dict(x) for x in c.execute('select uid,name,actor,stamp,state,note,daily from accounts22 order by rowid')]
        pages=[]
        for row in c.execute('select * from pages22 order by label collate nocase'):
            d=dict(row)
            k=code(d['page'])
            d.update(channel=k,selected=r.get(k,{}).get('uid')==d['uid'],source=k if k in fb else '')
            if d['selected']:d.update(source=r[k]['source'],valid=r[k]['valid'])
            pages.append(d)
        return dict(accounts=a,pages=pages,local=local(),known=fb,active=active)

def discover(term):
    import gateway12 as g
    term=' '.join(str(term).split())
    need(len(term)<=100,'Tên hồ sơ quá dài.')
    s=g.Session(os.getenv('GPM_MCP_TOKEN',''))
    s.begin()
    rows=s.listing(term or None)
    counts=Counter(name for name,uid in rows if isinstance(name,str))
    seen={}
    for name,uid in rows:
        if (isinstance(name,str) and 0<len(name)<=100 and counts[name]==1 and
                UUID.fullmatch(str(uid)) and not re.search(r'[\x00-\x1f]',name) and
                (term.casefold() in name.casefold() if term else re.search(r'facebook|(?:^|[\W_])fb(?=$|[^a-z])',name,re.I))):
            seen[uid]=name
    candidates.clear()
    candidates.update(seen)
    return dict(items=[dict(uid=k,name=v) for k,v in seen.items()])

def link(o):
    uid=o.get('uid')
    name=candidates.get(uid)
    need(name and o.get('name')==name,'Dò lại đúng hồ sơ GPM trước khi thêm.')
    with b.lock,b.db() as c:
        init(c)
        other=c.execute('select name from accounts22 where uid=?',(uid,)).fetchone()
        need(not other or other[0]==name,'Tên hồ sơ đã đổi. Đối chiếu lại trước khi dùng.')
        c.execute('insert or ignore into accounts22(uid,name) values (?,?)',(uid,name))

def choose(items):
    import live8
    need(isinstance(items,list) and len(items)<=500,'Chọn tối đa 500 Page.')
    with b.lock,b.db() as c:
        init(c)
        live8.init(c)
        selected={}
        for it in items:
            need(isinstance(it,dict),'Thiếu dữ liệu Page.')
            pid,uid,source=it.get('page'),it.get('uid'),it.get('source')
            need(isinstance(pid,str) and NUM.fullmatch(pid) and pid not in selected,'Mỗi Page chỉ được chọn một hồ sơ.')
            row=c.execute("""select p.label,p.post,p.shopee from pages22 p join accounts22 a on p.uid=a.uid
                where p.uid=? and page=? and present=1 and a.state in ('ok','partial')""",(uid,pid)).fetchone()
            need(row and row['label']==it.get('label'),'Page chưa quét được hoặc đã đổi tên. Kiểm tra lại.')
            need(row['post']!='no' and row['shopee']!='no','Page báo không đủ quyền. Kiểm tra lại.')
            need(source in local() and (code(pid) not in local() or code(pid)==source),
                 'Chọn đúng kho video cho từng Page.')
            selected[pid]=(uid,source,row['label'])
        busy={json.loads(v[0])['id'] for v in c.execute("select data from dispatch8 where state not in ('done','cancelled','held')")}
        for d in b.records(c).values():
            if d.get('route22') and d['id'] in busy:
                r=d['route22']
                need(selected.get(r['page'])==(r['uid'],r['source'],r['label']),'Còn lịch đang chờ. Giữ nguyên Page và tài khoản của lịch đó.')
        c.execute('delete from routes22')
        c.executemany('insert into routes22(page,uid,source,label) values (?,?,?,?)',[(k,*v) for k,v in selected.items()])

def store(uid,result):
    stamp0=b.now()
    found=result['pages']
    complete=result.get('complete') and len(found)>0
    with b.lock,b.db() as c:
        init(c)
        c.execute('update pages22 set present=0 where uid=?',(uid,))
        for d in found:
            need(NUM.fullmatch(d['page']) and 0<len(d['label'])<=150,'Dữ liệu Page không hợp lệ.')
            c.execute('insert or replace into pages22 values(?,?,?,?,?,?,?,1)',
               (uid,d['page'],d['label'],d.get('avatar',''),d['post'],d['shopee'],stamp0))
        c.execute("""update accounts22 set actor=?,stamp=?,state=?,note=?,due=? where uid=?""",
          (result.get('actor',''),stamp0,'ok' if complete else 'partial',result['note'],time.time()+86400,uid))

def account(c,uid):
    init(c)
    a=c.execute('select * from accounts22 where uid=?',(uid,)).fetchone()
    need(a,'Chọn hồ sơ Facebook đã thêm.')
    return dict(a)

def failure(uid,note):
    with b.lock,b.db() as c:
        init(c)
        c.execute("update accounts22 set state='error',note=?,daily=0,due=0 where uid=?",(note,uid))

def detail(uid,pid,result):
    need(result.get('page')==pid and result.get('post') in ('yes','hint','no','unknown')
         and result.get('shopee') in ('yes','hint','no','unknown'),'Không xác nhận được Page vừa kiểm tra.')
    with b.lock,b.db() as c:
        updated=c.execute('''update pages22 set post=?,shopee=?,stamp=? where uid=? and page=? and label=? and present=1''',
                    (result['post'],result['shopee'],b.now(),uid,pid,result['label']))
        need(updated.rowcount==1,'Page đã đổi. Quét lại danh sách.')
        c.execute("update accounts22 set note=? where uid=?",('Đã kiểm tra '+result['label']+'. Xem hai cột quyền bên dưới.',uid))

def scan(ids,pid=None):
    import live8
    global active
    uid=None
    try:
        for uid in ids:
            if stop.is_set():break
            active=uid
            try:
                live8.guard()
                with b.lock,b.db() as c:
                    a=account(c,uid)
                    live8.init(c)
                    need(not c.execute("select 1 from dispatch8 where state in ('working','posting','posted','commenting')").fetchone(),
                         'Đang có lượt đăng hoặc kiểm tra bình luận. Đợi xong rồi quét.')
                    chosen=None
                    if pid:
                        item=c.execute('select label from pages22 where uid=? and page=? and present=1',(uid,pid)).fetchone()
                        need(item,'Quét lại hồ sơ trước khi kiểm tra Page.')
                        chosen=dict(page=pid,label=item[0])
                result=live8.drive(dict(op='pages22',net='FB',assigned=[a['name'],uid],inspect=chosen))
                if pid:detail(uid,pid,result)
                else:store(uid,result)
            except Exception as e:
                failure(uid,str(e)[:190] if isinstance(e,ValueError) else 'Không đọc được danh sách Page. Đã dừng quét.')
                break
    finally:
        active=''
        live8.lock.release()
        job.release()

def start(ids,pid=None):
    import live8
    global active
    need(isinstance(ids,list) and 0<len(ids)<=100 and all(isinstance(k,str) for k in ids) and len(ids)==len(set(ids)),
         'Chọn từ 1 đến 100 hồ sơ khác nhau.')
    if pid is not None:need(len(ids)==1 and isinstance(pid,str) and NUM.fullmatch(pid),'Chọn một Page đã quét.')
    need(job.acquire(False),'Đang quét hồ sơ. Đợi lượt hiện tại kết thúc.')
    try:
        with b.lock,b.db() as c:
            for uid in ids:account(c,uid)
        live8.guard()
        need(live8.lock.acquire(False),'Đang kiểm tra trình duyệt.')
        stop.clear()
        active=ids[0]
        try:threading.Thread(target=scan,args=(ids,pid),daemon=True).start()
        except Exception:
            active=''
            live8.lock.release()
            raise
    except Exception:
        job.release()
        raise

def daily():
    # Registered by the desktop only. Scheduled scans need an explicit opt-in, and stop on error.
    import live8
    while True:
        time.sleep(60)
        if active:continue
        try:
            live8.guard()
            with b.lock,b.db() as c:
                init(c)
                todo=[r[0] for r in c.execute('select uid from accounts22 where daily=1 and due<=? order by due limit 1',(time.time(),))]
            if todo:start(todo)
        except (ValueError,OSError):continue

def handle(o):
    op=o['action'][6:]
    if op=='discover':return discover(o.get('term',''))
    if op=='link':link(o)
    elif op=='scan':start(o.get('ids'),o.get('page'))
    elif op=='stop':stop.set()
    elif op=='choose':choose(o.get('items'))
    elif op=='daily':
        uid=o.get('uid')
        with b.lock,b.db() as c:
            a=account(c,uid)
            on=o.get('on') is True
            need(not on or a['state']=='ok','Cần quét hoàn tất một lần để bật tự đồng bộ.')
            c.execute('update accounts22 set daily=?,due=? where uid=?',(int(on),time.time()+86400,uid))
    elif op!='state':raise ValueError('Yêu cầu Page không hợp lệ.')
    return snapshot()
