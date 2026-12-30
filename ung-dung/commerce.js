// MinMin Affiliate · served only by the desktop host
const shop9=(()=>{
  const css=document.createElement('style')
  css.textContent=`
  .shop9{color:#18354c;max-width:1640px;margin:auto;font:14px/1.48 "Segoe UI",sans-serif}
  .shop9 .tray9,.shop9 .line9,.shop9 .labels9{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
  .shop9 .tray9{padding:14px 16px;justify-content:space-between;border-bottom:1px solid #dde6eb}
  .shop9 .labels9{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));align-items:end}
  .shop9 section,.shop9 .metrics9>div{background:white;border:1px solid #dce5ed;border-radius:14px;overflow:hidden}
  .shop9 .filters9{padding:16px;display:grid;gap:12px}
  .shop9 input,.shop9 select,.shop9 button,.shop9 a{font:inherit;min-width:0;height:auto;line-height:1.4}
  .shop9 button,.shop9 a{background:white;border:1px solid #cfdae3;border-radius:8px;padding:8px 12px;cursor:pointer;color:#163d55;font-weight:600;text-decoration:none}
  .shop9 button:hover,.shop9 a:hover,.shop9 button.on9{background:#e9f3ff;border-color:#98bcec;color:#144f9a}
  .shop9 button.run9{background:#006958;color:white;border-color:#006958}
  .shop9 button:disabled{opacity:.48;cursor:default}
  .shop9 label,.shop9 .sub9{font-size:12px;color:#546a7b;font-weight:500;display:block}
  .shop9 label input,.shop9 label select{margin-top:4px;display:block;width:100%;padding:8px 9px;font-size:14px;border:1px solid #cfdbe4;border-radius:7px;background:#fff;color:#19364c}
  .shop9 .search9{flex:1;min-width:190px;border:1px solid #cbd8e2;border-radius:8px;padding:9px 12px}
  .shop9 details{padding:12px 16px;border-top:1px solid #e5eaf1}
  .shop9 summary{font-weight:600;color:#265977;cursor:pointer}
  .shop9 .metrics9{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:12px;margin:14px 0}
  .shop9 .metrics9>div{padding:14px 17px}
  .shop9 .metrics9 strong{display:block;font-size:22px;letter-spacing:-.6px;line-height:1.55;overflow-wrap:anywhere}
  .shop9 .metrics9>div:first-child{background:#12324c;color:white}
  .shop9 .metrics9>div:first-child .sub9{color:#c0dbe3}
  .shop9 .table9{overflow-x:auto}
  .shop9 table{border-collapse:collapse;table-layout:auto;width:100%;min-width:780px;text-align:left;font-size:14px}
  .shop9 td,.shop9 th{border:0;border-bottom:1px solid #e4ebef;padding:13px 14px;vertical-align:middle;text-align:left;max-width:375px;white-space:normal;overflow-wrap:anywhere}
  .shop9 th{background:#f6f9fb;color:#4a6275;font-size:12px;text-transform:none;white-space:nowrap}
  .shop9 .cost9{color:#006956;font-weight:700;white-space:nowrap;font-variant-numeric:tabular-nums}
  .shop9 .name9{min-width:210px;max-width:470px}
  .shop9 .name9 b{font-size:14px;line-height:1.45;display:block;margin:4px 0}
  .shop9 .tag9{font-size:11px;font-weight:700;color:#164e68;background:#e2f2f7;border-radius:5px;padding:3px 6px;display:inline-block}
  .shop9 .tag9.shopee{background:#fff0e6;color:#a4440d}
  .shop9 .warn9{color:#885218;font-size:12px}
  .shop9 .actions9{display:flex;gap:6px;flex-wrap:wrap;min-width:124px;max-width:206px}
  .shop9 .actions9>*{font-size:12px;padding:6px 8px}
  .shop9 .msg9{padding:12px 16px;background:#e6f5ef;color:#045f50;border-radius:10px;margin:12px 0;overflow-wrap:anywhere}
  .shop9 .msg9.err9{color:#973c20;background:#fff0e8}
  .shop9 .nothing9{text-align:center;padding:35px 16px}
  .shop9 .nothing9 strong{display:block;margin:0 auto 7px;font-size:18px}
  .shop9 p{margin:10px 0}
  .shop9 [hidden]{display:none!important}
  `
  document.head.appendChild(css)
  const html=x=>String(x??'').replace(/[&<>"']/g,t=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[t])
  const clean=x=>String(x??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/đ/g,'d')
  const num=x=>x==null?'—':x.toLocaleString('vi-VN',{maximumFractionDigits:4})
  const money=x=>x==null?'—':num(x)+' ₫'
  const date=x=>x?x.split('-').reverse().join('/'):'Chưa rõ ngày'
  const titles={shopee:'Shopee',tiktok:'TikTok Shop'}
  const states={pending:'Chờ xác nhận',confirmed:'Đã chốt',paid:'Đã nhận',cancelled:'Đã hủy',refunded:'Đã hoàn'}
  const opt=(v,t)=>`<option value="${html(v)}">${html(t)}</option>`
  const opts=(a,first)=>opt('',first)+Object.entries(a).map(([k,v])=>opt(k,v)).join('')
  const unique=(a,k)=>[...new Set(a.map(x=>x[k]))].sort().map(x=>opt(x,x)).join('')
  const fields=(id,name,type='number')=>`<label>${name}<input data-field="${id}" type="${type}" min="0" ${type==='number'?'step="any" placeholder="Tất cả"':''}></label>`
  const select=(id,name,options)=>`<label>${name}<select data-field="${id}">${options}</select></label>`
  const btn=(job,t,c='')=>`<button type="button" data-job="${job}" class="${c}">${t}</button>`
  const metric=(a,b,c)=>`<div><span class="sub9">${a}</span><strong>${b}</strong><span class="sub9">${c}</span></div>`
  const filters={offers:{},orders:{}}
  let data,kind,F,page=0,seq=0,working=false,visible=[],view
  const targets=()=>data.api.filter(x=>x.site===F.site&&(!F.account||F.account===x.account))
  const tick=async()=>{
    if(!online)return
    try{
      const r=await ops6('shop.auto')
      if(r.done&&view?.isConnected&&!working)await perform('reload')
    }catch(e){if(view?.isConnected)report('Chưa đọc được lịch đồng bộ. Kiểm tra kết nối API.',true)}
  }
  if(online){setTimeout(tick,4000);setInterval(tick,600000)}
  function report(s,err=false){
    if(!view?.isConnected)return
    const el=$('msg9')
    if(!el)return
    el.className='msg9'+(err?' err9':'')
    el.hidden=!s
    el.textContent=s
  }
  async function open(i){
    const id=++seq
    kind=i===8?'offers':'orders'; F=filters[kind];page=0
    $('top').innerHTML=`<div><h1>${i===8?'Tìm sản phẩm':'Sổ hoa hồng'}</h1>${hint(i===8?'Đối chiếu mức hoa hồng trước khi chọn video.':'Đối soát theo giao dịch, tài khoản và bài đăng.')}</div><div class="bar"><button onclick="shop9.old()">${i===8?'Danh mục kênh':'Kế hoạch cũ'}</button><button class="primary" onclick="go(${i===8?10:8})">${i===8?'Sổ hoa hồng':'Tìm sản phẩm'}</button></div>`
    $('root').innerHTML='<div id="shop9" class="shop9">Đang đọc dữ liệu…</div>'
    view=$('shop9')
    try{
      const r=await ops6('shop.list')
      if(seq!==id||!view.isConnected)return
      data=r;render()
    }catch(e){if(id===seq&&view.isConnected)view.textContent=e.message}
  }
  function render(){
    const goods=kind==='offers',a=data[kind]
    view.innerHTML=`<section><div class="filters9">
      <div class="line9">${btn('all','Hai sàn')+btn('shopee','Shopee')+btn('tiktok','TikTok Shop')}
        <input class="search9" data-field="q" aria-label="Tìm kiếm" placeholder="${goods?'Tên sản phẩm, shop, mã hàng…':'Giao dịch, Sub-ID, mã video, mã hàng…'}">
        ${goods?btn('saved','★ Đã lưu'):btn('loose','Chưa ghép bài')}${btn('reset','Xóa lọc')}
      </div>
      <div class="labels9">${select('account','Nguồn / tài khoản',opt('','Tất cả')+unique([...a,...data.api],'account'))}
       ${goods?select('category','Ngành hàng',opt('','Tất cả')+unique(a,'category'))+fields('price','Giá tối đa (₫)')+fields('rate','Tỷ lệ từ (%)')+fields('fee','Hoa hồng từ (₫)')+fields('sales','Đã bán từ')+fields('rating','Đánh giá từ')+select('sort','Ưu tiên',opts({rate:'Tỷ lệ cao',sales:'Bán nhiều',rating:'Đánh giá cao',day:'Mới cập nhật'},'Hoa hồng cao')):
        select('state','Trạng thái',opts(states,'Tất cả'))+fields('start','Từ ngày','date')+fields('end','Đến ngày','date')+select('sort','Ưu tiên',opts({amount:'Hoa hồng cao'},'Ngày gần nhất'))}
      </div></div>
      <div class="tray9"><div class="line9">${btn('import','Nhập CSV','run9')+btn('sample','Tải mẫu')+btn('export','Xuất kết quả')+btn('reload','Đọc lại kho')}
      <input id="file9" type="file" accept=".csv,text/csv" hidden></div><div class="line9"><span id="status9" class="sub9"></span>${btn('setup','Kết nối API')}${btn('sync',goods?'Tìm trên sàn':'Đồng bộ đơn')}</div></div>
      <details><summary>${goods?'Nguồn dữ liệu và điều kiện chọn hàng':'Cách nhập báo cáo và kiểm tra tiền'} · Kết nối API</summary>
      <p>${goods?'Giá và hoa hồng tính theo một sản phẩm ở ngày ghi trên dòng. Kiểm tra lại đúng mẫu, tồn kho, điều kiện và tài khoản trước khi đăng. Link sản phẩm thông thường không xác nhận có hoa hồng. Nhận CSV theo mẫu hoặc CSV 9 cột Lấy link sản phẩm hàng loạt của Shopee. Dấu ≈ là phép tính giá × tỷ lệ.':
      'Mỗi dòng dùng đúng sàn, tài khoản, mã giao dịch và mã dòng. Shopee dùng conversionId và CONV. TikTok dùng ID đơn và ID SKU. Giữ mã dài ở dạng văn bản. pending = chờ, confirmed = sàn chốt, paid = đã nhận, cancelled = hủy, refunded = hoàn toàn bộ. Tiền chốt phải lấy từ báo cáo. Đơn chờ thiếu số tiền sẽ ước tính từ (giá trị − hoàn) × tỷ lệ nếu có đủ dữ liệu.'}</p>
      <p>Ngày dùng YYYY-MM-DD, tiền VND không có dấu phân nhóm. Sàn dùng shopee hoặc tiktok. Chọn riêng sàn để đọc API. ${goods?'Tìm theo từ khóa, tối đa 3 trang mỗi lượt.':'Chọn tối đa 7 ngày. Shopee ghi dự kiến theo chuyển đổi, TikTok ghi SETTLED vào đã chốt. Nhập báo cáo chi trả để xác nhận tiền về.'}</p>
      <p>${data.api.map(x=>titles[x.site]+' · '+html(x.account)+(x.auto?' · Tự đọc đơn · '+html(x.last||'Chờ lần đầu'):' · Thủ công')).join('<br>')||'Chưa có cấu hình API'}. Dùng Kết nối API để lưu trên máy. Sau khi lưu, chọn Đọc lại kho. Xem KET-NOI.md trong thư mục ứng dụng.</p>
      </details></section>
      <div id="msg9" role="status" hidden></div>
      <div id="metrics9" class="metrics9"></div><section id="result9"></section>
      <p class="warn9">${html(data.warnings.join(' '))} ${goods?'':'Các khoản hiển thị riêng theo trạng thái hiện tại. Dấu — nghĩa là chưa có số liệu. Mỗi giao dịch chỉ được ghép bài khi có mã đối chiếu.'}</p>`
    for(const el of view.querySelectorAll('[data-field]')){
      el.value=F[el.dataset.field]||''
      if(el.value==='')delete F[el.dataset.field]
      el.oninput=()=>{F[el.dataset.field]=el.value;page=0;draw()}
    }
    $('file9').onchange=async e=>{
      const file=e.target.files[0]
      e.target.value=''
      if(file)await perform('import',file)
    }
    view.onclick=e=>{
      const b=e.target.closest('[data-job]')
      if(b&&!b.disabled)perform(b.dataset.job)
    }
    draw()
  }
  function draw(){
    const goods=kind==='offers'
    for(const b of view.querySelectorAll('[data-job]')){
      const k=b.dataset.job
      b.classList.toggle('on9',k===(F.site||'all')||k==='loose'&&!!F.loose||k==='saved'&&!!F.saved)
    }
    const sync=view.querySelector('[data-job=sync]')
    sync.disabled=working||targets().length!==1
    $('status9').textContent=!F.site?'Chọn sàn để đồng bộ':targets().length===1?'API · '+targets()[0].account:targets().length?'Chọn tài khoản':'Chưa có API tương ứng'
    const terms=clean(F.q).trim().split(/\s+/)
    const matches=x=>{
      if(F.site&&x.site!==F.site||F.account&&x.account!==F.account)return false
      if(goods){
        if(F.saved&&!x.star||F.category&&x.category!==F.category)return false
        for(const k of ['fee','rate','sales','rating','price']){
          if(F[k]&&(x[k]==null||(k==='price'?x[k]>+F[k]:x[k]<+F[k])))return false
        }
      }else if(F.state&&F.state!==x.state||F.start&&x.day<F.start||F.end&&x.day>F.end||F.loose&&x.post&&!x.post.startsWith('Trùng mã'))return false
      const hay=clean([x.n,x.id,x.code,x.shop,x.topic,x.ref,x.line,x.tag,x.post,x.account].join(' '))
      return terms.every(w=>hay.includes(w))
    }
    const sort=F.sort||(goods?'fee':'day')
    visible=data[kind].filter(matches).sort((a,b)=>sort==='day'?b.day.localeCompare(a.day):(b[sort]??-1)-(a[sort]??-1))
    const total=visible.length
    const count=k=>num(visible.filter(x=>x.site===k).length)
    const sum=k=>{
      const rows=visible.filter(x=>x.state===k),known=rows.filter(x=>x.amount!=null)
      return metric(states[k],known.length?money(known.reduce((a,x)=>a+BigInt(x.amount),0n)):'—',rows.length+' dòng'+(rows.length>known.length?' · thiếu '+(rows.length-known.length)+' mức':''))
    }
    $('metrics9').innerHTML=goods?
      metric('Kết quả',num(total),'Theo bộ lọc')+metric('Shopee',count('shopee'),'Dòng sản phẩm')+metric('TikTok Shop',count('tiktok'),'Dòng sản phẩm')+metric('Đã lưu',num(visible.filter(x=>x.star).length),'Trong kết quả'):
      metric('Giao dịch',num(new Set(visible.map(x=>JSON.stringify([x.site,x.account,x.ref]))).size),total+' dòng báo cáo')+sum('pending')+sum('confirmed')+sum('paid')+metric('Hủy / hoàn',num(visible.filter(x=>['cancelled','refunded'].includes(x.state)).length),'Dòng bị loại')
    page=Math.max(0,Math.min(page,Math.ceil(total/15)-1))
    const lo=page*15,hi=Math.min(total,lo+15)
    const nav=`<div class="tray9"><strong>${goods?'Danh sách sản phẩm':'Chi tiết giao dịch'} · ${total?lo+1:0}–${hi} / ${total}</strong><div class="line9">${btn('prev','‹ Trước')+btn('next','Sau ›')}</div></div>`
    const heads=goods?['Sản phẩm / shop','Giá','Đã bán','Hoa hồng / SP','Nguồn','Thao tác']:['Ngày / sàn','Giao dịch / dòng','Sản phẩm','Mã theo dõi / bài','Trạng thái','Hoa hồng']
    $('result9').innerHTML=nav+(total?`<div class="table9"><table><thead><tr>${heads.map(x=>'<th>'+x+'</th>').join('')}</tr></thead><tbody>${visible.slice(lo,hi).map((x,i)=>row(x,lo+i)).join('')}</tbody></table></div>`:
    `<div class="nothing9"><strong>${data[kind].length?'Không có kết quả phù hợp':goods?'Kho chưa có sản phẩm':'Chưa có báo cáo giao dịch'}</strong>${data[kind].length?btn('reset','Xóa lọc'):'Tải mẫu và nhập CSV hoặc kết nối API của sàn.'}</div>`)
    $('result9').querySelector('[data-job=prev]').disabled=page===0
    $('result9').querySelector('[data-job=next]').disabled=hi===total
    view.querySelector('[data-job=export]').disabled=!total
  }
  function row(x,i){
    const badge=`<span class="tag9 ${x.site}">${titles[x.site]}</span>`
    if(kind==='orders')return `<tr><td>${badge}<b class="sub9">${date(x.day)}</b></td><td>${html(x.ref)}<span class="sub9">${html(x.line)} · ${html(x.account)} · ${html(x.source)}</span></td><td>${html(x.id||'—')}</td><td>${html(x.tag||'—')}<span class="sub9">${html(x.post||'Chưa ghép bài')}</span></td><td>${states[x.state]}</td><td class="cost9">${money(x.amount)}</td></tr>`
    const code=html((x.code?x.code+' · ':'')+x.id)
    const video=x.site==='shopee'&&R7.snap.rows.some(y=>y.sku===x.id)
    return `<tr><td class="name9">${badge} <span class="sub9" style="display:inline">${html(x.topic)} · ${code}</span>
      <b>${html(x.n)}</b><span class="sub9">${html(x.shop)} ${x.rating!=null?' · '+num(x.rating)+' ★':''}</span>
      ${x.note?'<span class="warn9">'+html(x.note)+'</span>':''}</td>
      <td>${money(x.price)}</td><td>${html(x.s||num(x.sales))}${x.stock!=null?'<span class="sub9">Tồn ≈ '+num(x.stock)+'</span>':''}</td>
      <td class="cost9">${x.calculated?'≈ ':''}${money(x.fee)}<span class="sub9">${x.rate==null?'—':num(x.rate)+'%'}</span></td>
      <td>${date(x.day)}<span class="sub9">${html(x.source)} · ${html(x.account)}</span></td>
      <td><div class="actions9">${btn('star:'+i,x.star?'★ Đã lưu':'☆ Lưu',x.star?'on9':'')}
      ${x.url?btn('url:'+i,'Chép link SP'):''}${x.link?btn('link:'+i,'Chép link AFF'):''}${video?btn('video:'+i,'Duyệt video'):''}${x.site==='shopee'&&x.url?btn('plan:'+i,'Lập chiến dịch'):''}${x.source==='Kho Shopee'?btn('muse:'+i,'Soạn cho Muse'):''}</div></td></tr>`
  }
  function csv(sample){
    const header=data.headers[kind],a=[header]
    const encode=v=>{
      const s=String(v??'')
      return '"'+(/^[\s]*[=+@-]/.test(s)?"'":'')+s.replace(/"/g,'""')+'"'
    }
    if(!sample)for(const x of visible){
      const r=kind==='offers'?[x.site,x.account,x.id,x.n,x.shop,x.price,x.rate,x.fee,x.sales,x.rating,x.url,x.link,x.day]:
        [x.site,x.account,x.ref,x.line,x.day,x.id,x.tag,x.state,'','','',x.state==='pending'?x.amount:'',['confirmed','paid'].includes(x.state)?x.amount:'']
      a.push(r.map(encode).join(','))
    }
    const link=document.createElement('a')
    link.href=URL.createObjectURL(new Blob(['\ufeff'+a.join('\r\n')+'\r\n'],{type:'text/csv;charset=utf-8'}))
    link.download=(sample?'Mau-':'MinMin-')+(kind==='offers'?'san-pham':'hoa-hong')+'.csv'
    link.click()
    setTimeout(()=>URL.revokeObjectURL(link.href),5000)
  }
  async function perform(job,file){
    const [k,i]=job.split(':'),x=visible[i],id=seq
    if(working)return
    if(['all','shopee','tiktok'].includes(k)){F.site=k==='all'?'':k;page=0;draw();return}
    if(k==='reset'){F=filters[kind]={};page=0;render();return}
    if(k==='saved'||k==='loose'){F[k]=!F[k];page=0;draw();return}
    if(k==='prev'||k==='next'){page+=k==='prev'?-1:1;draw();return}
    if(k==='sample'||k==='export'){csv(k==='sample');return}
    if(k==='import'&&!file){$('file9').click();return}
    if(k==='video'){Object.assign(R7,{scope:'all',mode:'all',term:x.id,offset:0,activated:true});go(13);return}
    if(k==='plan'){campaign9.product=x.id;go(15);return}
    if(k==='muse'){
      working=true
      try{
        report('Đang đối chiếu ảnh, mã hàng và hàng đợi…')
        const r=await ops6('campaign.muse',{sku:x.id,url:x.url})
        if(id!==seq||!view.isConnected)return
        campaign9.seed=r.brief;L8.tab=2;L8.brief=null;go(14)
      }catch(e){if(id===seq)report(e.message,true)}finally{working=false}
      return
    }
    working=true
    const target=kind
    try{
      if(k==='setup'){
        await ops6('shop.setup')
        if(id===seq)report('Lưu tài khoản trong cửa sổ Windows, rồi bấm Đọc lại kho.')
        return
      }
      if(k==='link'||k==='url'){
        await navigator.clipboard.writeText(x[k])
        if(id===seq)report(k==='url'?'Đã chép đường dẫn sản phẩm.':'Đã chép link AFF. Kiểm tra tài khoản và mã theo dõi trước khi đăng.')
        return
      }
      if(k==='star'){
        await ops6('shop.star',{key:x.key,on:!x.star})
        if(id===seq&&view.isConnected){x.star=!x.star;draw()}
        return
      }
      let msg='Đã đọc lại kho.'
      if(k==='import'||k==='sync'){
        if(file&&file.size>9000000)throw Error('CSV vượt 9 MB.')
        if(k==='sync'&&kind==='orders'&&(!F.start||!F.end||F.end<F.start))throw Error('Chọn đủ ngày bắt đầu và kết thúc.')
        report(file?'Đang kiểm tra CSV…':'Đang lấy dữ liệu của sàn…')
        const opt=file?{csv:new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer())}:{site:F.site,account:targets()[0].account,start:F.start,end:F.end,q:F.q||''}
        const r=await ops6('shop.'+k,{kind:target,...opt})
        msg=`Đã cập nhật ${r.changed} dòng · ${r.repeated} trùng · ${r.skipped} bỏ qua.`+(r.more?' Sàn còn kết quả. Thu hẹp từ khóa để xem thêm.':'')
      }
      const fresh=await ops6('shop.list')
      if(id===seq&&view.isConnected){
        data=fresh
        if(file){F=filters[kind]={};page=0}
        render();report(msg)
      }
    }catch(e){
      if(id===seq)report(k==='link'||k==='url'?'Trình duyệt chưa cho phép ghi bảng tạm.':e.message,true)
    }finally{working=false;if(view?.isConnected&&$('status9'))draw()}
  }
  const self={legacy:false,open,old(){self.legacy=true;try{go(tab)}finally{self.legacy=false}}}
  return self
})()
