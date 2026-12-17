from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time
s=subprocess.Popen(['python3','-m','http.server','8142','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1)
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);g=b.new_page(viewport=dict(width=390,height=780));g.set_default_timeout(15000);g.on('pageerror',lambda e:print('ERR',e))
  g.add_init_script("let Q=[];window.__real=performance.now.bind(performance);window.__step=null;performance.now=()=>window.__step??window.__real();const R=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>window.__step==null?R(f):(Q.push(f),0);window.__go=ms=>{window.__step=ms;const q=Q;Q=[];q.forEach(f=>f(ms))}")
  g.goto('http://localhost:8142/');g.wait_for_function("!document.getElementById('h-maya').disabled");t=lambda w:(g.fill('#w',w),g.press('#w','Enter'))
  g.click('#h-set');t('ocean');g.click('#s2');t('tax');t('boat');g.evaluate('window.__go(0)');g.click('#maya')
  for i,ms in enumerate((500,750,1250,1750,2750,4250,4800,5100,6300)):g.evaluate(f'window.__go({ms})');g.screenshot(path=f'w{i}.png')
  g.evaluate('window.__go(20000)');g.evaluate('window.__step=null');time.sleep(.3)
  shot=lambda n:g.locator('#t').screenshot(path=n);shot('f0.png');t('sea');shot('f1.png');t('guitar');shot('f2.png');t('ocean');g.screenshot(path='w9.png');g.click('#eh');g.locator('#ha').screenshot(path='f3.png')
  for k in('off','on'):
    t0=time.time();g.click('#h-maya');g.wait_for_selector('#wash',state='hidden');print(k,round(time.time()-t0,1),'s')
  b.close()
finally:s.kill()
