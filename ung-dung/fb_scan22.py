"""Read only the visible managed Pages list. Never switch identities or open a composer."""
import re, time
from urllib.parse import urlsplit, parse_qs
from board7 import need
from pages22 import NUM

MANAGED=re.compile(r'^(?:các )?(?:trang (?:mà )?(?:bạn|mình) (?:đang )?quản lý|pages (?:that )?you manage|your pages|trang của bạn)(?:\s*[\(·:]?\s*\d+\)?)?$',re.I)
MORE=re.compile(r'^(?:xem thêm(?: trang)?|see more(?: pages)?|load more(?: pages)?|hiển thị thêm)$',re.I)
DENY=re.compile(r'^(?:xem thêm|see more|chuyển ngay|switch now|message|nhắn tin|create|tạo trang mới|quản lý|manage|chuyển|switch|xem tất cả|see all|cài đặt|settings|facebook|trang|pages)$',re.I)
BAD={'me','login','checkpoint','people','watch','notifications','marketplace','pages','home.php','gaming','reels','reel','profile.php','groups','settings','help','privacy','events','friends','stories','messages','ads','bookmarks','business','photo','photo.php','share','search','policies','hashtag','dialog','policies','l.php','permalink.php','posts','videos','saved','accounts','professional_dashboard'}
def tidy(v):
    return ' '.join(str(v or '').replace('\u200b','').split())

def address(url):
    try:u=urlsplit(url)
    except ValueError:return None
    if u.scheme!='https' or u.netloc!='www.facebook.com':return None
    path=u.path.strip('/')
    if path=='profile.php':
        pid=parse_qs(u.query).get('id',[])
        if len(pid)==1 and NUM.fullmatch(pid[0]):return pid[0],'/profile.php?id='+pid[0]
    if NUM.fullmatch(path):return path,'/'+path
    if re.fullmatch(r'people/[^/]+/[1-9]\d{4,24}',path):return path.split('/')[-1],'/'+path
    if path.casefold() not in BAD and re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]{1,99}',path) and not path.endswith('.php'):
        return '','/'+path
    return None

def page_id(tab):
    found=set()
    for v in [tab.url]+tab.locator('link[rel="canonical"],meta[property="og:url"],meta[property="al:android:url"],meta[property="al:ios:url"]').evaluate_all('els=>els.map(e=>e.href||e.content||"")'):
        m=re.fullmatch(r'fb://page/([1-9]\d{4,24})/?',v)
        a=address(v)
        if m:found.add(m[1])
        elif a and a[0]:found.add(a[0])
    return found.pop() if len(found)==1 else ''

def evidence(texts):
    values={tidy(x).casefold() for x in texts if len(str(x))<120}
    def check(no,yes,weak):
        if values.intersection(no):return 'no'
        if values.intersection(yes):return 'yes'
        if values.intersection(weak):return 'hint'
        return 'unknown'
    return (check({'không thể đăng bài','bạn không thể đăng bài trên trang này','you cannot post on this page','you can’t post on this page'},
                  {'bạn có quyền tạo nội dung','you can create content','quyền đăng bài đã được cấp','bạn có thể đăng với tư cách trang'},
                  {'tạo bài viết','tạo thước phim','create post','create reel','tạo bài đăng'}),
            check({'không đủ điều kiện gắn sản phẩm shopee','không thể gắn sản phẩm shopee','shopee tagging unavailable'},
                  {'gắn sản phẩm shopee','gắn thẻ sản phẩm shopee','tag shopee products','đã liên kết với shopee affiliate'},
                  {'gắn thẻ sản phẩm','tag products','thêm sản phẩm','add products','tiếp thị liên kết','affiliate partnerships'}))

