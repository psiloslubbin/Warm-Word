from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time,json,re
s=subprocess.Popen(['python3','-m','http.server','8137','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1)
RP=[0,50,100,200,300,500];ring=lambda r:5 if r==1 else 4 if r<=10 else 3 if r<=100 else 2 if r<=1000 else 1 if r<=5000 else 0
def expect(g):   # independent re-count
  top=0;p=0;bull=0
  for x in g['g']:
    k=ring(x[1])
    for q in range(top+1,k+1):
      if len(x)<3:
        if q==5:bull=500-(250 if g.get('k') else 0)
        else:p+=RP[q]
    top=max(top,k)
  m=[1,1.5,2,3][g['l']];return (p+bull)*m,(p+bull+(max(0,500-10*len(g['g'])) if bull else 0))*m
num=lambda t:float(re.sub(r'[^\d.]','',t))
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);c=b.new_context(viewport=dict(width=360,height=780));c.grant_permissions(['clipboard-read','clipboard-write']);g=c.new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:print('ERR',e))
  g.goto('http://localhost:8137/');g.wait_for_function("!document.getElementById('h-set').disabled")
  st=lambda:json.loads(g.evaluate('localStorage.warmword1'));t=lambda w:(g.fill('#w',w),g.press('#w','Enter'))
  L=lambda:print('  ',g.inner_text('#say'),'|',g.inner_text('#pn'),'|',g.text_content('#drop'),'|',g.inner_text('#sb'),'|',g.inner_text('#hint'),'|',g.get_attribute('#rg','aria-label'))
  g.click('#h-set');t('ocean');print(g.inner_text('#sent p:nth-of-type(2)')[:30]);g.click('#s2');L()
  for w in['tax','animal']:t(w);L()
  g.click('#hint');L();time.sleep(.3);g.screenshot(path='a.png');t('boat');L();t('fish');L();g.screenshot(path='b.png')
  while 'letter' not in g.inner_text('#hint'):g.click('#hint')
  L();g.click('#hint');L();t('ocean');print(g.inner_text('#end')[:260]);g.screenshot(path='c.png');g.click('#copy');time.sleep(.2);print(g.evaluate('navigator.clipboard.readText()'));g.click('#eh')
  # leap, give up keeps rings, random games against the independent count
  bad=0;tot=0;n=0;seeds='food animal building feeling music money water happy run doctor'.split()
  for k in range(48):
    g.click(f'#lv button:nth-child({k%4+2})');g.click('#h-free');a=st()['free']['a']
    for w in seeds[:k%7]:t(w)
    for _ in range(k%5):
      if g.is_enabled('#hint'):g.click('#hint')
    if k%3:t(seeds[8])
    f=st()['free']
    if num(g.inner_text('#pn'))!=expect(f)[0]:bad+=1;print('LIVE',a,g.inner_text('#pn'),expect(f),f)
    if k%4==3:g.click('#quit');g.click('#quit')
    else:t(a)
    f=st()['free'];tot+=f['p'];n+=1
    if f['p']!=expect(f)[1] or num(g.inner_text('#end .big'))!=f['p']:bad+=1;print('END',a,f['p'],expect(f))
    g.click('#eh')
  print('games',n,'mismatches',bad,'total ok',st()['stats']['pts']==tot)
  # mid-game saved by version 14
  g.evaluate("""localStorage.warmword1=JSON.stringify({mode:'free',lv:-1,stats:{n:3,w:2,gs:20,streak:1,last:1,best:1,pts:5000,top:3000},daily:{a:'ocean',l:1,n:1,h:0,done:'won',p:900,g:[['sea',2],['ocean',1]]},free:{a:'innuendo',l:3,h:2,done:'',g:[['tax',900],['false',80,1],['rumor',5]]}})""")
  g.reload();g.wait_for_function("!document.getElementById('h-set').disabled");g.click('#h-free');print('v14 save:',end='');L();g.click('#help');g.screenshot(path='d.png',full_page=False);print(g.evaluate('document.documentElement.scrollWidth'));b.close()
finally:s.kill()
