from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time,json
s=subprocess.Popen(['python3','-m','http.server','8131','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8131/';R="!document.getElementById('h-daily').disabled"
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
  def new(t=None):
    c=b.new_context(viewport=dict(width=390,height=780),service_workers='block');c.grant_permissions(['clipboard-read','clipboard-write']);g=c.new_page();g.set_default_timeout(5000);g.on('pageerror',lambda e:print('ERR',e))
    if t:g.clock.set_fixed_time(t)
    return g
  g=new();g.goto(U);g.wait_for_function(R);st=lambda g=g:json.loads(g.evaluate('localStorage.warmword1'))
  H=lambda g=g:print('HOME>',g.inner_text('#cards').replace('\n',' · '),'|',g.inner_text('#pts'))
  t=lambda w,g=g:(g.fill('#w',w),g.press('#w','Enter'))
  H();g.screenshot(path='a.png')
  g.click('#h-daily');print(g.inner_text('#h1'),'|',g.inner_text('#say'));t('music');t('food');g.click('#back');H()
  g.click('#h-daily');t(st()['daily']['a']);print('RESULT>',g.inner_text('#end').replace('\n',' · '));g.screenshot(path='b.png')
  g.click('#eh');H();g.screenshot(path='c.png')
  g.click('#lv >> text=Expert');g.click('#h-free');print(g.inner_text('#c')[:40]);t('tax');g.click('#back');H()
  g.reload();g.wait_for_function(R);H();g.click('#h-free');print('continued rows',len(g.query_selector_all('#l li')));t(st()['free']['a']);print(g.inner_text('#end .row'));g.click('#again');print(g.inner_text('#say'),st()['free']['l'])
  g.click('#quit');g.click('#quit');print('gave up>',g.inner_text('#end .st').replace('\n',' '));g.click('#eh')
  g.click('#h-daily');print('reopen result:',g.is_visible('#end'));g.click('#back')
  g.click('#h-set');t('river');g.evaluate('navigator.share=undefined');g.click('#s1');time.sleep(.2);link=g.evaluate('navigator.clipboard.readText()').split()[-1];g.click('#back');H()
  g.click('#h-set');g.click('#s2');t('lake');t('river');print(g.inner_text('#h1'),g.inner_text('#end .row'));g.click('#eh');H()
  h=new();h.goto(link);h.wait_for_function("!document.getElementById('go').disabled");print('link>',h.inner_text('#h1'),h.inner_text('#say'));h.fill('#w','river');h.press('#w','Enter');h.click('#eh');print(h.inner_text('#ss'))
  h=new();h.goto(U+'#c-abcdef');h.wait_for_function(R);print('bad link>',h.inner_text('#hs'))
  for q in(g,):print('width',q.evaluate('document.documentElement.scrollWidth'))
  # saved by version 8, mid-game and finished, next day
  k=new('2026-12-17T09:00:00');k.goto(U);k.wait_for_function(R)
  k.evaluate("""localStorage.warmword1=JSON.stringify({mode:'free',lv:2,stats:{streak:1,last:1,best:1,pts:2190,top:2190},daily:{a:'ocean',l:1,n:1,h:0,done:'won',p:900,g:[['sea',2],['ocean',1]]},free:{a:'innuendo',l:3,h:1,done:'',g:[['tax',900],['false',80,1]]}})""")
  k.reload();k.wait_for_function(R);print('from v8 next day>',end='');H(k);k.evaluate("document.body.style.zoom=1");k.set_viewport_size(dict(width=900,height=700));k.screenshot(path='d.png')
  k.click('#h-free');print(k.inner_text('#c'));b.close()
finally:s.kill()
