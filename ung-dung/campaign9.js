const campaign9=(()=>{
  const stateNames={preview:'Dự kiến',removed:'Đã gỡ',draft:'Nháp',approved:'Đã duyệt',released:'Có URL',hold:'Giữ lại',cancelled:'Bỏ lịch',armed:'Đã hẹn',working:'Đang kiểm tra',posting:'Đang đăng',posted:'Đã gửi bài',commenting:'Bình luận',unknown:'Cần đối chiếu',done:'Đã xác minh',held:'Đã dừng'}
  const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c])
  const call=(a,d={})=>ops6('campaign.'+a,d)
  const fmt=x=>x==null?'—':x.toLocaleString('vi-VN')
  const money=n=>n==null?'—':fmt(n)+' ₫'
  const btn=(action,label,cls='')=>`<button type="button" class="${cls}" data-action="${action}">${label}</button>`
  const item=(label,value,tip)=>`<div><span class="sub9">${label}</span><strong>${value}</strong><span class="sub9">${tip}</span></div>`
  const field=(id,title,value,t='text',attrs='')=>`<label>${title}<input id="cp${id}" type="${t}" value="${esc(value)}" ${attrs}></label>`
  const C=k=>$('cp'+k)
  let stats,plan,root,busy=false,seq=0,page=0,focus='',prior=null
  const rules='Mỗi video dùng một lần. Một mã hàng tối đa một lần mỗi ngày trên cùng kênh. Có thể dịch giờ trong 59 phút để tránh trùng, không chuyển sang ngày khác.'
  const styles=document.createElement('style')
  styles.textContent=`
  #cpRoot .cmd9{flex:1;min-width:180px;border-radius:8px;border:1px solid #c9d6df;padding:10px 12px;font:15px "Segoe UI",sans-serif;color:#143755}
  #cpRoot .channels9{display:grid;grid-template-columns:repeat(auto-fit,minmax(196px,1fr));gap:7px}
  #cpRoot .channels9 label,#cpRoot .arm9 label{display:flex;align-items:center;gap:9px;padding:9px 11px;background:#f5f8fa;color:#22405c;font-size:13px;border:1px solid #e1e7ec;border-radius:9px;cursor:pointer}
  #cpRoot .channels9 label:has(input:checked){background:#ecf7f2;border-color:#88bfb3}
  #cpRoot input[type=checkbox]{width:16px;min-width:16px;height:16px;padding:0;margin:0;accent-color:#056554}
  #cpRoot .arm9{display:grid;gap:8px;padding:16px}
  #cpRoot .actions9{min-width:95px}
  #cpRoot .metrics9{grid-template-columns:repeat(auto-fit,minmax(135px,1fr))}
  #cpRoot .summary9{font-size:14px;white-space:pre-wrap;max-width:700px;overflow-wrap:anywhere;line-height:1.5}
  #cpRoot section+section{margin-top:12px}
  #cpRoot .top9{padding:13px 16px;background:#f7fafc;border-bottom:1px solid #e5eaef}
  #cpRoot .wide9{min-width:210px}
  #cpRoot .note9{font-size:13px;background:#fff7e8;color:#79501d;padding:12px 16px;border-radius:10px;margin:12px 0}
  #cpRoot table details{padding:5px 0;border:0}
  #cpRoot .busy9{opacity:.65;pointer-events:none}
  #cpRoot #cpHistory{max-width:100%;flex:1;min-width:155px;border:1px solid #cbdae4;background:white;border-radius:9px;padding:8px}
  `
  document.head.appendChild(styles)
  function notice(text,bad=false){
    if(!root?.isConnected||!C('Msg'))return
    C('Msg').className='msg9'+(bad?' err9':'')
    C('Msg').hidden=!text
    C('Msg').textContent=text
  }
  function defaults(n){
    if(n===1)return '08:30'
    if(n===5)return '07:30, 10:00, 12:30, 16:00, 19:00'
    return Array.from({length:Math.min(12,n)},(_,i)=>{let v=450+Math.round(750*i/(n-1));return String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0')}).join(', ')
  }
  const checked=()=>Array.from(root.querySelectorAll('[data-ch]:checked')).map(x=>x.value)
  function config(){
    return {title:C('Title').value.trim(),channels:checked(),count:Number(C('Count').value),start:C('Start').value,per:Number(C('Per').value),days:Number(C('Days').value),times:C('Times').value.split(/[,\s;]+/).filter(Boolean),q:C('Q').value.trim(),rate:Number(C('Rate').value),fee:Number(C('Fee').value)}
  }
  function target(){
    const p=config()
    C('Goal').textContent=fmt(p.count*p.per*p.days)+' bài yêu cầu · '+p.channels.length+' kênh được chọn'
  }
  async function open(){
    const token=++seq
    $('top').innerHTML=`<div><h1>Chiến dịch Affiliate</h1>${hint('Lập phương án, duyệt video và theo dõi hoa hồng theo bài.')}</div><div class="bar"><button onclick="go(8)">Tìm sản phẩm</button><button onclick="go(14)">Lịch đăng</button></div>`
    $('root').innerHTML='<div id="cpRoot" class="shop9"><div id="cpMsg" role="status" class="msg9">Đang đọc kho và lịch…</div><div id="cpBody"></div></div>'
    root=C('Root')
    try{
      const s=await call('index')
      if(!root?.isConnected||token!==seq)return
      stats=s;busy=false;notice('')
      const sku=self.product
      self.product=''
      const record=sku?'':focus||stats.history[0]?.id
      if(record){
        const p=await call('read',{id:record})
        if(!root.isConnected||token!==seq)return
        plan=p;focus=p.id;prior=p.config
      }else{plan=null;focus='';prior=null}
      render(sku)
    }catch(e){if(token===seq)notice(e.message,true)}
  }
  function render(sku=''){
    const s=stats,c=prior||{title:sku?'Sản phẩm '+sku:'Thử nghiệm đầu tiên',channels:s.channels.filter(x=>sku?x.id==='SP':x.net==='FB'&&x.free).map(x=>x.id),start:s.tomorrow,per:1,days:1,times:['08:30'],q:sku,rate:0,fee:0}
    const a=s.api,network=x=>x==null?'Lỗi cấu hình':x?'Đã cấu hình '+x+' tài khoản':'Chưa cấu hình'
    C('Body').innerHTML=`<section>
      <div class="tray9"><strong>Phương án đã lưu</strong><select aria-label="Phương án đã lưu" id="cpHistory"><option value="">Chiến dịch mới</option>${s.history.map(h=>`<option value="${esc(h.id)}" ${h.id===focus?'selected':''}>${esc(h.title)} · ${h.stamp.replace('T',' ')} · ${h.phase==='saved'?'Đã lập phiếu':'Xem trước'}</option>`).join('')}</select>${btn('fresh','+ Tạo mới')+btn('reload','Cập nhật')}</div>
      <div class="filters9">
        <div class="line9"><input class="cmd9" id="cpText" maxlength="500" aria-label="Lệnh chiến dịch" placeholder="Ví dụ · 6 Page, mỗi ngày 2 bài trong 7 ngày">${btn('parse','Điền từ lệnh')}</div>
        <div class="labels9">${field('Title','Tên chiến dịch',c.title,'text','maxlength="90" class="wide9"')+field('Start','Ngày bắt đầu',c.start,'date')+field('Count','Số kênh mục tiêu',c.count||c.channels.length,'number','min="1" max="500"')+field('Per','Bài / kênh / ngày',c.per,'number','min="1" max="12"')+field('Days','Số ngày',c.days,'number','min="1" max="90"')}</div>
        <div class="labels9">${field('Times','Giờ Việt Nam',c.times.join(', '),'text','class="wide9"')+field('Q','Mã, tên hoặc chủ đề',c.q)+field('Rate','Hoa hồng từ (%)',c.rate,'number','min="0" max="100" step="any"')+field('Fee','Từ bao nhiêu ₫ / món',c.fee,'number','min="0"')}</div>
        <div class="line9"><strong>Kênh có trong kho</strong>${btn('fb','Facebook có ID')+btn('sp','Shopee Video')}<span class="sub9">Chỉ tính video qua kiểm tra sơ bộ và chưa có phiếu.</span></div>
        <div class="channels9">${s.channels.map(x=>`<label><input type="checkbox" data-ch value="${esc(x.id)}" ${c.channels.includes(x.id)?'checked':''}><span><b>${esc(x.name)}</b><span class="sub9">${x.id} · ${x.free} video · ${x.skus} mã ${x.net?'':'· thủ công'}</span></span></label>`).join('')}</div>
        <div class="sub9">${rules} Lọc hoa hồng sẽ loại món chưa rõ mức. Lệnh chỉ điền số kênh, số bài, số ngày.</div>
      </div>
      <div class="tray9"><strong id="cpGoal"></strong>${btn('plan','Lập phương án','run9')}</div>
      <details><summary>Kết nối và điều kiện chạy · ${s.source} video trong kho</summary>
      <p>${s.stops?'Có lệnh dừng sản xuất.':s.muse.recent?'Muse đang điều phối · '+s.muse.active+' đang xử lý · '+s.muse.queue+' đang chờ':'Chưa xác nhận điều phối Muse gần đây'}</p>
      <p>Shopee · ${network(a.shopee)} &nbsp; TikTok Shop · ${network(a.tiktok)}. Có thể nhập CSV ở Sổ hoa hồng.</p>
      <div class="line9">${btn('portal','Kiểm tra Cổng Trình Duyệt AI')+btn('FB','Kiểm tra Facebook')+btn('TT','Kiểm tra TikTok 4')+btn('shop','Sổ hoa hồng')}</div>
      <p class="sub9">Hai nút kiểm tra tài khoản dùng đúng hồ sơ GPM đã giao. Không tải video lên khi kiểm tra. TikTok cần đối chiếu mã giỏ riêng tại Lịch đăng. Shopee Video chuyển cho người đăng trên ứng dụng.</p></details>
      </section><div id="cpPlan"></div>`
    C('History').onchange=e=>{focus=e.target.value;if(!focus){prior=null;plan=null;page=0;render()}else open()}
    C('Per').onchange=()=>{if(Number(C('Per').value)>0)C('Times').value=defaults(Number(C('Per').value))}
    C('Body').oninput=e=>{
      if(e.target.hasAttribute('data-ch'))C('Count').value=checked().length
      target()
      if(plan&&e.target.closest('.filters9')&&e.target!==C('Text'))C('Plan').innerHTML='<p class="note9">Thiết lập đã thay đổi. Lập phương án để xem lại số bài.</p>'
    }
    root.onclick=e=>{const el=e.target.closest('button[data-action]');if(el&&!el.disabled)act(el.dataset.action)}
    target();draw()
  }
  function draw(){
    if(!plan){C('Plan').innerHTML='';return}
    const p=plan,preview=p.phase==='preview',a=p.rows,t=p.earnings?.totals||{}
    const targets=a.filter(x=>x.state==='approved'&&stats.channels.some(y=>y.id===x.c&&y.net==='FB')&&x.slot.slice(0,10)===p.now?.slice(0,10)&&x.slot>p.now&&(!x.dispatch||['held','cancelled'].includes(x.dispatch.status)))
    const armed=a.filter(x=>x.dispatch?.status==='armed')
    const paid=a.filter(x=>x.state==='released').length
    const missing=p.missing
    page=Math.min(Math.max(page,0),Math.max(0,Math.ceil(a.length/12)-1))
    const first=page*12
    C('Plan').innerHTML=`
      <div class="metrics9">
      ${item('Mục tiêu',fmt(p.target),'Bài trong '+p.config.days+' ngày')+item(preview?'Có thể xếp':'Đã lập phiếu',fmt(a.filter(x=>x.state!=='removed').length),'Không lặp tệp video')+item('Thiếu lúc lập',fmt(missing),p.absent+' kênh chưa được chọn')+item('Đã ghi URL',paid,armed.length+' bài đang hẹn')}
      </div>
      ${missing?`<div class="note9">Còn thiếu ${fmt(missing)} bài. ${p.absent?'Thiếu '+p.absent+' kênh so với mục tiêu. ':''}Kiểm tra số mã khác nhau mỗi ngày, video và giờ trống. ${esc(Object.entries(p.reasons).map(([k,v])=>k+' '+v).join(' · '))}</div>`:''}
      <section><div class="tray9"><b>${esc(p.config.title)} · ${preview?'Xem trước':'Đã lưu vào bàn duyệt'}</b>
      <div class="line9">${preview&&a.length?btn('save','Tạo '+a.length+' phiếu nháp','run9'):''}${a.length?btn('csv','Xuất lịch'):''}</div></div>
      <div class="top9"><span class="sub9">Số bài xếp được / mục tiêu trên từng kênh</span>${p.counts.map(x=>`<span class="tag9">${x.channel} · ${x.made}/${x.goal}</span>`).join(' ')}
      <p class="sub9">${preview?'Phương án chưa giữ chỗ và chưa đăng. Lưu nháp sẽ kiểm tra lại tệp, đường dẫn và lịch.':'Mở từng video, so hình, tiếng và nội dung rồi duyệt trước khi bật lịch. Số tiền chỉ lấy từ giao dịch khớp bài đã có URL.'}</p></div>
      ${!preview?`<div class="tray9">${item('Chờ xác nhận',money(t.pending),'')+item('Sàn đã chốt',money(t.confirmed),'')+item('Đã nhận',money(t.paid),'')}<span>${p.earnings.lines} dòng khớp · ${p.earnings.unknown} thiếu số tiền</span>${btn('shop','Đối soát')}</div>`:''}
      ${!preview&&targets.length?`<div class="arm9"><strong>Facebook · ${targets.length} bài đã duyệt còn trong ngày</strong>
      <label><input type="checkbox" id="cpStock">Đã so đúng Page, mẫu, tồn, thẻ sản phẩm và liên kết nhận tiền từng bài</label>
      <label><input type="checkbox" id="cpSchedule">Đã kiểm tra lịch nền tảng và đồng ý đăng công khai, bình luận theo lịch</label>
      ${btn('arm','Bật lịch hôm nay cho '+targets.length+' bài Facebook','run9')}</div>`:''}
      ${armed.length?`<div class="tray9">${btn('cancel','Bỏ '+armed.length+' lịch Facebook chưa chạy')}</div>`:''}
      <div class="tray9"><span>${a.length?first+1:0}–${Math.min(first+12,a.length)} / ${a.length} bài</span><div class="line9">${page?btn('prev','‹ Trước'):''}${a.length>first+12?btn('next','Sau ›'):''}</div></div>
      <div class="table9"><table><thead><tr><th>Giờ đăng</th><th>Page / kênh</th><th>Video và nội dung</th><th>Hoa hồng</th><th>Trạng thái</th><th>Thao tác</th></tr></thead><tbody>
      ${a.slice(first,first+12).map((x,j)=>`<tr>
      <td><b>${x.slot.slice(11)}</b><span class="sub9">${x.slot.slice(0,10).split('-').reverse().join('/')}</span></td>
      <td>${esc(stats.channels.find(y=>y.id===x.c)?.name||x.c)}<span class="sub9">${x.c}</span></td>
      <td class="name9"><b>${esc(x.name)}</b><span class="sub9">${esc(x.id)}</span>
      <details><summary>Lời đăng, hashtag và link</summary><div class="summary9">${esc([x.caption,x.tags,x.comment.replace('[LINK]',x.links[1]||''),x.links[0]?'Thẻ · '+x.links[0]:'Sản phẩm · '+x.url,'Mã · '+x.sub.join(' / '),x.post||''].filter(Boolean).join('\n\n'))}</div></details></td>
      <td>${x.lines?x.lines+' dòng':money(x.fee)}<span class="sub9">${x.lines?Object.entries(x.amounts||{}).map(([k,v])=>({pending:'Chờ',confirmed:'Chốt',paid:'Nhận'})[k]+' '+money(v)).join(' · ')||'Không có tiền ghi nhận':x.fee!=null?'Dự kiến / món':'Chưa rõ mức'}</span></td>
      <td>${esc(stateNames[x.dispatch?.status||x.state]||x.state)}<span class="sub9">${esc(x.dispatch?.note||'')}</span></td><td><div class="actions9">${btn('video:'+String(first+j),preview?'Xem kho':'Mở phiếu')}</div></td></tr>`).join('')}
      </tbody></table></div>${a.length?'':'<div class="nothing9">Chưa có video đủ điều kiện. Kiểm tra kênh và điều kiện lọc.</div>'}</section>`
    plan.targets=targets;plan.armed=armed
  }
  function exportPlan(){
    const lines=[['Thời gian VN','Kênh','Video','Mã hàng','Sản phẩm','Nội dung','Hashtag','Bình luận','Link thẻ','Sub-ID','URL đã ghi','Trạng thái']]
    for(const x of plan.rows){
      lines.push([x.slot,x.c,x.id,x.sku,x.name,x.caption,x.tags,x.comment.replace('[LINK]',x.links[1]||''),x.links[0]||x.url,x.sub.join(' / '),x.post||'',stateNames[x.dispatch?.status||x.state]])
    }
    const cell=x=>'"'+(/^\s*[+=@-]/.test(String(x))?"'":'')+String(x).replaceAll('"','""')+'"'
    const data=lines.map(r=>r.map(cell).join(',')).join('\r\n')
    const a=document.createElement('a')
    a.href=URL.createObjectURL(new Blob(['\ufeff'+data],{type:'text/csv;charset=utf-8'}))
    a.download='MinMin-'+plan.id.slice(0,10)+'.csv'
    a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4000)
  }
  async function act(job){
    if(busy)return
    const [k,num]=job.split(':'),id=seq
    if(k==='fresh'){plan=null;prior=null;focus='';page=0;render();notice('');return}
    if(k==='reload'){await open();return}
    if(k==='video'){
      const row=plan.rows[+num]
      Object.assign(R7,{scope:'all',mode:'all',term:row.id,offset:0,activated:true})
      go(13);return
    }
    if(k==='shop'){go(10);return}
    if(k==='csv'){exportPlan();return}
    if(k==='next'||k==='prev'){page+=k==='next'?1:-1;draw();return}
    if(k==='fb'||k==='sp'){
      for(const el of root.querySelectorAll('[data-ch]'))el.checked=k==='sp'?el.value==='SP':stats.channels.some(x=>x.id===el.value&&x.net==='FB')
      C('Count').value=checked().length;target();C('Plan').innerHTML='';return
    }
    busy=true
    C('Body').inert=true
    C('Body').classList.add('busy9')
    notice('Đang kiểm tra…')
    const valid=()=>id===seq&&root.isConnected
    try{
      if(k==='parse'){
        const v=await call('parse',{text:C('Text').value})
        if(!valid())return
        C('Days').value=v.days;C('Count').value=v.count||checked().length;C('Per').value=v.per
        C('Times').value=defaults(v.per);target();C('Plan').innerHTML=''
        notice('Đã điền thông số. Kiểm tra kênh và ngày trước khi lập phương án.');return
      }
      if(k==='portal'||k==='FB'||k==='TT'){
        const r=k==='portal'?await call('portal'):await live8('probe',{net:k})
        if(valid())notice(r.note);return
      }
      if(k==='plan'){
        notice('Đang chọn video, so tệp trùng và lịch từng kênh…')
        const r=await call('plan',{config:config()})
        if(!valid())return
        page=0;plan=r;prior=r.config;focus=r.id
        if(!stats.history.some(x=>x.id===focus))stats.history.unshift({id:focus,phase:r.phase,title:r.config.title,stamp:r.stamp})
        render();notice('Xếp được '+r.rows.length+' / '+r.target+' bài. Xem chi tiết bên dưới.')
        C('Plan').scrollIntoView({block:'start'});return
      }
      if(k==='save'){
        const result=await call('save',{id:plan.id})
        if(!valid())return
        await open()
        notice(result.already?'Các phiếu đã được tạo trước đó.':'Đã tạo '+result.saved+' phiếu nháp. Chưa bật đăng.')
        return
      }
      if(k==='arm'||k==='cancel'){
        const arm=k==='arm',items=(arm?plan.targets:plan.armed).map(({id,rev})=>({id,rev}))
        if(arm&&(!C('Stock').checked||!C('Schedule').checked))throw Error('Cần xác nhận cả hai mục trước khi bật lịch.')
        if(!confirm(arm?'Cho phép tự đăng công khai, gắn thẻ và bình luận cho '+items.length+' bài Facebook đã duyệt hôm nay?':'Bỏ '+items.length+' lịch Facebook đang chờ tại máy?')){
          notice('Đã giữ nguyên lịch.');return
        }
        await call(k,{id:plan.id,items,stockOk:arm,scheduleOk:arm,confirm:true})
        if(!valid())return
        await open();notice(arm?'Đã hẹn tại máy. Giữ MinMin mở và theo dõi Nhật ký đăng.':'Đã bỏ lịch chờ, vẫn giữ phiếu.');return
      }
    }catch(e){if(valid()){notice(e.message,true);C('Msg').scrollIntoView({block:'nearest'})}}
    finally{if(id===seq){busy=false;if(root?.isConnected){C('Body').inert=false;C('Body').classList.remove('busy9')}}}
  }
  const self={open,product:'',seed:null}
  return self
})()
