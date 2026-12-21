from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time,json
s=subprocess.Popen(['python3','-m','http.server','8145','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1)
def ok(n,x):print(('ok ' if x else 'ERR ')+n)
# counts every note and hiss the page starts, without needing speakers
SPY="""(()=>{window.__n={osc:0,noise:0};const A=window.AudioContext;window.AudioContext=class extends A{constructor(){super();const o=this.createOscillator.bind(this),b=this.createBufferSource.bind(this);
 this.createOscillator=()=>{__n.osc++;return o()};this.createBufferSource=()=>{__n.noise++;return b()}}}})()"""
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport=dict(width=360,height=780),service_workers='block');c.add_init_script(SPY)
  g=c.new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:print('ERR',e))
  g.goto('http://localhost:8145/');g.wait_for_function("!document.getElementById('h-free').disabled");n=lambda:g.evaluate('__n.osc+__n.noise')
  g.click('#h-free');t=lambda w:(g.fill('#w',w),g.press('#w','Enter'))
  a=n();t('tree');ok('a guess makes a note',n()>a)
  a=n();t('tree');ok('a repeat makes a soft bump',n()>a)
  a=n();t('qzxv');ok('an unknown word makes a soft bump',n()>a)
  a=n();g.click('#hint');ok('a hint chimes',n()>a)
  a=n();g.click('#maya');g.wait_for_timeout(500);ok('the spray bottle sprays',g.evaluate('__n.noise')>0 and n()>a+20);g.mouse.click(180,400);g.wait_for_timeout(400)
  a=n();ans=json.loads(g.evaluate('localStorage.warmword1'))['free']['a'];t(ans);ok('solving plays a tune',n()>a+15)
  g.click('#help');ok('sound button shows',g.inner_text('#snd')=='Sound on');g.screenshot(path='snd0.png');g.click('#snd');ok('turns off',g.inner_text('#snd')=='Sound off' and json.loads(g.evaluate('localStorage.warmword1'))['snd']==0)
  g.click('#ok');g.click('#eh') if g.is_visible('#eh') else None
  g.goto('http://localhost:8145/');g.wait_for_function("!document.getElementById('h-free').disabled");g.click('#h-free');a=n();t('kitchen');t('qzxv');ok('silent when off',n()==a)
  g.click('#help');ok('still off after reload',g.inner_text('#snd')=='Sound off');b.close()
finally:s.kill()
