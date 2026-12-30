"""Install the local campaign tab on Windows 0.8.1 with checked, idempotent edits."""
from pathlib import Path
from tempfile import NamedTemporaryFile
import os

BASE=Path(__file__).resolve().parent
PATCHES={
    'commerce.py':[
        ("    return before.replace('class=\"kbd\">0.8</span>', 'class=\"kbd\">0.8.1</span>') + '\\n' + src + '\\n' + sep + after",
         "    from campaign9 import inject as campaign_view\n    return campaign_view(before.replace('class=\"kbd\">0.8</span>', 'class=\"kbd\">0.8.1</span>') + '\\n' + src + '\\n' + sep + after)")],
    'ops6.py':[
        (" op=o.get('action')\n if isinstance(op,str) and op.startswith('shop.'):",
         " op=o.get('action')\n if isinstance(op,str) and op.startswith('campaign.'):\n  import campaign9\n  return campaign9.handle(o)\n if isinstance(op,str) and op.startswith('shop.'):")],
    'live8.py':[
        ('def current(c,j):','def current(c,j,refresh_source=True):'),
        (" b.refresh(True);x=b.check(j['id'],d['sig']);path=b.moviefile(x,d)",
         " if refresh_source:b.refresh(True)\n x=b.check(j['id'],d['sig']);path=b.moviefile(x,d)"),
        ('def arm(o):','def arm(o,connection=None):\n from contextlib import nullcontext'),
        (" with b.lock,b.db() as c:\n  init(c);d=b.records(c).get(o.get('id'))",
         " with b.lock,(b.db() if connection is None else nullcontext(connection)) as c:\n  init(c);d=b.records(c).get(o.get('id'))"),
        ("  current(c,j);mark(c,j,'armed',","  current(c,j,refresh_source=connection is None);mark(c,j,'armed',")],
}


def install():
    for filename in ('campaign9.py','campaign9.js','plan9.py','index.html','board7.py','browser8.py'):
        if not (BASE/filename).is_file():
            raise SystemExit('Thiếu '+filename)
    import install_commerce
    install_commerce.install()
    pending=[]
    for filename,changes in PATCHES.items():
        path=BASE/filename
        raw=path.read_bytes()
        text=raw.decode('utf-8').replace('\r\n','\n')
        for old,new in changes:
            if new in text:
                continue
            if text.count(old)!=1:
                raise SystemExit('Cần kiểm tra phiên bản '+filename)
            text=text.replace(old,new,1)
        out=(text.replace('\n','\r\n') if b'\r\n' in raw else text).encode()
        compile(out,str(path),'exec')
        if raw!=out:
            pending.append((path,raw,out))
    test=BASE/'check_publish8.py'
    if test.is_file():
        raw=test.read_bytes()
        src=raw.decode('utf-8').replace('\r\n','\n')
        anchor=' # State transitions on a copy only. Never invoke the network runner here.'
        clock='\n moment=b.now()\n b.now=lambda:moment\n l.elapsed=lambda slot:(dt.datetime.fromisoformat(moment)-dt.datetime.fromisoformat(slot)).total_seconds()'
        if src.count(anchor)==1 and clock not in src:
            adjusted=src.replace(anchor,anchor+clock)
            data=(adjusted.replace('\n','\r\n') if b'\r\n' in raw else adjusted).encode()
            compile(data,str(test),'exec')
            pending.append((test,raw,data))
    for path,raw,out in pending:
        if path.read_bytes()!=raw:
            raise SystemExit('Tệp vừa thay đổi. Dừng cài.')
        with NamedTemporaryFile(dir=BASE,delete=False) as temp:
            temp.write(out)
        os.replace(temp.name,path)
        print('Updated',path.name)
    print('MinMin Affiliate 0.9 OK')


if __name__=='__main__':
    install()
