"""Builds ../../words.json from the word lists in this folder. Run setup.sh once first.

How closeness works: each word gets a spaCy en_core_web_lg vector (web and subtitle text) joined to a
GloVe vector (news and Wikipedia), then nudged toward its WordNet synonyms, squeezed to 200 numbers
and stored as 4 bits each. The game ranks words by the angle between these vectors.
"""
import json,re,base64,codecs,collections,glob,os,struct,sys
import numpy as np,msgpack
from wordfreq import zipf_frequency as zipf
from lemminflect import getAllInflections
HERE=os.path.dirname(os.path.abspath(__file__));DATA=HERE+'/.data/';OUT=sys.argv[1] if len(sys.argv)>1 else HERE+'/../../words.json'
lines=lambda n:open(f'{HERE}/{n}').read().split()
rot=lambda l:[codecs.decode(x,'rot13') for x in l]
unit=lambda X:X/np.maximum(np.linalg.norm(X,axis=1,keepdims=True),1e-9)

# ---- spaCy vectors, read straight from the package
V=glob.glob(DATA+'lg/**/vocab/vectors',recursive=True)[0];M=np.load(V,mmap_mode='r');ROWS=msgpack.unpack(open(os.path.dirname(V)+'/key2row','rb'),strict_map_key=False)
def key(w):  # spaCy's string hash: MurmurHash64A with seed 1
  d=w.encode();m=0xc6a4a7935bd1e995;K=(1<<64)-1;h=(1^(len(d)*m))&K;n=len(d)//8
  for i in range(n):
    k=struct.unpack_from('<Q',d,i*8)[0];k=k*m&K;k^=k>>47;k=k*m&K;h^=k;h=h*m&K
  if d[n*8:]:h^=int.from_bytes(d[n*8:],'little');h=h*m&K
  h^=h>>47;h=h*m&K;return h^h>>47
LOOKUP=json.load(open(HERE+'/lookup.json'))  # words to look up under another spelling, mostly names
def row(w):
  for x in([LOOKUP[w]] if w in LOOKUP else[w,w.capitalize()]):
    r=int(ROWS.get(key(x),-1))
    if r>=0:return r
  return -1

# ---- word lists
blocked=set(rot(lines('blocked.txt')));levels=[lines(f'secret-{n}.txt') for n in('1-easy','2-medium','3-hard','4-expert')]
names=set(lines('names.txt'))
TOPICS=[];[TOPICS.append([l[3:].strip(),[]]) if l.startswith('## ') else TOPICS[-1][1].append(l.strip()) for l in open(HERE+'/topics.txt') if l.strip() and (l.startswith('## ') or not l.startswith('#'))];rude=rot(lines('rude.txt'));secret=[w for l in levels for w in l]
twice=[w for w,n in collections.Counter(secret).items() if n>1];assert not twice,f'in more than one level: {twice}'
want=set(lines('guesses.txt'))|set(secret)|names|set(rude)
bad=[w for w in want if not re.fullmatch('[a-z]{2,}',w)];assert not bad,f'use plain lowercase letters: {bad}'
bad=sorted(want&blocked);assert not bad,f'{len(bad)} blocked words are in the lists'
lost=sorted(w for w in want if row(w)<0)
if lost:print('no vector, left out:',lost)
W=[w for _,w in sorted(((zipf(w,'en'),w) for w in want if row(w)>=0),reverse=True)];I={w:i for i,w in enumerate(W)}  # commonest first: the game relies on this
levels=[[w for w in l if w in I] for l in levels]

# ---- vectors
def trim(X,k,top):  # remove the average and the k strongest directions, which carry commonness, not meaning
  X=X-X[:top].mean(0);_,_,vt=np.linalg.svd(X[:top],full_matrices=False);return unit(X-(X@vt[:k].T)@vt[:k])
A=trim(unit(np.array([M[row(w)] for w in W],float)),7,10000)
J=json.load(open(DATA+'wink-embeddings-sg-100d/wink-embeddings-sg-100d.json'))['vectors']
has=np.array([w in J for w in W]);G=np.zeros((len(W),100));G[has]=trim(unit(np.array([J[w][:100] for w in W if w in J],float)),1,8000)
X=unit(np.hstack([A,G*.8]))
syn={};sense=collections.defaultdict(list);KIND={'n':'noun','v':'verb','a':'adj','r':'adv'}
for k,v in KIND.items():
  for l in open(f'{DATA}wordnet-db/dict/data.{v}'):
    if l[0]==' ':continue
    t=l.split('|')[0].split();n=int(t[3],16);j=4+2*n
    syn[k,t[0]]=([t[4+2*i].split('(')[0].lower() for i in range(n)],[(t[j+1+4*i],t[j+3+4*i].replace('s','a'),t[j+2+4*i]) for i in range(int(t[j]))])
