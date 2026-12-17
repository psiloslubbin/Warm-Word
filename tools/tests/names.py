from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time
s=subprocess.Popen(['python3','-m','http.server','8132','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1)
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);g=b.new_page(viewport=dict(width=390,height=780));g.set_default_timeout(5000);g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8132/');g.wait_for_function("!document.getElementById('h-set').disabled")
  t=lambda w:(g.fill('#w',w),g.press('#w','Enter'),print(g.inner_text('#say')))
  g.click('#h-set');t('pasta');g.click('#s2')
  for w in["Italian","Vermont","italians","chosen","queens","McDonald's","café","New York","Vermnt","French","polish","iPhone"]:t(w)
  for _ in range(3):g.click('#hint');print(g.inner_text('#say'))
  g.screenshot(path='a.png');t('pasta');print(g.inner_text('#end').split('Closest')[1][:130]);g.click('#again');t('vermont');print(g.inner_text('#sent h2'));g.click('#s2');t('maple')
  for _ in range(3):g.click('#hint');print(g.inner_text('#say'))
  b.close()
finally:s.kill()
