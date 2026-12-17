from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time
s=subprocess.Popen(['python3','-m','http.server','8133','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8133/'
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
  def new():
    c=b.new_context(viewport=dict(width=390,height=780),service_workers='block');c.grant_permissions(['clipboard-read','clipboard-write']);g=c.new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:print('ERR',e));return g
  g=new();g.goto(U);g.wait_for_function("!document.getElementById('h-set').disabled");g.evaluate("navigator.share=undefined");g.click('#h-set')
  for w in'pizza water the basement Vermont kissing lighthouse ennui squawk supercilious'.split():
    g.fill('#w',w);g.press('#w','Enter');print(w,'>',g.inner_text('#sent .big'),'|',g.inner_text('#sent p:nth-of-type(2)')[:28])
    if w=='ennui':g.screenshot(path='a.png');g.click('#s1');time.sleep(.2);txt=g.evaluate('navigator.clipboard.readText()');print('  ',txt)
    g.click('#s3')
  h=new();h.goto(txt.split()[-1]);h.wait_for_function("!document.getElementById('go').disabled");print(h.inner_text('#say'),'|',h.inner_text('#c'));h.screenshot(path='b.png')
  h.click('#back');print(h.inner_text('#ss'));h.click('#h-set');h.fill('#w','ennui');h.press('#w','Enter');print(h.inner_text('#end .big'),h.inner_text('#pts'));h.click('#copy');time.sleep(.2);print(h.evaluate('navigator.clipboard.readText()'));b.close()
finally:s.kill()
