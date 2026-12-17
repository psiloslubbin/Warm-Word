from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time
s=subprocess.Popen(['python3','-m','http.server','8140','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1)
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);g=b.new_page(viewport=dict(width=360,height=780));g.set_default_timeout(20000);g.on('pageerror',lambda e:print('ERR',e))
  g.goto('http://localhost:8140/');g.wait_for_function("!document.getElementById('h-maya').disabled");t=lambda w:(g.fill('#w',w),g.press('#w','Enter'))
  g.screenshot(path='a.png');g.click('#lv >> text=Expert');g.click('#h-free')
  for _ in range(8):
    if 'left' in g.inner_text('#hint') and g.is_enabled('#hint'):g.click('#hint')
  print(g.inner_text('#hint'),'fits',g.evaluate("[...document.querySelectorAll('#act button')].every(b=>b.scrollWidth<=b.clientWidth)"));g.click('#quit');print(g.inner_text('#quit'),g.evaluate("document.getElementById('quit').scrollWidth<=document.getElementById('quit').clientWidth"));time.sleep(3.2);g.screenshot(path='b.png')
  g.click('#maya');g.wait_for_selector('#wash',state='hidden');time.sleep(.3);g.mouse.move(5,400);g.screenshot(path='c.png');print(g.get_attribute('#maya','aria-checked'));g.click('#back');time.sleep(.5);g.screenshot(path='d.png')
  g.click('#h-maya');g.wait_for_selector('#wash',state='hidden');print(g.get_attribute('#h-maya','aria-checked'),g.evaluate('document.documentElement.scrollWidth'));b.close()
finally:s.kill()
