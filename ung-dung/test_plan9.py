"""Tests for the standalone campaign planner. No browser, profile or network required."""
import unittest
from datetime import datetime
import plan9


def request(count=2):
    return dict(title='Thử',channels=['F01','F02'],count=count,days=2,per=2,start='2026-12-31',
                times=['08:00','17:00'],q='',fee=0,rate=0)


def clip(channel,index):
    key=f'{channel}-{index}'
    return dict(c=channel,id=key,sku=str(index),name='Áo dài '+str(index),short='Áo dài '+str(index),
                url='https://example.org/item/'+str(index),sig='s',tags='#aodai',body='Hôm nay mặc gì '+key+'?',
                topic='đồ nữ',fee=1000,rate=8)


def run_plan(config,rows,book=None,planned=None):
    return plan9.choose(config,'2026-12-30T20:30',rows,book or {},planned or [],
                        lambda r:r.get('file',r['id']),{ch:'FB' for ch in config['channels']})


class Planner(unittest.TestCase):
    def test_command(self):
        self.assertEqual(plan9.parse('50 tài khoản, mỗi ngày 5 bài trong 10 ngày'),dict(count=50,per=5,days=10))
        self.assertEqual(plan9.parse('50 tài khoản Facebook mỗi ngày 5 post trong vòng 10 ngày, tổng 50 post một tài khoản'),dict(count=50,per=5,days=10))
        with self.assertRaises(ValueError):
            plan9.parse('6 trang, 3 bài mỗi ngày, 2 ngày, tổng 99 bài')
        for invalid in ['Hủy 5 bài, 10 ngày','3 bài 6 bài, 10 ngày','làm 0 bài','20 bài, 2 ngày']:
            with self.assertRaises(ValueError):
                plan9.parse(invalid)

    def test_missing_accounts(self):
        q=dict(request(50),per=5,days=10,times=['07:30','10:00','12:30','16:00','19:00'])
        res=run_plan(q,[clip(ch,n) for ch in q['channels'] for n in range(7)])
        self.assertEqual((res['target'],res['absent'],res['missing']),(2500,48,2486))

    def test_full_capacity_when_supplied(self):
        channels=[f'F{i:02d}' for i in range(1,51)]
        q=dict(request(50),channels=channels,per=5,days=10,times=['07:30','10:00','12:30','16:00','19:00'])
        # Each pair uses a separate profile to model independent authorised accounts.
        res=plan9.choose(q,'2026-12-30T20:30',[clip(ch,i) for ch in channels for i in range(50)],{},[],
                         lambda r:r['id'],{ch:str(j//2) for j,ch in enumerate(channels)})
        self.assertEqual(res['missing'],0)
        self.assertEqual(len({x['digest'] for x in res['rows']}),2500)
        self.assertEqual(len({x['caption'] for x in res['rows']}),2500)
        self.assertTrue(all(x['comment'].count('[LINK]')==1 for x in res['rows']))

    def test_same_sku_and_video(self):
        rows=[clip('F01',1),dict(clip('F01',2),sku='1'),dict(clip('F02',3),file='F01-1')]
        result=run_plan(request(),rows)
        self.assertEqual(len(result['rows']),2)
        self.assertEqual(len({x['slot'][:10] for x in result['rows']}),2)

    def test_profile_collision_and_legacy_schedule(self):
        items=[clip('F01',1),clip('F02',2)]
        result=run_plan(request(),items,planned=[['F01','2026-12-31','08:00']])
        self.assertEqual([row['slot'] for row in result['rows']],['2026-12-31T08:02','2026-12-31T08:04'])

    def test_hold_used_no_rate_and_no_late_post(self):
        rows=[dict(clip('F01',1),hold=True),dict(clip('F01',2),used=True),dict(clip('F01',3),rate=None),
              dict(clip('F02',4),reason='STOP'),clip('F02',5)]
        result=run_plan(dict(request(),rate=5,start='2026-12-30',q='ao dai'),rows)
        self.assertEqual([r['slot'][:10] for r in result['rows']],['2026-12-31'])

    def test_bad_input(self):
        for changes in [dict(start='2025-01-01'),dict(count=1),dict(channels=['F01','F01']),
                        dict(times=['08:00','08:00']),dict(rate=-1),dict(per=0)]:
            with self.assertRaises(ValueError):
                run_plan(dict(request(),**changes),[])


if __name__=='__main__':
    unittest.main(verbosity=2)
