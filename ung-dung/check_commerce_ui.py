"""Run against the existing 0.8 desktop host, never the user's browser profiles."""
import os, shutil, tempfile, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

B = Path(__file__).resolve().parent


def exercise(browser, temp, tag):
    import commerce as c, desktop8
    page=browser.new_page(viewport={'width':1366,'height':800},accept_downloads=True)
    page.set_default_timeout(12000)
    page.context.route('**/*',lambda r:r.abort())
    desktop8.install(page.context)
    errors=[]
    page.on('pageerror',lambda e:(errors.append(str(e)),print('JS',str(e)[:160])))
    page.goto(desktop8.mm.url+'/')
    page.wait_for_function("typeof shop9==='object'&&tab===14")
    page.locator('#nav button').filter(has_text='Tìm sản phẩm').click()
    def act(k):
        page.locator('[data-job="'+k+'"]').first.click()
    def field(k):
        return page.locator('[data-field="'+k+'"]')
    page.wait_for_selector('#metrics9')
    print(tag,page.locator('#metrics9').inner_text().replace('\n',' / '),flush=True)
    print('document width',page.evaluate('document.documentElement.scrollWidth'))
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.set_viewport_size({'width':390,'height':844})
    page.wait_for_timeout(250)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    page.set_viewport_size({'width':1366,'height':800})
    if '--local' in sys.argv:
        assert page.locator('#metrics9 strong').first.inner_text()=='705'
        field('q').fill('may xay')
        act('tiktok')
        assert page.locator('#result9 tbody').inner_text().find('29.500')>=0
        act('shopee')
        field('rate').fill('20')
        assert page.locator('#result9 tbody').count()
        act('reset')
        act('star:0')
        page.locator('[data-job="star:0"].on9').wait_for()
        act('reload')
        page.wait_for_function("document.getElementById('msg9').textContent.includes('đọc lại kho')")
        act('saved')
        assert page.locator('#result9 tbody tr').count()==1
        act('reset')
        video=page.locator('[data-job^="video:"]')
        print('review buttons',video.count(),flush=True)
        assert video.count()>0
        video.first.click()
        page.wait_for_selector('#r7')
        assert page.evaluate("R7.term.length>4 && R7.mode==='all' && R7.filtered.length>0 && R7.filtered.every(x=>x.sku===R7.term)")
    page.locator('#nav button').filter(has_text='Hoa hồng').click()
    page.wait_for_selector('#metrics9')
    with page.expect_download() as event:
        act('sample')
    assert event.value.path().read_text('utf-8-sig').strip()==c.ORDER
    file=temp/'order.csv'
    file.write_text(c.ORDER+'\nshopee,demo,ABC,CONV,2026-12-29,90000,ST-A,pending,85000,5000,10,,\n',encoding='utf-8-sig')
    page.locator('#file9').set_input_files(file)
    page.wait_for_function("document.getElementById('msg9').textContent.includes('cập nhật')")
    assert '8.000' in page.locator('#metrics9').inner_text()
    with page.expect_download() as event:
        act('export')
    assert 'ABC' in event.value.path().read_text('utf-8-sig')
    page.locator('#top button').first.click()
    assert page.locator('#shop9').count()==0
    page.evaluate('go(14)')
    page.wait_for_selector('#pane8')
    assert not errors,errors
    print(tag,'passed',flush=True)


def main():
    import markets_api
    markets_api.accounts=lambda:{}  # isolated test, never connect a configured shop
    tried=0
    with sync_playwright() as p:
        for tag,exe in [('Chrome',r'C:\Program Files\Google\Chrome\Application\chrome.exe'),
                        ('CocCoc',r'C:\Program Files\CocCoc\Browser\Application\browser.exe')]:
            if not Path(exe).is_file():
                continue
            with tempfile.TemporaryDirectory(prefix='commerce-smoke-') as name:
                t=Path(name)
                os.environ['MINMIN_REVIEW_DIR']=name
                shutil.copyfile(B/'data'/'board.sqlite',t/'board.sqlite')
                import desktop8
                desktop8.board7.dbroot=t
                br=p.chromium.launch(executable_path=exe,headless=True)
                try:
                    exercise(br,t,tag)
                    tried+=1
                finally:
                    br.close()
    assert tried


if __name__=='__main__':
    main()