# Scope to one labelled region. At the next peer heading ("Suggested Pages", etc.) stop.
EXTRACT=r"""h=>{
 const clean=s=>(s||'').replace(/\s+/g,' ').trim()
 const main=h.closest('[role=main],main')||document.body
 const enclosing=h.closest('[role=region],section')
 const region=enclosing?.querySelector('a[href]')?enclosing:main
 const before=(a,b)=>!!(a.compareDocumentPosition(b)&Node.DOCUMENT_POSITION_FOLLOWING)
 const visible=e=>!!(e.offsetWidth||e.offsetHeight||e.getClientRects().length)
 const all=[...region.querySelectorAll('h1,h2,h3,h4,[role=heading]')]
 const end=all.find(el=>before(h,el)&&visible(el)&&/gợi ý|đề xuất|khám phá|suggested|recommend|đã thích|đang theo dõi|discover|đã theo dõi|lời mời|invitations|pages you like|pages you follow|tạo trang mới/i.test(el.innerText))
 const inside=el=>before(h,el)&&(!end||before(el,end))&&visible(el)
 const rows=[]
 for(const a of region.querySelectorAll('a[href]')){
  if(!inside(a)||a.closest('nav,aside,[role=navigation],[role=complementary],[role=feed]'))continue
  const row=a.closest('[role=listitem],article,[role=row],li,[role=article]')||(a.parentElement?.querySelectorAll('a[href]').length===1?a.parentElement:a)
  const label=clean(a.innerText||a.getAttribute('aria-label')||a.querySelector('img')?.alt)
  if(!label||label.length>150)continue
  const badges=row?[...row.querySelectorAll('button,[role=button],[role=status],[role=alert],span')].filter(visible).map(b=>clean(b.innerText)).filter(x=>x.length<110).slice(0,80):[]
  const img=a.querySelector('img')||row?.querySelector('img')
  let avatar=''
  if(img?.complete&&img.naturalWidth)try{
   const c=document.createElement('canvas');c.width=c.height=48;c.getContext('2d').drawImage(img,0,0,48,48);avatar=c.toDataURL('image/jpeg',.74)
  }catch{}
  rows.push({label,url:a.href,badges,avatar})
  if(rows.length>1000)break
 }
 const more=[...region.querySelectorAll('button,[role=button]')].filter(e=>inside(e)&&/^(xem thêm( trang)?|see more( pages)?|load more( pages)?|hiển thị thêm)$/i.test(clean(e.innerText)))
 return {rows,more:more.length,moreText:more.length===1?clean(more[0].innerText):'',bounded:!!end||region!==main}
}"""

def page_evidence(tab,expected):
    if not expected or page_id(tab)!=expected:return []
    # Don't infer authority from a public Page or from a visitor's ability to write on it.
    main=tab.locator('main,[role=main]').first
    if not main.count():return []
    badges=main.locator('button,[role=button],[role=status],[role=alert],h2,[role=heading]').evaluate_all(
        'es=>es.filter(e=>e.offsetWidth&&e.offsetHeight&&!e.closest("article,[role=article],[role=feed]")).map(e=>e.innerText).slice(0,180)')
    if not any(re.fullmatch(r'quản lý trang|manage page|bảng điều khiển chuyên nghiệp|professional dashboard|chỉnh sửa trang|edit page',tidy(t),re.I) for t in badges):
        return []
    return badges

def managed(tab,verify,wait,clock=time.monotonic):
    deadline=clock()+65
    rows={}
    stable=0
    expected=0
    finished=False
    for step in range(45):
        verify(tab)
        matches=[h for h in tab.get_by_role('heading',name=MANAGED).all() if h.is_visible()]
        need(len(matches)==1,'Chưa thấy đúng mục “Trang bạn quản lý”. Kiểm tra đăng nhập và ngôn ngữ Facebook. Không lấy Page gợi ý.')
        h=matches[0]
        count=re.search(r'(\d+)\)?$',tidy(h.inner_text()))
        if count:expected=int(count[1])
        batch=h.evaluate(EXTRACT)
        before=len(rows)
        for r in batch['rows']:
            dest=address(r['url'])
            label=tidy(r['label'])
            if not dest or not label or DENY.fullmatch(label):continue
            if dest in rows:
                old=rows[dest]
                if old['label']!=label:
                    if label.lower().startswith(('ảnh đại diện','profile picture')):continue
                    if not old['label'].lower().startswith(('ảnh đại diện','profile picture')):old['ambiguous']=True
                    else:old['label']=label
                old['avatar']=old['avatar'] or r['avatar']
                old['badges']=(old['badges']+r['badges'])[:100]
            else:rows[dest]=dict(r,label=label)
        if clock()>deadline or len(rows)>500:break
        if batch['more']:
            if batch['more']!=1:break
            more=tab.get_by_role('button',name=MORE).all()
            more=[x for x in more if x.is_visible()]
            if len(more)!=1 or not MORE.fullmatch(batch['moreText']):break
            if step>0 and len(rows)==before:break
            more[0].click(timeout=2500)
            stable=0
        else:
            stable=stable+1 if before==len(rows) else 0
            if stable>=3:
                finished=True
                break
            tab.evaluate('()=>window.scrollTo(0,document.scrollingElement.scrollHeight)')
        wait(850)
    return rows,finished,expected

