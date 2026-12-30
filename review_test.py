from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 t=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=.66)
 t.set_default_timeout(2200)
 errors=[]
 t.on('pageerror',lambda x: errors.append(str(x)))
 t.goto(Path(sys.argv[1] if len(sys.argv)>1 else 'preview/index.html').resolve().as_uri())
 def click(s):t.get_by_text(s,exact=True).first.click()
 def snap(s):
  if len(sys.argv)>2:t.screenshot(path=sys.argv[2]+s+'.jpg',quality=90)
 print(errors)
 assert t.locator('article').count()==12
 snap('library')
 click('Ghép sản phẩm')
 snap('product')
 click('Giữa')
 click('Xem ảnh bình luận')
 t.locator('#modal button').filter(has_text='Ảnh 3').click()
 assert t.evaluate("lookup(linkId).img===2 && lookup(linkId).frame===1")
 click('Duyệt sản phẩm mẫu')
 click('Chuyển video tiếp')
 click('Duyệt sản phẩm mẫu')
 click('Sang render')
 snap('render')
 click('Bán tự động')
 click('Mô phỏng render')
 click('Duyệt bản mẫu')
 click('Mô phỏng render')
 click('Duyệt bản mẫu')
 click('Mô phỏng render')
 click('Sang quản lý đăng')
 click('Thử chia 58 video')
 assert 'Lập lại cùng lô thêm 0 bài' in t.locator('#modal').inner_text()
 click('Trở về')
 click('Chọn kênh')
 click('Chọn video')
 click('Lập kế hoạch')
 click('Tiếp')
 snap('schedule')
 click('Tiếp')
 click('Chọn sản phẩm')
 click('Về kế hoạch')
 click('Tiếp')
 snap('confirm')
 click('Lưu lịch nháp')
 assert t.get_by_text('Nháp',exact=True).count()==2
 click('King Muse')
 snap('studio')
 click('Chi tiết')
 click('Quay lại')
 t.locator('textarea').first.fill('Lời mẫu')
 assert 'Chờ duyệt' in t.locator('#scene0').inner_text()
 click('Duyệt cảnh')
 click('Nhân vật')
 click('Áp dụng cho lô đã chọn')
 assert '0/3 cảnh đã duyệt' in t.locator('body').inner_text()
 click('Chỉnh điểm cắt')
 t.locator('#mark1').fill('12')
 t.locator('#mark2').fill('10')
 click('Áp dụng điểm cắt')
 assert 'tăng dần' in t.locator('#markError').inner_text()
 t.locator('#mark1').fill('4')
 click('Áp dụng điểm cắt')
 assert t.evaluate('cuts(project)[1]===4')
 for _ in range(3):click('Duyệt cảnh')
 click('Kiểm tra 3 cảnh')
 click('Chuyển sang render')
 assert t.evaluate('page===2 && chosen.size===1 && chosen.has(project)')
 click('Cổng trình duyệt')
 snap('gateway')
 click('Đối chiếu gốc')
 assert t.locator('tbody tr').count()==35
 print('UI OK',errors)
 print(t.evaluate("""()=>{
 let items=Array.from({length:58},(_,i)=>i), run=(existing=[],slots=hours)=>distribute(items,[0,1,2,3],slots,'2026-12-31',10,['23:00','06:00'],existing);
 let jobs=run(),count=[0,1,2,3].map(i=>jobs.filter(x=>x.c===i).length);
 if(count.join()!='15,15,14,14'||new Set(jobs.map(x=>x.i)).size!==58||run(jobs).length||jobs.filter(x=>x.day==='2026-12-31').length!==20)throw Error('bad distribution')
 if(run([],['05:00','06:00','23:00']).some(x=>x.time<'06:00'||x.time>='23:00'))throw Error('rest')
 let throws=0;for(let group of [['23:00'],['06:00','06:00']]){try{run([],group)}catch{throws++}}if(throws!==2)throw Error('time errors')
 if(run([{c:0,i:70,day:'2026-12-31',time:'06:00'}])[0].time!=='11:30')throw Error('conflict')
 return [count,jobs.at(-1),run(jobs).length]
 }"""))
 click('Tự động hóa')
 snap('command')
 def counts():return t.evaluate('campaign.plan.counts')
 assert counts()['waiting']==2500
 click('Thử 50 tài khoản')
 assert t.evaluate("campaign.plan.spec.personal") and counts()['waiting']==2500
 click('Chỉ cần link')
 assert counts()['ready']==2500
 click('2 Page lỗi')
 assert counts()['waiting']==100 and counts()['ready']==2400
 click('Thử khôi phục')
 assert counts()==dict(ready=1615,done=883,uncertain=1,comment=1,waiting=0)
 t.get_by_label("Ngày xem").select_option('9')
 t.get_by_label("Đích xem").select_option('49')
 click('Xem việc')
 assert 'P50-20270110-01' in t.locator('#modal').inner_text()
 click('Đóng')
 snap('resume')
 with t.expect_download() as d:
  click('Xuất lịch mẫu CSV')
 import csv
 with open(d.value.path(),encoding='utf-8-sig',newline='') as f:
  data=list(csv.reader(f))
 assert len(data)==2501 and len({row[4] for row in data[1:]})==2500
 click('Chỉ cần link')
 print(t.evaluate("""()=>{
 const {spec,rows,dates}=campaign.plan
 const personal=brief("50 tài khoản Facebook, mỗi một tài khoản một ngày tạo 5 post trong vòng 10 ngày")
 if(!personal.personal||personal.pages!==50||personal.span!==10||personal.qty!==5)throw Error('wrong destination')
 const unique=new Set(rows.map(x=>x.id))
 const stats=Object.groupBy(rows,x=>x.p+'/'+x.date)
 if(unique.size!==2500||Object.keys(stats).length!==500||Object.values(stats).some(a=>a.length!==5)||dates.length!==10||rows.some(r=>r.date>dates[9]||r.time>='23:00'||r.time<'06:00'))throw Error('quota')
 const prior=rows.slice(0,883).map(x=>({...x,status:'done'}))
 const resumed=scheduleBrief(spec,campaign.start,0,prior)
 if(resumed.counts.ready!==1617||resumed.rows.some((x,i)=>x.id!==rows[i].id||x.time!==rows[i].time))throw Error('resume')
 const busy=scheduleBrief(spec,campaign.start,0,[{...rows[0],id:'external'}])
 if(busy.counts.waiting!==1||busy.rows.at(-1).date!==dates[9])throw Error('occupied')
 const again=scheduleBrief(spec,campaign.start,0,rows.map(x=>({...x,status:'done'})))
 if(again.counts.ready!==0)throw Error('duplicate')
 return {days:dates.length,rows:rows.length,dayPageGroups:Object.keys(stats).length,after883:resumed.counts.ready,repeated:again.counts.ready}
 }"""))
 t.get_by_label("Lệnh chiến dịch").fill("12 Page, mỗi Page 3 bài mỗi ngày trong 7 ngày. Chỉ cần link.")
 click('Tính lịch mẫu')
 assert counts()['ready']==252
 t.get_by_label("Lệnh chiến dịch").fill("Làm đi")
 click('Tính lịch mẫu')
 assert t.evaluate('campaign.plan===null')
 click('Đã hiểu')
 click('Bắt buộc có giỏ')
 for w in [1366,1920,390]:
  t.set_viewport_size({'width':w,'height':768})
  for j in range(20):
   if j==14:continue
   t.evaluate('j=>{king=dark=[7,8,11].includes(j);go(j)}',j)
   assert not t.evaluate('document.documentElement.scrollWidth>innerWidth+2'),('overflow',w,j)
 print('errors',errors)
 assert not errors
 b.close()