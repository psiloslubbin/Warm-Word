"""Drafts topics.txt from WordNet's topic labels, then drops words that sit far from the rest of their topic
in the game's own closeness. The draft was checked by eye; edit topics.txt by hand after that."""
import sys,json,base64,collections,numpy as np,os
H=os.path.dirname(os.path.abspath(__file__));D=H+'/.data/wordnet-db/dict/'
TOP=[('Food & drink',{13}),('Animals',{5}),('Nature & weather',{20,17,19}),('Body',{8}),('People & jobs',{18}),('Feelings',{12}),
 ('Places & buildings',{15,6}),('Everyday things',{6}),('Travel & transport',{6}),('Sports & pastimes',{4,11})]
# topics that share a WordNet label are split by these examples: a word goes with whichever group it sits nearer
SEED={'Places & buildings':'kitchen hotel museum prison garage attic castle stadium church school airport bridge tower restaurant library farm island city street hospital office bedroom basement factory market'.split(),
 'Everyday things':'umbrella ladder hammer camera basket coat window toy broom bucket pencil necklace rope sock cup spoon chair lamp bottle key shoe scissors phone blanket'.split(),
 'Travel & transport':'car truck bus train airplane boat ship bicycle motorcycle taxi helicopter subway ferry yacht canoe tractor ambulance rocket jeep sailboat scooter locomotive van'.split(),
 'Sports & pastimes':'baseball soccer tennis golf hockey boxing wrestling skiing surfing fishing camping hunting chess ballet dance painting knitting gardening cooking marathon picnic swimming hiking poker'.split()}
lex={};idx={}
for k,v in(('n','noun'),('v','verb'),('a','adj')):
  for l in open(D+'data.'+v):
    if l[0]!=' ':lex[k,l[:8]]=int(l.split()[1])
  for l in open(D+'index.'+v):
    if l[0]!=' ':t=l.split();idx.setdefault(t[0],{})[k]=[lex[k,x] for x in t[-int(t[2]):]]
d={k:v for x in json.load(open(H+'/../../words.json')) for k,v in x.items()};W=d['words'].split();N=len(W);I={w:i for i,w in enumerate(W)}
r=np.frombuffer(base64.b64decode(d['vectors']),np.uint8).reshape(N,100).astype(int);Z=np.empty((N,200),np.float32);Z[:,::2]=(r&15)-8;Z[:,1::2]=(r>>4)-8;Z/=np.linalg.norm(Z,axis=1,keepdims=True)
sec=[w for l in d['levels'] for w in l.split()];lev={w:i for i,l in enumerate(d['levels']) for w in l.split()}
def guess(w):
  f=idx.get(w,{});n,v,a=(f.get(k,[]) for k in'nva')
  if n and (len(n)>=len(v) and len(n)>=len(a) or f['n'][0] in(5,6,8,13,17,20)):
    out=[t for t,s in TOP if s not in('VERB','ADJ') and f['n'][0] in s]
    if 13 in n[:2] and 'Food & drink' not in out:out.append('Food & drink')   # fruit and vegetables are filed as plants first
    return out
  if v and len(v)>=len(a):return['Actions']
  return['Describing words'] if a else[]
mem=collections.defaultdict(list)
for w in sec:
  for t in guess(w):mem[t].append(w)
