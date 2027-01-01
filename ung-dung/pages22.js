const pages22=(()=>{
  const api=(name,o={})=>ops6('pages.'+name,o)
  const safe=s=>String(s??'').replace(/[&<>"']/g,t=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[t])
  const key=x=>x.uid+'/'+x.page
  let data,root,run=false,serial=0,timer,filter='',view='all',scope='',busy=false
  let chosen=new Map(),source=new Map(),found=[]
  const by=id=>root.querySelector('#p22'+id)
  const style=document.createElement('style')
  style.textContent=`
  #p22{font-size:14px;color:#17334a;line-height:1.45;min-width:0}
  #p22 .box22{border:1px solid #dce3e8;border-radius:13px;background:white;margin-bottom:16px;overflow:hidden}
  #p22 .row22,#p22 .right22{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
  #p22 .right22{margin-left:auto}
  #p22 .pad22{padding:16px 20px}
  #p22 .border22{border-top:1px solid #e6eaef}
  #p22 strong{font-weight:650;font-size:15px}
  #p22 .muted22,#p22 small{display:block;color:#576c80;font-size:12.5px;margin-top:3px;overflow-wrap:anywhere}
  #p22 .msg22{padding:12px 16px;border-radius:9px;background:#e1f4ef;color:#075d4e;margin-bottom:12px}
  #p22 .msg22.err22{background:#fff0e5;color:#923f16}
  #p22 .fb22{font-size:22px;line-height:34px;font-weight:700;background:#2366db;color:white;text-align:center;width:34px;height:34px;border-radius:50%;flex:none}
  #p22 button,#p22 input,#p22 select{font:inherit;min-width:0}
  #p22 input:not([type=checkbox]),#p22 select{border:1px solid #cdd8e0;border-radius:8px;background:white;padding:9px;color:inherit;max-width:100%}
  #p22 input[type=checkbox]{width:16px;height:16px;margin:0;accent-color:#066556;flex:none;cursor:pointer}
  #p22 input[type=search]{flex:1;min-width:min(195px,100%)}
  #p22 button{padding:9px 13px;font-weight:550;cursor:pointer;border-radius:8px;border:1px solid #ccd9de;background:#fff;color:#065b51}
  #p22 button:hover{background:#f1f7f5}
  #p22 button.main22{background:#046757;color:white;border-color:#046757}
  #p22 button.main22:hover{background:#064b43}
  #p22 button:disabled,#p22 input:disabled{opacity:.5;cursor:default}
  #p22 .tag22{display:inline-block;padding:4px 9px;font-size:12px;border-radius:6px;background:#edf2f7;color:#445971;line-height:1.4}
  #p22 .yes22{background:#dff5ea;color:#066145}
  #p22 .hint22{background:#e7efff;color:#2856a2}
  #p22 .no22{background:#fff0e1;color:#994616}
  #p22 .tray22{max-height:52vh;overflow:auto}
  #p22 table{border-collapse:separate;border-spacing:0;width:100%;min-width:850px;font-size:13px}
  #p22 th,#p22 td{text-align:left;padding:13px 12px;border-bottom:1px solid #e3e9ee;color:inherit;vertical-align:middle;white-space:normal}
  #p22 th{position:sticky;top:0;z-index:1;background:#f4f7fa;font-weight:600}
  #p22 .label22{min-width:140px;max-width:255px;overflow-wrap:anywhere}
  #p22 tr.pick22 td{background:#ebf8f4}
  #p22 .avatar22{flex:none;width:34px;height:34px;object-fit:cover;border-radius:50%;display:grid;place-items:center;color:#375784;background:#e2ecfb;font-size:15px;font-weight:600}
  #p22 .blank22{text-align:center;padding:34px 16px;background:#f9fbfc;border-top:1px solid #e3e9ee}
  #p22 .small22{font-size:12.5px}
  #p22 td select{max-width:170px}
  #p22 .act22{flex:1;min-width:140px;overflow-wrap:anywhere}
  #p22 .act22 p{margin:3px 0 0}
  #p22 .pale22{background:#f5f8fa}
  #p22 .error22{color:#9b3e10}
  @media(max-width:630px){#p22 .pad22{padding:12px} #p22 .right22{margin-left:0} #p22 .row22{gap:8px}}
  `
  document.head.appendChild(style)
  const stateLabel={new:'Chưa quét',ok:'Đã quét',partial:'Quét một phần',error:'Cần kiểm tra'}
  function say22(s,bad=false){
    const m=by('Message'); if(!m)return
    m.className='msg22'+(bad?' err22':'');m.hidden=!s;m.textContent=s
  }
  const acc=x=>data.accounts.find(a=>a.uid===x.uid)||{}
  const allowed=x=>x.present&&['ok','partial'].includes(acc(x).state)&&x.post!=='no'&&x.shopee!=='no'
  const isChosen=x=>chosen.get(x.page)===x.uid
  const shown=()=>data.pages.filter(x=>(!scope||scope===x.uid)&&
     (view==='all'||view==='chosen'&&isChosen(x)||view==='unknown'&&(!allowed(x)||x.post!=='yes'||x.shopee!=='yes'))&&
     (x.label+' '+x.page+' '+acc(x).name).toLowerCase().includes(filter.toLowerCase().trim()))
  function tag(t,k=''){return `<span class="tag22 ${k}22">${safe(t)}</span>`}
  function signal(v,isShop){
    return tag(({yes:isShop?'Có mục Shopee':'Có quyền tạo nội dung',hint:isShop?'Có nút gắn SP':'Có nút tạo bài',no:'Báo thiếu quyền',unknown:'Chưa xác minh'})[v],v)
  }
  function table(){
    const list=shown()
    by('Count').textContent=chosen.size+' Page đã chọn'
    by('Total').textContent='Danh sách Page · '+list.length
    by('Use').disabled=busy||!!data.active||!chosen.size
    by('Save').disabled=busy||!!data.active
    if(!list.length){
      by('Table').innerHTML=`<div class="blank22"><strong>${data.pages.length?'Không có Page khớp bộ lọc':'Chưa có Page nào được quét'}</strong><small>${data.pages.length?'Thử đổi hồ sơ hoặc từ khóa.':'Bấm Quét Page ở hồ sơ Facebook phía trên. Các kênh khai báo sẵn vẫn ở mục Chiến dịch.'}</small></div>`
      return
    }
    by('Table').innerHTML=`<div class="tray22"><table><thead><tr><th>Chọn</th><th>Page và ID</th><th>Hồ sơ GPM</th><th>Quyền đăng</th><th>Gắn Shopee</th><th>Kho video</th></tr></thead>
      <tbody>${list.map(x=>{
        const sel=isChosen(x),ok=allowed(x),src=source.get(key(x))||'',fixed=data.known[x.channel]
        const pic=/^data:image\/jpeg;base64,[a-zA-Z0-9+/=]+$/.test(x.avatar)?`<img class="avatar22" src="${x.avatar}" alt="">`:`<span class="avatar22">${safe(x.label[0])}</span>`
        return `<tr class="${sel?'pick22':''}"><td><input type="checkbox" data-pick="${key(x)}" aria-label="Chọn ${safe(x.label)}" ${sel?'checked':''} ${(!ok&&!sel)||data.active?'disabled':''}></td>
          <td><div class="row22">${pic}<div class="label22"><b>${safe(x.label)}</b><small>${safe(x.page)}</small>${!x.present||acc(x).state==='error'?tag('Kết quả cũ','no'):sel&&x.valid===false?tag('Cần lưu lại','no'):''}</div></div></td>
          <td>${safe(acc(x).name)}<small>${safe(x.stamp.replace('T',' '))}</small></td>
          <td>${signal(x.post,false)}</td><td>${signal(x.shopee,true)}<div><button class="small22" style="margin-top:6px;padding:4px 8px" data-detail="${key(x)}" ${!x.present||data.active||acc(x).state==='error'?'disabled':''}>Kiểm tra quyền</button></div></td>
          <td>${fixed?`<b>${safe(src)}</b><small>${safe(data.local[src])}</small>`:`<select data-src="${key(x)}" aria-label="Kho cho ${safe(x.label)}" ${!ok?'disabled':''}><option value="">Chọn kho…</option>${Object.entries(data.local).map(([id,n])=>`<option value="${id}" ${id===src?'selected':''}>${id} · ${safe(n)}</option>`).join('')}</select>`}</td></tr>`
      }).join('')}</tbody></table></div>`
  }
  function draw(){
    const a=data.accounts
    by('Accounts').innerHTML=a.map(x=>{
      const live=x.uid===data.active, n=data.pages.filter(y=>y.uid===x.uid&&y.present).length
      const note=live?'Đang đọc dữ liệu Facebook…':x.note||'Quét để lấy Page từ Facebook.'
      return `<div class="row22 pad22 border22">
        <div class="fb22">f</div><div class="act22"><div class="row22"><strong>${safe(x.name)}</strong>${tag(live?'Đang quét':stateLabel[x.state],live?'hint':x.state==='ok'?'yes':x.state==='new'?'':'no')}</div>
        <small>${x.actor?'Đang dùng · '+safe(x.actor)+' &nbsp; · &nbsp; ':''}${x.stamp?'Lần đọc '+safe(x.stamp.replace('T',' '))+' · '+n+' Page':'Chưa có dữ liệu Facebook'}</small>
        <p class="small22 ${x.state==='error'?'error22':''}">${safe(note)}</p></div>
        <label class="row22 small22"><input type="checkbox" data-daily="${x.uid}" ${x.daily?'checked':''} ${data.active||x.state!=='ok'&&!x.daily?'disabled':''}> Tự quét mỗi ngày</label>
        <button class="main22" data-scan="${x.uid}" ${data.active?'disabled':''}>Quét Page</button></div>`
    }).join('')
    by('All').hidden=a.length<2||!!data.active
    by('Stop').hidden=!data.active
    by('Scope').innerHTML='<option value="">Tất cả hồ sơ</option>'+a.map(x=>`<option value="${x.uid}">${safe(x.name)}</option>`).join('')
    by('Scope').value=scope
    table()
  }
  function refresh(v){
    data=v
    draw()
    clearTimeout(timer)
    const id=serial
    if(data.active)timer=setTimeout(async()=>{
      if(!root.isConnected||id!==serial)return
      try{
        const result=await api('state')
        if(!root.isConnected||id!==serial)return
        refresh(result)
        if(!data.active)say22('')
      }catch(e){say22(e.message,true)}
    },1500)
  }
  async function act(job){
    if(busy)return
    const id=serial
    busy=true
    say22('Đang kiểm tra…')
    try{
      const result=await job()
      if(id!==serial||!root.isConnected)return
      busy=false
      if(result)refresh(result)
      say22('')
    }catch(e){if(id===serial&&root.isConnected){say22(e.message,true);by('Message').scrollIntoView({block:'nearest'})}}
    finally{if(id===serial)busy=false}
  }
  function scan(ids){return act(()=>api('scan',{ids}))}
  function pick(x,on){
    if(on&&allowed(x))chosen.set(x.page,x.uid)
    else if(!on&&isChosen(x))chosen.delete(x.page)
  }
  async function save(use){
    const items=data.pages.filter(isChosen).map(x=>({uid:x.uid,page:x.page,label:x.label,source:source.get(key(x))}))
    if(items.some(x=>!x.source))throw Error('Chọn kho video cho từng Page đã đánh dấu.')
    if(use&&!items.length)throw Error('Chọn ít nhất một Page.')
    const r=await api('choose',{items})
    if(use&&root.isConnected)campaign9.fromPages()
    else say('Đã lưu '+items.length+' Page trên máy.')
    return r
  }
  async function open(){
    const id=++serial,quick=run
    clearTimeout(timer);run=false;busy=false;scope='';view='all';filter='';found=[]
    $('top').innerHTML=`<div><h1>Tài khoản &amp; Page</h1>${hint('Facebook · Đối chiếu Page quản lý và chọn kho video cho chiến dịch.')}</div><div class="bar"><button onclick="go(15)">Chiến dịch</button></div>`
    $('root').innerHTML=`<div id="p22">
      <div id="p22Message" role="status" class="msg22">Đang đọc hồ sơ đã lưu…</div>
      <section class="box22">
        <div class="row22 pad22"><strong>Hồ sơ GPM Login</strong><div class="right22">
          <button id="p22Add">+ Thêm hồ sơ</button><button id="p22All" hidden>Quét tất cả hồ sơ đã thêm</button><button id="p22Stop" hidden>Dừng sau hồ sơ này</button>
        </div></div>
        <div class="pale22 pad22" id="p22Picker" hidden><div class="row22">
          <input type="search" id="p22Term" aria-label="Tên hồ sơ GPM" placeholder="Tìm hồ sơ theo tên, để trống để dò Facebook và FB">
          <button id="p22Find">Dò GPM</button></div><div id="p22Results"></div></div>
        <div id="p22Accounts"></div>
        <div class="border22 pad22 muted22">Quét mở một tab để đọc Page bạn quản lý. Không chuyển vai trò, tải video lên hay gửi bài. Tự quét chỉ chạy khi MinMin đang mở, mỗi 24 giờ cho hồ sơ đã bật.</div>
      </section>
      <section class="box22">
        <div class="row22 pad22"><strong id="p22Total">Danh sách Page</strong><div class="right22">
          <button id="p22Select">Chọn đang hiện</button><button id="p22None">Bỏ chọn đang hiện</button></div></div>
        <div class="row22 pad22" style="padding-top:0">
          <input id="p22Filter" type="search" placeholder="Tìm Page, ID hoặc hồ sơ" aria-label="Tìm Page">
          <select id="p22Scope" aria-label="Lọc hồ sơ"></select>
          <select id="p22View" aria-label="Trạng thái Page"><option value="all">Tất cả Page</option><option value="chosen">Đã chọn</option><option value="unknown">Cần kiểm tra</option></select>
        </div>
        <div id="p22Table"></div>
        <div class="pad22 muted22">Kiểm tra quyền mở đúng Page ở chế độ chỉ đọc. Nút tạo bài hoặc gắn sản phẩm chỉ là dấu hiệu trên giao diện. Chỉ khi có thông báo rõ của Facebook mới ghi nhận quyền hoặc mục Shopee. Cần kiểm tra giỏ thật trước khi đăng.</div>
        <div class="row22 pad22 border22"><strong id="p22Count"></strong><div class="right22"><button id="p22Save">Lưu lựa chọn</button><button class="main22" id="p22Use">Dùng cho chiến dịch →</button></div></div>
      </section></div>`
    root=$('p22')
    try{
      const first=await api('state')
      if(id!==serial||!root.isConnected)return
      chosen=new Map(first.pages.filter(x=>x.selected).map(x=>[x.page,x.uid]))
      source=new Map(first.pages.map(x=>[key(x),x.source]))
      refresh(first);say22('')
      by('Filter').oninput=e=>{filter=e.target.value;table()}
      by('Scope').onchange=e=>{scope=e.target.value;table()}
      by('View').onchange=e=>{view=e.target.value;table()}
      by('Select').onclick=()=>{for(const x of shown())if(!chosen.has(x.page))pick(x,true);table()}
      by('None').onclick=()=>{for(const x of shown())pick(x,false);table()}
      by('Table').onclick=e=>{
        const x=data.pages.find(v=>key(v)===e.target.dataset.detail)
        if(x)act(()=>api('scan',{ids:[x.uid],page:x.page}))
      }
      by('Table').onchange=e=>{
        const t=e.target
        if(t.dataset.pick){
          const x=data.pages.find(y=>key(y)===t.dataset.pick)
          const box=root.querySelector('.tray22'),pos=box.scrollTop,left=box.scrollLeft
          pick(x,t.checked);table()
          const current=root.querySelector('.tray22')
          if(current){current.scrollTop=pos;current.scrollLeft=left}
        }
        if(t.dataset.src)source.set(t.dataset.src,t.value)
      }
      by('Accounts').onclick=e=>{if(e.target.dataset.scan)scan([e.target.dataset.scan])}
      by('Accounts').onchange=e=>{
        const t=e.target,uid=t.dataset.daily
        if(uid){
          if(t.checked&&!confirm('Cho phép MinMin mở đúng hồ sơ này mỗi 24 giờ để đọc Page? Nếu có lỗi, tự quét sẽ tắt.')){t.checked=false;return}
          const on=t.checked;t.checked=!on;act(()=>api('daily',{uid,on}))
        }
      }
      by('All').onclick=()=>{
        if(confirm('Lần lượt mở '+data.accounts.length+' hồ sơ đã thêm để đọc Page? Sẽ dừng khi gặp lỗi.'))scan(data.accounts.map(x=>x.uid))
      }
      by('Stop').onclick=()=>act(()=>api('stop'))
      by('Add').onclick=()=>{by('Picker').hidden=!by('Picker').hidden;if(!by('Picker').hidden)by('Find').click()}
      by('Find').onclick=()=>act(async()=>{
        const res=await api('discover',{term:by('Term').value})
        if(id!==serial)return
        found=res.items.filter(x=>!data.accounts.some(a=>a.uid===x.uid))
        by('Results').innerHTML=found.map((x,i)=>`<div class="row22" style="margin-top:8px"><b>${safe(x.name)}</b> <small>…${safe(x.uid.slice(-6))}</small><button data-link="${i}">Thêm hồ sơ này</button></div>`).join('')||'<small>Không có hồ sơ mới trùng khớp. Thử gõ tên hồ sơ GPM khác.</small>'
      })
      by('Term').onkeydown=e=>{if(e.key==='Enter')by('Find').click()}
      by('Results').onclick=e=>{
        const item=found[e.target.dataset.link]
        if(item)act(async()=>{const res=await api('link',item);if(id===serial)e.target.parentNode.remove();return res})
      }
      by('Save').onclick=()=>act(()=>save(false))
      by('Use').onclick=()=>act(()=>save(true))
      if(quick&&!data.active&&data.accounts.length===1)scan([data.accounts[0].uid])
      else if(quick&&!data.active)say22('Chọn Quét Page ở đúng hồ sơ Facebook cần xem.')
    }catch(e){if(id===serial)say22(e.message,true)}
  }
  return {open,quick(){run=true;go(18)}}
})()
