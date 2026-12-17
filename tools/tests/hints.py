from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time,json,re,math,collections
s=subprocess.Popen(['python3','-m','http.server','8134','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1);N=len(json.load(open(ROOT+'/words.json'))[0]['words'].split())
near=lambda r:math.log(r)/math.log(N)
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);g=b.new_page(viewport=dict(width=390,height=780));g.set_default_timeout(6000);g.on('pageerror',lambda e:print('ERR',e))
  g.goto('http://localhost:8134/');g.wait_for_function("!document.getElementById('h-free').disabled");st=lambda:json.loads(g.evaluate('localStorage.warmword1'))
  steps=[];letters=0;over=0
  for n in range(60):
    g.click(f'#lv button:nth-child({n%4+2})');g.click('#h-free');a=st()['free']['a'];start=n%5
    for w in['food','animal','building','feeling'][:start]:g.fill('#w',w);g.press('#w','Enter')
    best=min([x[1] for x in st()['free']['g']]+[N]);log=[]
    while g.is_enabled('#hint') and 'left' in g.inner_text('#hint'):
      btn=g.inner_text('#hint');g.click('#hint');m=g.inner_text('#say');log.append((btn,m))
      k=re.match(r'Hint: (\S+) is ([\d,]+)',m)
      if k:
        r=int(k[2].replace(',',''));d=(near(best)-near(r))*100;steps.append(d);best=r
        if d>15.001:over+=1;print('OVER',a,m,d)
      else:letters+=1
    if n in(0,3,6,21):print(a,start,'|',' / '.join(x[1].replace('Hint: ','') for x in log),'\n   ',[x[0] for x in log],g.inner_text('#c'))
    if n==6:g.evaluate('scrollTo(0,0)');g.screenshot(path='a.png')
    g.click('#quit');g.click('#quit');g.click('#eh')
  print('hints',len(steps),'over 15:',over,'under 5:',sum(d<4.999 for d in steps),'letters',letters,'avg',round(sum(steps)/len(steps),1),'spread',collections.Counter(int(d//2.5)*2.5 for d in steps))
  print('width',g.evaluate('document.documentElement.scrollWidth'));b.close()
finally:s.kill()