cen=lambda ws:(lambda c:c/np.linalg.norm(c))(Z[[I[w] for w in ws if w in I]].mean(0))
S={t:cen(ws) for t,ws in SEED.items()}
pick=lambda w,a,b:(Z[I[w]]@S[a])>(Z[I[w]]@S[b])
near=lambda w,ts:max(ts,key=lambda t:Z[I[w]]@S[t])
A3=['Places & buildings','Everyday things','Travel & transport']
for t in A3:mem[t]=[w for w in mem[t] if (t=='Places & buildings' and idx[w]['n'][0]==15) or (idx[w]['n'][0]==6 and near(w,A3)==t)]
sp=S['Sports & pastimes'];mem['Sports & pastimes']=[w for w in mem['Sports & pastimes'] if Z[I[w]]@sp>.2]
# words that were checked by eye and don't belong
NOT={k:set(v.split()) for k,v in {
 'Food & drink':'diet fiber rose vintage bird emperor farce wedge steamer iceberg duff mixer cooler mixture edible sinker mulligan broiler bootleg perishable concoction dietary nutrition potion sustenance morsel',
 'Animals':'beef egg queen mankind young virus humankind giant horseback algae bacteria beak claw parasite pathogen plumage seaweed carapace carcass drone ephemeral kelp microbe probiotic snout fowl',
 'Nature & weather':'bank chip deposit exchange leak upgrade electricity blade foam radiation ribbon voltage downhill climber discard electron embryo hammock landfill napa neutron polarization pulp tung ultraviolet aftermath binary diffraction impetus leverage necrosis neutrino opacity ovary photon serendipity spectrum upshot aerosol belvedere quagmire cataclysm moonshine root',
 'Body':'valve vessel chassis haircut lid pathway serum socket chromosome corpse gene hairstyle leaflet nucleus plaque spindle cadaver canine cistern girdle graft lifeblood tunic suture abdominal',
 'People & jobs':'calculator tiger whale carrier adapter barker browser coaster printer rover sawyer scanner voucher sonny ordinary soul badger canary cardinal mutation reincarnation scorpion torpedo wasp weasel washer shocker sue throwback spinner abomination embodiment mannequin planter affluent berserk bourbon chameleon eclectic egalitarian heron insolvent juggernaut nondescript panacea polemic primate vermin omnivore thruster trawler placeholder zany convalescent provincial subversive transient menial blocker sender grader decoy',
 'Feelings':'alarm torture surrender relish shudder buoyancy phlegm propensity penchant letdown throes misogyny ego',
 'Places & buildings':'gather map fence cozy empty royal tidy computer console internet footage satellite sculpture seat surface structure tank barrier brick engine bed spot addition apex backdrop bomb cooler desktop edge empire furniture midst orbit pixel radar slab tile webcam circuit generator grill gunpoint hookup latitude mosaic mural phoenix turbine woodwork alternator cache cathode commune itinerary kitsch limerick loudspeaker mainframe manifold stratum workstation zenith fresco diorama incubator',
 'Everyday things':'cake derby fake holder load loop portfolio round slide turtle airline metallic obstruction shipment warmer waterproof wicket stripe pickup vaccine contraband effigy forgery freight ingredient innovation membrane payload rib schematic snippet standby starboard stitch sketch tabletop flaps floppy grapple hurdle airframe bootstrap bulkhead bulwark capillary clench closeup commodity conduit diaphragm festoon fieldwork glyph handiwork headshot iconography motif monochrome patina pique placebo scuttle shard shim thwart dreadnought flotilla',
 'Travel & transport':'android brake derby equipment footage gear guitar laser launch load robot satellite surface armor artillery bomb cannon cope diagram dock elevator firearm frontal gauge heater machine missile pike pump radar rifle shipment soundtrack weapon acoustic amphibian blower capsule contraband ditch freight generator grenade heroin hoist payload plow saloon schematic scuba shrapnel slug standby starboard throttle treadmill tuba turbine airframe alternator anaesthetic ballast cantilever clog diode dynamo flamethrower flotsam girder loudspeaker manifold mortar periscope polygraph pylon replica sabre snorkel trident warhead trestle',
 'Sports & pastimes':'career fight slam brawl lottery nightlife frolic practice'}.items()}
C={t:cen(ws) for t,ws in mem.items()};names=list(C);M=np.array([C[t] for t in names])
out=collections.defaultdict(list);drop=collections.defaultdict(list)
for t,ws in mem.items():
  for w in ws:
    s_=M@Z[I[w]];(out if (s_>s_[names.index(t)]).sum()<=2 and w not in NOT.get(t,()) else drop)[t].append(w)
# overlap only where it makes sense: fruit and vegetables stay in Food, not Nature
out['Nature & weather']=[w for w in out['Nature & weather'] if w not in out['Food & drink']]
if __name__=='__main__' and 'write' in sys.argv:
 with open(H+'/topics.txt','w') as f:
   f.write('# Topics for Endless. A heading, then its secret words. A word can be in more than one topic.\n')
   for t,_ in TOP:f.write(f'\n## {t}\n'+'\n'.join(sorted(out[t],key=lambda w:(lev[w],w)))+'\n')
for t,_ in TOP:
  k=collections.Counter(lev[w] for w in out[t]);print(f'\n=== {t}',[k[i] for i in range(4)])
  for i in range(4):print(i,' '.join(sorted(w for w in out[t] if lev[w]==i)))
