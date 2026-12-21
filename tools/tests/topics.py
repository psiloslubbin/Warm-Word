from playwright.sync_api import sync_playwright as P
import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
import subprocess,time,json,collections
s=subprocess.Popen(['python3','-m','http.server','8144','-d',ROOT],stdout=-3,stderr=-3);time.sleep(1)
d={k:v for x in json.load(open(ROOT+'/words.json')) for k,v in x.items()};T={n:set(w.split()) for n,w in d['topics']};LV={w:i for i,l in enumerate(d['levels']) for w in l.split()}
def ok(n,x):print(('ok ' if x else 'ERR ')+n)
try:
 with P() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);c=b.new_context(viewport=dict(width=360,height=780),service_workers='block');g=c.new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:print('ERR',e))
  g.goto('http://localhost:8144/');g.wait_for_function("!document.getElementById('h-free').disabled");st=lambda:json.loads(g.evaluate('localStorage.warmword1'))
  opts=g.eval_on_selector_all('#tp option','e=>e.map(o=>o.textContent)');ok('topics listed',opts[0]=='Any topic' and 'Food & drink' in opts and len(opts)==len(T)+1);print(opts)
  def run(topic,level,n=8):
    g.click(f'#lv button:nth-child({level+2})');g.select_option('#tp',label=topic);got=[]
    for _ in range(n):
      g.click('#h-free');f=st()['free'];got.append((f['a'],f['l']));g.click('#quit');g.click('#quit');g.click('#eh')
    return got
  for topic,level in(('Food & drink',0),('Animals',2),('Feelings',0),('Sports & pastimes',-1)):
    got=run(topic,level);inT=all(a in T[topic] for a,_ in got);lv=collections.Counter(l for _,l in got)
    ok(f'{topic} level {level}: all in topic',inT);print('  ',[a for a,_ in got],dict(lv))
    if level>=0 and topic!='Feelings':ok('  right level',set(lv)=={level})
  g.select_option('#tp',label='Food & drink');g.click('#lv button:nth-child(2)');g.click('#h-free');print(g.inner_text('#c'));ok('topic shown','Food & drink.' in g.inner_text('#c'))
  t=lambda w:(g.fill('#w',w),g.press('#w','Enter'))
  for w in['tree','kitchen','boat']:t(w)
  for _ in range(4):
    if g.is_enabled('#hint') and 'left' in g.inner_text('#hint'):g.click('#hint')
  print(g.inner_text('#hint'));ok('3 hints max',st()['free']['h']<=3 and ('0 left' in g.inner_text('#hint') or 'letter' in g.inner_text('#hint').lower()))
  g.screenshot(path='tp1.png');g.click('#back');ok('home shows topic','Food & drink' in g.inner_text('#fs'));g.evaluate('scrollTo(0,280)');g.screenshot(path='tp0.png')
  g.select_option('#tp',label='Any topic');g.click('#h-free');ok('changing topic starts a new word unless guessed',st()['free'].get('t') in(0,None))
  ok('no sideways scroll',g.evaluate('document.documentElement.scrollWidth')==360);b.close()
finally:s.kill()
