"""Exercise the production state machine on a copy with no desktop or external effects."""
import json, os, shutil, tempfile, datetime as dt
from pathlib import Path
from unittest.mock import patch

BASE=Path(__file__).resolve().parent


def blocked(call):
    try:
        call()
    except ValueError as e:
        print('Blocked',str(e)[:90])
        return
    raise AssertionError('Missing guard')


def test(tmp):
    os.environ['MINMIN_REVIEW_DIR']=str(tmp)
    shutil.copyfile(BASE/'data/board.sqlite',tmp/'board.sqlite')
    import campaign9 as c,board7 as b,live8 as live,commerce
    b.dbroot=tmp
    s=c.index()
    channels=[r['id'] for r in s['channels'] if r['free'] and r['net']=='FB'][:2]
    assert len(channels)==2
    config=dict(title='QA',start=s['tomorrow'],channels=channels,count=2,days=1,per=1,times=['11:00'],q='',rate=0,fee=0)
    p=c.build(config)
    ident=p['id']
    assert len(p['rows'])==2 and p['phase']=='preview'
    assert c.add(ident)['saved']==2
    assert c.add(ident)['already']
    rows=c.details(ident)['rows']
    assert len(rows)==2 and all(not r['dispatch'] for r in rows)
    assert len(set(sub for y in rows for sub in y['sub']))==4
    now=rows[0]['slot'][:10]+'T00:00'
    b.now=lambda:now
    def version():
        return dict(id=ident,confirm=True,stockOk=True,scheduleOk=True,items=[
            {'id':r['id'],'rev':r['rev']} for r in c.details(ident)['rows']])
    blocked(lambda:c.batch(version()))
    with b.db() as db:
        for r in rows:
            d=b.records(db)[r['id']]
            d.update(status='approved',checks=list(range(8)),fingerprint=b.digest(b.check(r['id'])['_file']))
            b.persist(db,d,'Simulated approval in temporary copy only')
    bad=version()
    bad['items'][-1]['rev']+=1
    blocked(lambda:c.batch(bad))
    assert not any(r['dispatch'] for r in c.details(ident)['rows']), 'Partial arm'
    with patch.object(c.muse8,'stop',return_value=['STOP']):
        blocked(lambda:c.batch(version()))
    c.batch(version())
    assert all(r['dispatch']['status']=='armed' for r in c.details(ident)['rows'])
    c.batch(version(),True)
    assert all(r['dispatch']['status']=='cancelled' for r in c.details(ident)['rows'])
    c.batch(version())
    seen=[]
    def fixture(j):
        if j['op']=='publish':
            live.claim(j,'posting')
            seen.append(j['op'])
            return dict(url='https://www.facebook.com/reel/123456789012345/')
        live.claim(j,'commenting')
        seen.append(j['op'])
        return dict(result='commented')
    live.drive=fixture
    now=rows[0]['slot']
    live.elapsed=lambda slot:(dt.datetime.fromisoformat(now)-dt.datetime.fromisoformat(slot)).total_seconds()
    live.tick()
    with b.db() as db:
        db.execute("update dispatch8 set stamp=stamp-125 where state='posted'")
    live.tick()
    live.tick()
    assert seen==['publish','comment'],seen
    details=c.details(ident)
    assert details['rows'][0]['state']=='released' and details['rows'][1]['state']=='approved'
    def record(status,final):
        return f"shopee,test,ORD1,CONV,{now[:10]},11111,{rows[0]['sub'][1]},{status},100000,0,10,,{final}"
    def feed(line):
        commerce.handle(dict(action='shop.import',kind='orders',csv=commerce.ORDER+'\n'+line),tmp,tmp)
        return c.details(ident)['earnings']
    assert feed(record('pending',''))['totals']['pending']==10000
    assert feed(record('confirmed',9000))['totals']['pending'] is None
    feed(record('paid',8500))
    e=feed(record('paid',8500))
    assert e['lines']==1 and e['totals']==dict(pending=None,confirmed=None,paid=8500),e
    wrong=record('paid',8400).replace('ORD1','ORD2').replace(rows[0]['sub'][1],rows[1]['sub'][1])
    assert feed(wrong)['lines']==1
    assert feed(record('refunded',0))['totals']['paid'] is None
    print('PASS · atomicity, guard, cancel, recovery, simulated publication, exact Sub-ID, commission lifecycle')


if __name__=='__main__':
    with tempfile.TemporaryDirectory(prefix='MinMin-sandbox9-') as t:
        test(Path(t))
