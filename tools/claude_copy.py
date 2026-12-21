"""Makes the copy of the game that runs as a Claude artifact: python3 tools/claude_copy.py out.html
That copy loads its font from Google and has no manifest, icons or update checker."""
import os,re,sys
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../index.html')).read()
ABOUT="Warm Word is a word guessing game about meaning, not spelling. You type words and each one is ranked by how close it is to a secret word, with rank 1 the answer. Guesses land on a bright cobalt, green, yellow, orange and red target around a little face. Has a word of the day, endless play at four levels, hints, points, stats, guessing tips, a spray bottle that makes hints free, and links to challenge a friend. Similar to CloseWord, Contexto and Semantle."
assert len(ABOUT)<600
def R(a,b):
  global s
  assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b)
R(',viewport-fit=cover','')
i=s.index('<meta name="description"');j=s.index('<style>',i)
s=s[:i]+f'<meta name="claude:search" content="{ABOUT}">\n<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800&display=swap" rel="stylesheet">\n'+s[j:]
s,n=re.subn(r'@font-face\{[^}]*\}\n','',s);assert n==1
R('<div id="upd"><button id="ok">Got it</button><button id="chk">Check for updates</button><button id="snd" aria-pressed="true">Sound on</button></div><p id="ver" role="status"></p><p id="sndi"></p>','<div id="upd"><button id="ok">Got it</button><button id="snd" aria-pressed="true">Sound on</button></div>')
i=s.index('<div id="new-v"');s=s[:i]+s[s.index('\n',i)+1:]
i=s.index('start();\n// Updates');j=s.index('\n}\n</script>',i)
s=s[:i]+'const hot=window.claude?.hot;hot?.snapshot?.(()=>({S,view}));hot?.ready?hot.ready(start):start(hot?.data);'+s[j:]
open(sys.argv[1],'w').write(s)
