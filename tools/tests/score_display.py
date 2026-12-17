from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time
s=subprocess.Popen(['python3','-m','http.server','8135','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1)
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);g=b.new_page(viewport=dict(width=360,height=740));g.set_default_timeout(6000);g.on('pageerror',lambda e:print('ERR',e))
  g.goto('http://localhost:8135/');g.wait_for_function("!document.getElementById('h-free').disabled")
  L=lambda:print(g.inner_text('#pn'),'| drop',g.text_content('#drop'),'|',g.evaluate("document.querySelector('#pb i').style.width"),'|',g.inner_text('#pts'),'|',g.inner_text('#c'))
  t=lambda w:(g.fill('#w',w),g.press('#w','Enter'))
  g.click('#lv >> text=Expert');g.click('#h-free');L();g.screenshot(path='a.png')
  t('tax');L();t('tax');L();t('supercalifrag');L();g.click('#hint');time.sleep(.5);L();g.screenshot(path='b.png');g.click('#hint');g.click('#hint');g.evaluate('scrollTo(0,500)');time.sleep(2.2);g.screenshot(path='c.png');L()
  t('New York');g.evaluate('scrollTo(0,0)');g.set_viewport_size(dict(width=360,height=740));g.screenshot(path='d.png')
  g.click('#quit');g.click('#quit');print('after give up hidden:',g.is_hidden('#pot'));g.click('#again');print('drop on new word:',repr(g.evaluate("document.getElementById('drop').textContent")),g.inner_text('#pn'));print(g.evaluate('document.documentElement.scrollWidth'));b.close()
finally:s.kill()
