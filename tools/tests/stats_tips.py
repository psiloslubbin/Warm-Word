from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time,json
s=subprocess.Popen(['python3','-m','http.server','8143','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8143/'
def ok(n,x):print(('ok ' if x else 'ERR ')+n) if x else print('ERR',n)
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);c=b.new_context(viewport=dict(width=360,height=780),service_workers='block');g=c.new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:print('ERR',e))
  R="!document.getElementById('h-stats').disabled";st=lambda:json.loads(g.evaluate('localStorage.warmword1'));t=lambda w:(g.fill('#w',w),g.press('#w','Enter'))
  g.goto(U);g.wait_for_function(R);g.click('#h-stats');ok('empty page','Nothing here yet' in g.inner_text('#sv'));ok('reset off when empty',g.is_disabled('#rb'));ok('score hidden',g.is_hidden('#pts'));g.click('#back')
  # a save from the version before this page existed
  g.evaluate("""localStorage.warmword1=JSON.stringify({mode:'free',lv:-1,maya:0,stats:{n:8,w:6,gs:150,streak:1,last:Math.round((new Date(new Date().toDateString())-new Date(2026,11,15))/864e5)-1,best:3,pts:129000,top:3200,my:700,mtop:500}})""")
  g.reload();g.wait_for_function(R);print(g.inner_text('#h1s'));ok('title on one line',g.evaluate("document.getElementById('h1').offsetHeight<45&&document.documentElement.scrollWidth==360"));g.screenshot(path='s0.png')
  g.click('#h-stats');x=g.inner_text('#sv');ok('old totals carried',all(k in x for k in('129,000','75%','25','3,200','700')));ok('note about older games','older games' in x);g.click('#back')
  def play(level,seeds,win,bottle=False):
    g.click(f'#lv button:nth-child({level+2})')
    if bottle:g.click('#h-maya');g.mouse.click(180,300)
    g.click('#h-free');[t(w) for w in seeds]
    if win:t(st()['free']['a'])
    else:g.click('#quit');g.click('#quit')
    g.click('#eh')
    if bottle:g.click('#h-maya');g.mouse.click(180,300)
  S='tree kitchen boat hat bread player animal daughter device atmosphere patient advantage'.split()
  play(0,S[:3],1);play(1,S,1);play(3,S[:2],0);play(2,S[:1],1,True)
  a=st();T=a['stats'];ok('12 games, 9 solved',(T['n'],T['w'])==(12,9));ok('all time matches',a['all']==T);ok('levels',[(l['n'],l['w']) for l in T['lv']]==[(1,1),(1,1),(1,1),(1,0)]);ok('buckets',T['dist'][:2]==[2,1]);ok('fewest',T['few']==2)
  g.click('#h-stats');x=g.inner_text('#sv');print(x.replace('\n',' · ')[:520]);ok('bottle share','25% of games' in x);g.screenshot(path='s1.png');g.evaluate('scrollTo(0,9999)');g.screenshot(path='s2.png')
  g.click('#rb');ok('asks first','Reset your stats?' in g.inner_text('#rs') and st()['stats']['n']==12);g.click('#rn');ok('keep',g.is_visible('#rb'));g.click('#rb');g.click('#ry')
  a=st();ok('cleared',a['stats']=={'n':0} and a['all']['n']==12);ok('shows since-reset tab','Nothing here yet' in g.inner_text('#sv'));g.screenshot(path='s3.png')
  g.click('#ru');ok('undo',st()['stats']['n']==12);g.click('#rb');g.click('#ry');g.click('#st-all');ok('all time kept','12' in g.inner_text('#sv .st'));g.click('#back');ok('points at zero',g.inner_text('#pts')=='0 pts')
  g.reload();g.wait_for_function(R);ok('reset survives reload',st()['stats']['n']==0);play(0,[],1);a=st();ok('counts in both',(a['stats']['n'],a['all']['n'])==(1,13))
  g.click('#h-tips');g.wait_for_selector('#o1 span');print(g.evaluate("[...document.querySelectorAll('.ex')].slice(2).map(e=>e.innerText.replace(/\\n/g,' ')).join(' | ')"));g.screenshot(path='s4.png');g.evaluate('scrollTo(0,900)');g.screenshot(path='s5.png');g.evaluate('scrollTo(0,0)');g.click('#back')
  g.click('#h-maya');g.mouse.click(180,300);g.click('#h-stats');g.screenshot(path='s6.png');ok('no sideways scroll',g.evaluate('document.documentElement.scrollWidth')==360);b.close()
finally:s.kill()
