from playwright.sync_api import sync_playwright as P
import subprocess,time,shutil,re,os
# rehearses two updates in a row, then checks the message with no connection
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));D='/tmp/warmword-srv';shutil.rmtree(D,ignore_errors=True);shutil.copytree(ROOT,D,ignore=shutil.ignore_patterns('.*','tools'))
NOW=int(re.search(r'VER=(\d+)',open(D+'/index.html').read())[1])
def bump(n):
  for f,a,b in(('sw.js',r'warmword-v\d+',f'warmword-v{n}'),('index.html',r'VER=\d+',f'VER={n}')):
    s=open(D+'/'+f).read();open(D+'/'+f,'w').write(re.sub(a,b,s,count=1))
srv=lambda:subprocess.Popen(['python3','-m','http.server','8129','-d',D],stdout=-3,stderr=-3)
s=srv();time.sleep(1);R="!document.getElementById('go').disabled"
with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);c=b.new_context(viewport=dict(width=390,height=780));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e))
  v=lambda:g.inner_text('#ver');ban=lambda:g.is_visible('#new-v')
  g.goto('http://localhost:8129/');g.wait_for_function(R);time.sleep(2);print('first visit banner:',ban());g.click('#h-daily')
  g.fill('#w','tax');g.press('#w','Enter')
  g.reload();g.wait_for_function(R);g.click('#help');print(v());g.click('#chk');time.sleep(4);print('no update:',v(),ban())
  bump(NOW+1);g.click('#chk');g.wait_for_selector('#new-v',state='visible');print('found:',v(),'|',g.inner_text('#chk'));g.screenshot(path='a.png')
  g.click('#ref');g.wait_for_function(R);g.click('#help');print('after refresh:',v(),ban(),g.inner_text('#ds'))
  bump(NOW+2);g.reload();g.wait_for_function(R);g.wait_for_selector('#new-v',state='visible');print('auto banner on open ok');g.click('#help');g.click('#chk');time.sleep(.5);g.wait_for_function(R);g.click('#help');print('via button:',v())
  s.kill();s.wait();g.click('#chk');time.sleep(5);print('offline:',v());print(g.evaluate('document.documentElement.scrollWidth'))
  b.close()
s.kill()