for k,v in KIND.items():
  for l in open(f'{DATA}wordnet-db/dict/index.{v}'):
    t=l.split()
    if l[0]!=' ' and t[0] in I:sense[t[0]]+=[(k,o) for o in t[-int(t[2]):]]
links=[]
for w,ss in sense.items():
  e={};seen=collections.Counter()
  for k,o in ss:
    seen[k]+=1;g=1/seen[k];ws,pt=syn[k,o]  # a word's first senses are its commonest
    for x in ws:
      if x!=w and x in I:e[x]=max(e.get(x,0),g)
    for p,pk,po in pt:
      if p in('@','~','&'):
        for x in syn[pk,po][0]:
          if x!=w and x in I:e[x]=max(e.get(x,0),g*.3)
  if e:links.append((I[w],np.array([I[x] for x in e]),np.array(list(e.values()))))
Y=X.copy()
for _ in range(10):
  for i,js,g in links:g=g*.6/max(1,g.sum());Y[i]=(X[i]+g@Y[js])/(1+g.sum())
Y=unit(Y);_,_,vt=np.linalg.svd(Y[:12000],full_matrices=False);Y=unit(Y@vt[:200].T)
Z=np.clip(np.round(Y/(Y.std(1,keepdims=True)*.36)),-7,7).astype(int)
packed=((Z[:,::2]+8)|((Z[:,1::2]+8)<<4)).astype(np.uint8).tobytes()

# ---- other forms ("mice" -> "mouse") that the game's own ending rules don't catch
DICT=set(json.load(open(DATA+'an-array-of-english-words/index.json')))
RULES=(('ies','y'),('ves','f'),('ves','fe'),('es',''),('s',''),('ied','y'),('ed',''),('ed','e'),('ing',''),('ing','e'),('er',''),('er','e'),('est',''),('est','e'))
def rule(w):
  o=[w[:-len(s)]+r for s,r in RULES if w.endswith(s)]+[w[:-len(s)-1] for s in('ed','ing') if w.endswith(s) and len(w)>len(s)+2 and w[-len(s)-1]==w[-len(s)-2]]
  return next((x for x in o if x in I),None)
forms={}
for w in W:
  for t in getAllInflections(w).values():
    for f in t:
      if f not in I and f in DICT and f not in blocked and zipf(f,'en')>1.5 and rule(f)!=w:forms.setdefault(f,w)

at=lambda l:' '.join(str(I[w]) for w in l if w in I)
json.dump([dict(words=' '.join(W)),dict(forms=' '.join(f'{a}:{I[b]}' for a,b in forms.items())),dict(levels=[' '.join(l) for l in levels]),dict(topics=[[n,' '.join(w for w in ws if w in I)] for n,ws in TOPICS]),
  dict(caps=at(sorted(names))),dict(hide=at(rude)),dict(vectors=base64.b64encode(packed).decode())],open(OUT,'w'),separators=(',',':'),indent=0)
print(f'{len(W)} words, {len(forms)} other forms, secret words by level {[len(l) for l in levels]}, {os.path.getsize(OUT)} bytes')

# ---- score against human ratings (1 is perfect). As shipped: WordSim about 0.78, SimLex about 0.53
import gensim;T=os.path.dirname(gensim.__file__)+'/test/test_data/';U=unit(Z.astype(float))
def ranks(x):_,v,c=np.unique(np.array(x),return_inverse=True,return_counts=True);e=np.cumsum(c);return(e-(c-1)/2)[v]
for n in('wordsim353.tsv','simlex999.txt'):
  p=[l.lower().split('\t') for l in open(T+n) if l[0]!='#'];q=[(U[I[a]]@U[I[b]],float(s)) for a,b,s in(x[:3] for x in p if len(x)>2) if a in I and b in I and re.match(r'[\d.]+$',s.strip())]
  print(n,round(np.corrcoef(ranks([x[0] for x in q]),ranks([x[1] for x in q]))[0,1],3),f'({len(q)} pairs)')
