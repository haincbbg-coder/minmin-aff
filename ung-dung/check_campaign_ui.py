"""Isolated desktop smoke test. Do not launch any connected browser profile."""
import os,tempfile,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

B=Path(__file__).resolve().parent


def test(p,exe,folder):
    os.environ['MINMIN_REVIEW_DIR']=str(folder)
    shutil.copyfile(B/'data/board.sqlite',folder/'board.sqlite')
    import desktop8 as app,markets_api as api
    app.board7.dbroot=folder
    api.accounts=lambda:{}
    br=p.chromium.launch(executable_path=exe,headless=True)
    errors=[]
    try:
        pg=br.new_page(viewport={'width':1366,'height':850},accept_downloads=True)
        pg.context.route('**/*',lambda r:r.abort())
        app.install(pg.context)
        pg.set_default_timeout(40000)
        pg.on('pageerror',lambda e:(print('error',str(e)[:110]),errors.append(e)))
        pg.goto(app.mm.url+'/')
        pg.wait_for_function("typeof campaign9==='object'&&tab===14")
        pg.locator('#nav button').filter(has_text='Chiến dịch').click()
        pg.wait_for_selector('#cpGoal')
        for w in (1366,390,1920,1366):
            pg.set_viewport_size({'width':w,'height':870})
            pg.wait_for_timeout(160)
            print(w,pg.evaluate('document.documentElement.scrollWidth'),flush=True)
            assert pg.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        def click(name):
            pg.locator('[data-action="'+name+'"]').first.click()
        click('fresh')
        pg.locator('#cpText').fill('50 tài khoản, mỗi ngày 5 bài trong 10 ngày')
        click('parse')
        pg.wait_for_function("document.querySelector('#cpCount').value==='50'")
        assert pg.locator('#cpDays').input_value()=='10'
        assert pg.locator('#cpPer').input_value()=='5'
        click('fresh')
        click('plan')
        pg.wait_for_selector('#cpPlan tbody tr')
        count=pg.locator('#cpPlan tbody tr').count()
        assert count>0
        print('planned',count,flush=True)
        with pg.expect_download() as event:
            click('csv')
        assert 'Sub-ID' in event.value.path().read_text('utf-8-sig')
        click('save')
        pg.wait_for_selector('[data-action="video:0"]',state='visible')
        pg.wait_for_function("document.querySelector('#cpMsg')?.textContent.includes('Chưa bật đăng')")
        assert pg.locator('[data-action="arm"]').count()==0
        click('video:0')
        pg.wait_for_function("tab===13 && R7.filtered.length===1")
        pg.evaluate('go(8)')
        pg.wait_for_selector('#metrics9')
        import catalog
        sku=catalog.rows(catalog.A/'xep-hang.csv')[0][5]
        pg.locator('[data-field="q"]').fill(sku)
        pg.locator('[data-job="plan:0"]').click()
        pg.wait_for_selector('#cpQ')
        assert pg.locator('#cpQ').input_value()==sku
        pg.evaluate('go(8)')
        pg.wait_for_selector('#metrics9')
        pg.locator('[data-field="q"]').fill(sku)
        pg.locator('[data-job="muse:0"]').click()
        pg.wait_for_selector('#x8sku')
        assert pg.locator('#x8sku').input_value()==sku
        assert 52<=len(pg.locator('#x8voice').input_value().split())<=91
        pg.get_by_role('button',name='Kiểm tra trước khi quay',exact=True).click()
        pg.wait_for_selector('#prepared8 img')
        assert not list(folder.rglob('attempt'))
        pg.evaluate('go(10)')
        pg.wait_for_selector('#metrics9')
        assert not errors,errors
        print('OK',Path(exe).name,flush=True)
    except Exception:
        print(pg.locator('#root').inner_text()[:380],flush=True)
        raise
    finally:
        br.close()


if __name__=='__main__':
    ran=0
    with sync_playwright() as p:
        for exe in [r'C:\Program Files\Google\Chrome\Application\chrome.exe',r'C:\Program Files\CocCoc\Browser\Application\browser.exe']:
            if Path(exe).is_file():
                with tempfile.TemporaryDirectory(prefix='MinMin-ui9-') as temp:
                    test(p,exe,Path(temp))
                    ran+=1
    assert ran
