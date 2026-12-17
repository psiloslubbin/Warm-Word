from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time,json
s=subprocess.Popen(['python3','-m','http.server','8139','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1)
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);c=b.new_context(viewport=dict(width=390,height=780));c.grant_permissions(['clipboard-read','clipboard-write']);g=c.new_page();g.set_default_timeout(20000);g.on('pageerror',lambda e:print('ERR',e))
  # a clock the test can step, so each stage of the animation can be looked at
  g.add_init_script("let T=0,Q=[];window.__real=performance.now.bind(performance);window.__step=null;performance.now=()=>window.__step??window.__real();const R=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>window.__step==null?R(f):(Q.push(f),0);window.__go=ms=>{window.__step=ms;const q=Q;Q=[];q.forEach(f=>f(ms))}")
  g.goto('http://localhost:8139/');g.wait_for_function("!document.getElementById('h-maya').disabled")
  st=lambda:json.loads(g.evaluate('localStorage.warmword1'));t=lambda w:(g.fill('#w',w),g.press('#w','Enter'))
  L=lambda n:print(n,'|',g.inner_text('#say'),'|',g.inner_text('#pn'),'|',g.inner_text('#sb'),'|',g.inner_text('#hint'),'|',g.inner_text('#pts'),'|',g.get_attribute('#rg','aria-label')[7:])
  g.click('#h-set');t('ocean');g.click('#s2');t('tax');t('animal');g.click('#hint');g.click('#hint');L('before')
  g.evaluate("window.__go(0)");g.click('#maya');k=0
  for ms in(250,480,700,1000,1500,1800,2100,2700):g.evaluate(f'window.__go({ms})');g.screenshot(path=f'w{k}.png');k+=1
  g.evaluate('window.__go(9000)');print('overlay gone',g.is_hidden('#wash'),g.is_hidden('#stamp'));L('after');g.evaluate('window.__step=null')
  for _ in range(12):
    if g.is_enabled('#hint') and 'letter' not in g.inner_text('#hint'):g.click('#hint')
  L('many free hints');g.screenshot(path='w8.png');g.click('#hint');g.click('#hint');g.click('#hint');L('letters');print('hint used up',g.is_disabled('#hint'))
  g.click('#maya');L('try to turn off');print('still clean',g.evaluate('document.body.dataset.maya'));t('boat');t('ocean');print(g.inner_text('#end')[:230].replace('\n',' '));g.click('#copy');time.sleep(.2);print(g.evaluate('navigator.clipboard.readText()').split('\n')[0])
  g.click('#eh');print('home after: theme',repr(g.evaluate('document.body.dataset.maya')),g.inner_text('#pts'))
  g.click('#h-maya');g.mouse.click(200,300);print('tap skips',g.is_hidden('#wash'),g.evaluate('document.body.dataset.maya'),g.inner_text('#pts'));g.screenshot(path='w9.png')
  g.click('#h-free');g.click('#hint');a=st()['free'];t(a['a']);f=st();print('maya total',f['stats'].get('my'),'regular',f['stats'].get('pts'),'won',f['free']['p'],'mult',a['l']);g.screenshot(path='w10.png')
  g.click('#eh');g.evaluate("window.__go(0)");g.click('#h-maya')
  for i,ms in enumerate((350,700,1400)):g.evaluate(f'window.__go({ms})');g.screenshot(path=f'w{11+i}.png')
  g.evaluate('window.__go(9000)');g.evaluate('window.__step=null');g.click('#h-free');g.click('#again') if g.is_visible('#again') else 0;print('regular again',g.inner_text('#hint'),g.inner_text('#pts'))
  t0=time.time();g.click('#maya');g.wait_for_selector('#wash',state='hidden');print('real run',round(time.time()-t0,1),'s');g.click('#maya');g.wait_for_selector('#wash',state='hidden');print('unused word goes back',g.inner_text('#hint'))
  g.emulate_media(reduced_motion='reduce');g.click('#maya');print('reduced motion',g.is_hidden('#wash'),g.inner_text('#hint'),g.evaluate('document.documentElement.scrollWidth'));b.close()
finally:s.kill()
