"""Install two narrow hooks into an existing Windows 0.8 installation, once."""
from pathlib import Path
import os
from tempfile import NamedTemporaryFile

B=Path(__file__).resolve().parent
ORIGINAL="(B/'index.html').read_text(encoding='utf-8-sig')"
OP=" op=o.get('action')"
PATCHES=[
    ('ops6.py',OP,OP+"\n if isinstance(op,str) and op.startswith('shop.'):\n  import commerce\n  return commerce.handle(o)"),
    ('minmin.py',ORIGINAL+".replace('@@LOCALKEY@@',key)","__import__('commerce').inject("+ORIGINAL+").replace('@@LOCALKEY@@',key)"),
]


def install():
    import commerce
    commerce.inject((B/'index.html').read_text(encoding='utf-8-sig'))
    pending=[]
    for name,old,new in PATCHES:
        path=B/name
        raw=path.read_bytes()
        sep='\r\n' if b'\r\n' in raw else '\n'
        text=raw.decode('utf-8').replace('\r\n','\n')
        if new in text or (name=='ops6.py' and "op.startswith('shop.')" in text and "return commerce.handle(o)" in text):
            continue
        if text.count(old)!=1:
            raise SystemExit('Không nhận diện đúng phiên bản '+name)
        updated=text.replace(old,new).replace('\n',sep).encode()
        compile(updated,str(path),'exec')
        pending.append((path,raw,updated))
    for path,raw,updated in pending:
        if path.read_bytes()!=raw:
            raise SystemExit('Tệp vừa thay đổi, hãy kiểm tra lại.')
        with NamedTemporaryFile(dir=B,delete=False) as tmp:
            tmp.write(updated)
        os.replace(tmp.name,path)
        print('Đã cập nhật',path.name)
    print('MinMin 0.8.1 OK')


if __name__=='__main__':
    install()