def collect(tab,verify,navigate,clock=time.monotonic):
    start=clock()
    navigate(tab,'/me/')
    actor=tab.locator('main h1,[role=main] h1,[role=main] [role=heading][aria-level="1"]').all()
    actor=next((tidy(x.inner_text())[:100] for x in actor if x.is_visible()),'')
    active=page_id(tab)
    signals=page_evidence(tab,active)
    navigate(tab,'/pages/?category=your_pages')
    rows,complete,expected=managed(tab,verify,tab.wait_for_timeout,clock)
    found={}
    missing=0
    conflict=set()
    for (pid,path),r in sorted(rows.items(),key=lambda t:not t[0][0]):
        if r.get('ambiguous'):
            missing+=1
            continue
        badges=r['badges'][:]
        if pid and active==pid:badges+=signals
        if not pid:
            if clock()-start>124:
                missing+=1
                continue
            navigate(tab,path)
            pid=page_id(tab)
            if not pid or not any(h.is_visible() for h in tab.get_by_role('heading',name=r['label'],exact=True).all()):
                missing+=1
                continue
            badges+=page_evidence(tab,pid)
        if pid in found and found[pid]['label']!=r['label']:
            conflict.add(pid)
            continue
        post,shopee=evidence(badges)
        avatar=r['avatar'] if re.fullmatch(r'data:image/jpeg;base64,[A-Za-z0-9+/=]{12,8500}',r['avatar']) else ''
        if pid in found:
            prev=found[pid]
            def merge(v,w):return next(a for a in ('no','yes','hint','unknown') if a in (v,w))
            post,shopee=merge(post,prev['post']),merge(shopee,prev['shopee'])
            avatar=avatar or prev['avatar']
        found[pid]=dict(page=pid,label=r['label'],avatar=avatar,post=post,shopee=shopee)
    for pid in conflict:found.pop(pid,None)
    missing+=len(conflict)
    need(found,'Không đọc được Page có ID rõ ràng trong danh sách quản lý. Kiểm tra phiên Facebook. Giữ kết quả cũ.')
    complete=complete and not missing and (not expected or len(found)==expected)
    note=f'Đã đọc {len(found)} Page có ID.'
    if not complete:note+=f' Quét một phần. {missing} mục chưa khớp ID hoặc tên.' if missing else ' Danh sách có thể còn trang chưa tải.'
    return dict(actor=actor,pages=list(found.values()),complete=complete,note=note)

def run(t,inspect=None):
    import browser8 as engine, live8
    def check(t):
        live8.guard()
        engine.guard(t,'FB')
        need(not re.search(r'^/(login|recover|checkpoint|captcha|two_step_verification|auth_platform)',urlsplit(t.url).path,re.I),
             'Facebook yêu cầu đăng nhập hoặc xác minh. Đã dừng quét.')
        need(not t.locator('input[type=password]:visible').count(),'Facebook yêu cầu đăng nhập. Đã dừng quét.')
    def visit(t,path):
        live8.guard()
        engine.nav(t,'FB',path)
        check(t)
    if inspect:
        pid=inspect['page']
        need(NUM.fullmatch(pid),'ID Page không hợp lệ.')
        visit(t,'/profile.php?id='+pid)
        need(page_id(t)==pid and any(el.is_visible() for el in t.get_by_role('heading',name=inspect['label'],exact=True).all()),
             'Tên và ID không khớp trên trang chi tiết. Quét lại Page.')
        post,shopee=evidence(page_evidence(t,pid))
        return dict(page=pid,label=inspect['label'],post=post,shopee=shopee)
    return collect(t,check,visit)
