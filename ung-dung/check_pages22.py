"""Offline acceptance. Intercept all browser requests. Never open GPM or send posts."""
import os,unittest,tempfile,shutil,re,time,json
from pathlib import Path
from unittest.mock import patch
from playwright.sync_api import sync_playwright
import board7 as b,pages22 as p,fb_scan22 as f,live8, browser8, gateway12 as gateway
from check_gateway12 import Channel,go,Res
UID=browser8.profiles['FB'][1]
OTHER='a0000000-0000-4000-8000-000000000001'
PID='123456789012345'
EXE=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
def sample(pid=PID,label='Bếp QA',post='hint'):
    return dict(pages=[dict(page=pid,label=label,post=post,shopee='unknown')],complete=True,note='Đã đọc 1 Page có ID.',actor='Hồ sơ thử')
def selection():
    return dict(page=PID,uid=UID,source='F01',label='Bếp QA')
class Checks(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        orig=b.dbroot
        self.addCleanup(setattr,b,'dbroot',orig)
        b.dbroot=Path(folder.name)
        p.snapshot()
    def test_error(self):
        class Refuse(Channel):
            def open(self,req,timeout):
                body=json.loads(req.data)
                if body['params'].get('name')=='start_profile':
                    self.start_count+=1
                    return Res(json.dumps(dict(id=body['id'],result=dict(isError=True,content=[dict(type='text',text='ProfileInUse DO_NOT_RELAY')]))).encode())
                return super().open(req,timeout)
        ch=Refuse()
        with self.assertRaises(gateway.Failure) as t:go(ch)
        self.assertEqual(t.exception.reason,'busy')
        self.assertNotIn('DO_NOT_RELAY',str(t.exception))
        self.assertEqual(ch.start_count,1)
    def test_discover_and_link(self):
        with patch.object(gateway.Session,'begin'),patch.object(gateway.Session,'listing',return_value=[('FB Test',OTHER),('unrelated',UID)]),patch.object(live8,'drive') as driver:
            a=p.discover('')['items']
            self.assertEqual(a,[dict(uid=OTHER,name='FB Test')])
            p.link(a[0]);p.link(a[0])
            self.assertEqual(len(p.snapshot()['accounts']),2)
            driver.assert_not_called()
    def test_invalid(self):
        for url in ('https://www.facebook.com.evil.example/123456','https://www.facebook.com/profile.php?id=123456&id=123459','http://www.facebook.com/1234567','https://www.facebook.com/pages/'):
            self.assertIsNone(f.address(url))
        self.assertEqual(f.evidence(['Tạo bài viết','Gắn thẻ sản phẩm']),('hint','hint'))
        self.assertEqual(f.evidence(['Không thể đăng bài','Gắn sản phẩm Shopee']),('no','yes'))
    def test_routes(self):
        p.store(UID,sample())
        p.choose([selection()])
        with self.assertRaises(ValueError):p.choose([selection(),selection()])
        self.assertTrue(p.snapshot()['pages'][0]['selected'])
        p.store(UID,sample('111222333444'))
        previous=next(x for x in p.snapshot()['pages'] if x['selected'])
        self.assertFalse(previous['present'])
        self.assertFalse(previous['valid'])
        p.store(UID,sample(label='Tên mới'))
        self.assertFalse(next(x for x in p.snapshot()['pages'] if x['selected'])['valid'])
        with self.assertRaises(ValueError):p.choose([selection()])
        p.store(UID,sample(post='no'))
        with self.assertRaises(ValueError):p.choose([selection()])
        p.store(UID,sample())
        p.handle({'action':'pages.daily','uid':UID,'on':True})
        p.failure(UID,'Lỗi')
        self.assertFalse(p.snapshot()['accounts'][0]['daily'])
        self.assertFalse(next(x for x in p.snapshot()['pages'] if x['selected'])['valid'])
    def test_detail(self):
        p.store(UID,sample())
        with patch.object(live8,'drive',return_value=dict(page=PID,label='Bếp QA',post='yes',shopee='hint')) as mock:
            p.start([UID],PID)
            self.assertTrue(p.job.acquire(timeout=4))
            p.job.release()
            self.assertEqual(mock.call_args.args[0]['inspect']['page'],PID)
            self.assertEqual(p.snapshot()['pages'][0]['post'],'yes')
            self.assertEqual(p.snapshot()['pages'][0]['shopee'],'hint')
    def test_batch_stops(self):
        with b.db() as c:c.execute('insert into accounts22(uid,name) values(?,?)',(OTHER,'QA2'))
        with patch.object(live8,'drive',side_effect=ValueError('ProfileInUse')) as mock:
            p.start([UID,OTHER])
            self.assertTrue(p.job.acquire(timeout=4))
            p.job.release()
            self.assertEqual(mock.call_count,1)
            self.assertEqual(p.snapshot()['accounts'][0]['state'],'error')
    def test_html(self):
        with sync_playwright() as pw:
            br=pw.chromium.launch(executable_path=EXE,headless=True)
            tab=br.new_page()
            tab.route('**/*',lambda r:r.abort())
            def nav(t,path):
                t.set_content('<main><h1>QA</h1></main>' if path=='/me/' else """
                <main><h2>Trang bạn quản lý (2)</h2>
                <article><a href="https://www.facebook.com/profile.php?id=123456789012345">Bếp QA</a><button>Tạo bài viết</button></article>
                <article><a href="https://www.facebook.com/111222333444/">Đồ dùng QA</a></article>
                <h2>Trang gợi ý</h2><a href="https://www.facebook.com/88888888">Khác</a></main>""")
            result=f.collect(tab,lambda t:None,nav)
            self.assertEqual(len(result['pages']),2)
            self.assertEqual(result['actor'],'QA')
            self.assertTrue(result['complete'])
            self.assertEqual(result['pages'][0]['post'],'hint')
            self.assertEqual(result['pages'][1]['post'],'unknown')
            tab.set_content('<main><h2>Trang gợi ý</h2></main>')
            with self.assertRaises(ValueError):f.managed(tab,lambda t:None,lambda n:None)
            br.close()
    def test_ui_campaign(self):
        import desktop8 as app,markets_api as api,campaign9 as c
        app.board7.dbroot=b.dbroot
        err=[]
        with patch.object(live8,'drive',return_value=sample()) as call,patch.object(api,'accounts',return_value={}),sync_playwright() as pw:
            br=pw.chromium.launch(executable_path=EXE,headless=True)
            tab=br.new_page(viewport=dict(width=1366,height=850))
            tab.context.route('**/*',lambda r:r.abort())
            app.install(tab.context)
            tab.on('pageerror',lambda e:err.append(str(e)))
            tab.set_default_timeout(60000)
            tab.goto(app.mm.url+'/')
            tab.locator('#nav button').filter(has_text='Chiến dịch').click()
            tab.wait_for_selector('#cpGoal')
            tab.locator('#cpRoot details summary').first.click()
            tab.locator('[data-action="FB"]').click()
            tab.wait_for_selector('[data-pick]',timeout=15000)
            self.assertEqual(call.call_count,1)
            self.assertEqual(call.call_args.args[0]['op'],'pages22')
            self.assertEqual(call.call_args.args[0]['assigned'][1],UID)
            for w in (390,1366):
                tab.set_viewport_size(dict(width=w,height=876))
                tab.wait_for_timeout(250)
                self.assertTrue(tab.evaluate("document.documentElement.scrollWidth<=innerWidth+1"))
            tab.locator('[data-pick]').check()
            tab.locator('[data-src]').select_option('F01')
            if os.environ.get('PAGES_QA'):tab.screenshot(path=os.environ['PAGES_QA'])
            tab.locator('#p22Use').click()
            box=tab.locator('[data-ch][value="F'+PID+'"]')
            box.wait_for()
            self.assertTrue(box.is_checked())
            self.assertEqual(tab.locator('[data-ch]:checked').count(),1)
            tab.locator('[data-action="plan"]').click()
            tab.wait_for_selector('#cpPlan tbody tr',timeout=55000)
            tab.locator('[data-action="save"]').click()
            tab.wait_for_function("document.querySelector('#cpHistory')?.selectedOptions[0]?.text.includes('Đã lập phiếu')",timeout=55000)
            with b.db() as conn:
                d=next(v for v in b.records(conn).values() if v.get('route22'))
                self.assertEqual(d['c'],'F'+PID)
                self.assertEqual(d['route22']['uid'],UID)
                self.assertIn('F'+PID,d['sub'][0])
                self.assertEqual(p.ensure(conn,d)['page'],PID)
            self.assertEqual(live8.inventory()['rows'][0]['name'],'Bếp QA')
            p.choose([])
            with b.db() as conn,self.assertRaises(ValueError):p.ensure(conn,d)
            self.assertEqual(call.call_count,1)
            self.assertFalse(err,err)
            br.close()
if __name__=='__main__':unittest.main(verbosity=2)
