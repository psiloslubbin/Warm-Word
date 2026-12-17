from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time,json
s=subprocess.Popen(['python3','-m','http.server','8138','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1)
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);c=b.new_context(viewport=dict(width=390,height=780));c.grant_permissions(['clipboard-read','clipboard-write']);g=c.new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:print('ERR',e))
  g.goto('http://localhost:8138/');g.wait_for_function("!document.getElementById('h-set').disabled")
  t=lambda w:(g.fill('#w',w),g.press('#w','Enter'));n=lambda:len(json.loads(g.evaluate('localStorage.warmword1')).get('flags',[]))
  g.click('#h-set');t('ocean');g.click('#s2')
  for w in['guitar','Italian','boat','tax']:t(w)
  pn=g.inner_text('#pn');g.click('#l button[data-w=guitar]');time.sleep(.6);print(g.inner_text('#toast').replace('\n',' · '),n(),'score same',pn==g.inner_text('#pn'));g.screenshot(path='a.png')
  g.click('#tu');print(g.inner_text('#tt').replace('\n',' · '),n(),g.get_attribute('#l button[data-w=guitar]','aria-pressed'))
  g.click('#l button[data-w=italian]');g.click('#l button[data-w=boat]');print(g.inner_text('#tt').replace('\n',' · '));g.click('#tc');time.sleep(.2);print(g.inner_text('#tc'),'|',g.evaluate('navigator.clipboard.readText()'))
  g.click('#tx');print('closed',g.is_hidden('#toast'),g.inner_text('#fn'));t('ocean');g.click('#l button[data-w=tax]');time.sleep(.5);print('on results',g.is_visible('#toast'),n());g.screenshot(path='b.png');g.click('#back');print('home hides it',g.is_hidden('#toast'));b.close()
finally:s.kill()
