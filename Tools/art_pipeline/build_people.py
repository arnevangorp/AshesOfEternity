"""Extra villagers for the quests, made from the four villagers of the concept art: the village chief gets his own clothes and beard,
the others are the same people in other colours. Writes Game/assets/characters/npcs/<id>."""
from px import *
import json, colorsys
N=GAME+'/assets/characters/npcs/'
COL=dict(h='cfc6cf',H='a197a8',j='6d6379',s='d9ab9b',S='b58380',r='a94a5b',R='82374b',q='562842',f='dccfc6',F='a99ba2',o='f4cb70',O='b98446',b='92706a',B='68505c',k='3f3346')
COL={a:tuple(int(v[i:i+2],16) for i in(0,2,4)) for a,v in COL.items()}
CHIEF={8:'..........HhHHHhH.......',9:'..........hHhhhHh.......',10:'.........fHhhhhhHf......',11:'.......ffFFhhhhhFFff....',12:'.....ffFfFfHhhhHfFfFff..',13:'...ffFfFfFfjHhHjFfFfFff.',14:'..fFrFfFfrrojHjorfFfFrF.',15:'..rrrRfFrrOorjoOrrFfRrr.',16:'..rrRRrrRRrOooOrRrrRRrq.',17:'..rrRRrRRrrRoOrrRRrRRrq.',18:'..rrRqrRBbbBBBbbBRrqRrq.',19:'..rrRqRqBbbbBbbbBqRqRrq.',20:'..rRRqRqBbbbBbbbBqRqRRq.',21:'..rRRqRqkBbBBBbBkqRqRRq.',22:'..rRqqRqkBbbBbbBkqRqRqq.',23:'..RRqqRqkkkkkkkkkqRqqRq.',24:'..RRqqRqkkkOooOkkqRqqRq.',25:'..RRqqRqBbbBbbBbBqRqqRq.',26:'..RRqqRqBbBBbbBBBqRqqRq.',27:'..RqqRRqBbBBbbBBBqRRqqq.',28:'..RqqRqqBbBBbbBBBqqRqqq.',29:'..qRqRqqBbBBbbBBBqqRqRq.',30:'...RqRqkBbBBbbBBBkqRqR..',31:'....qRkkBbBBbbBBBkkRq_..',32:'...BBBkkBbBBbbBBBkkBBB..',33:'....sss_BbBBbbBBBk_sss..',34:'....sss_BbBBbbBBBk_sss..',35:'....SSS_BbBBbbBBBk_SS_..',36:'...____.BbBBbbBBBk____..',37:'........kBBBBBBBBk___...',38:'..................___...',39:'..................___...'}
def base(src):
    j=json.load(open(N+f'{src}/{src}.json')); w,h=j['frame']; return j,np.array(Image.open(N+f'{src}/{src}.png'))[:h,:w].copy()
def write(new,src,o,split):
    j,_=base(src); w,h=j['frame']; oy=j['foot'][1]-56 if src=='npc_wounded_man' else j['foot'][1]-j['body'][1]; j['id']=new
    def n(d): q=o.copy(); (d and q.__setitem__(slice(1,oy+split),o[:oy+split-1])); return q
    def hd(d,k): a=n(d); q=a.copy(); y=oy+16+d; (k and q.__setitem__(slice(1,y),a[:y-1])); return q
    rows=[[hd(0,0),hd(0,1),hd(1,0),hd(1,0)],[hd(0,0),hd(0,1),hd(0,0),hd(1,0)]]
    os.makedirs(N+new,exist_ok=True); Image.fromarray(np.concatenate([np.concatenate(r,1) for r in rows],0)).save(N+f'{new}/{new}.png'); json.dump(j,open(N+f'{new}/{new}.json','w'),separators=(',',':'))
    open(N+f'{new}/{new}_frames.tres','w').write(open(N+f'{src}/{src}_frames.tres').read().replace(src,new))
def recolour(o,rules,light=.60):
    """rules = (hue from, hue to, lightness above, new hue, saturation, brightness factor), hue in degrees"""
    q=o.copy()
    for y,x in zip(*np.where(o[...,3]>0)):
        h,s,v=colorsys.rgb_to_hsv(*(o[y,x,:3]/255.)); d=h*360
        for a,b,y0,y1,nh,ns,nv in rules:
            if (a<=d<=b if a<b else d>=a or d<=b) and y0<=y<y1 and v<light and not(d<28 and s>.22 and v>.68): q[y,x,:3]=[int(255*c) for c in colorsys.hsv_to_rgb(nh/360,min(1,ns if ns>0 else s),min(1,v*nv))]; break
    return q
if __name__=='__main__':
    j,o=base('npc_wounded_man'); oy=j['foot'][1]-56; L=lab(o[...,:3])[...,0]
    for y in range(oy,oy+11):                    # grey hair
        for x in range(o.shape[1]):
            r,g,b=o[y,x,:3].astype(int)
            if o[y,x,3] and not(r>150 and r-b>25) and not (oy+4<=y and 11<x<15): o[y,x,:3]=COL['h' if L[y,x]>46 else 'H' if L[y,x]>33 else 'j']
    for y,row in CHIEF.items():
        for x,c in enumerate(row):
            if c=='_': o[oy+y,x]=0
            elif c!='.': o[oy+y,x]=(*COL[c],255)
    write('npc_chief','npc_wounded_man',o,41)
    j,o=base('npc_young_woman'); t=j['foot'][1]-53; write('npc_runaway','npc_young_woman',recolour(o,[(270,360,0,t+9,18,.42,1.05),(0,360,t+12,t+48,214,.34,1.12)],.66),39)
    j,o=base('npc_wounded_man'); t=j['foot'][1]-56; write('npc_carpenter','npc_wounded_man',recolour(o,[(270,40,0,t+7,34,.45,1.25),(270,40,t+11,t+40,92,.28,1.05)]),41)
    j,o=base('npc_elder_woman'); t=j['foot'][1]-49; write('npc_grandmother','npc_elder_woman',recolour(o,[(220,300,t+9,t+49,352,.34,1.05)]),38)
    # the smith and the three people in the cells of the keep
    j,o=base('npc_wounded_man'); t=j['foot'][1]-56; write('npc_smith','npc_wounded_man',recolour(o,[(270,40,0,t+7,14,.62,1.15),(270,40,t+11,t+40,24,.42,.80)]),41)
    j,o=base('npc_young_woman'); t=j['foot'][1]-53; write('npc_smith_girl','npc_young_woman',recolour(o,[(270,360,0,t+9,12,.62,1.25),(0,360,t+12,t+48,30,.36,.95)],.66),39)
    j,o=base('npc_old_man'); t=j['foot'][1]-51; write('npc_boatman','npc_old_man',recolour(o,[(200,360,t+9,t+40,206,.42,1.1)]),40)
    j,o=base('npc_young_woman'); t=j['foot'][1]-53; write('npc_weaver','npc_young_woman',recolour(o,[(270,360,0,t+9,40,.35,1.5),(0,360,t+12,t+48,126,.24,1.1)],.66),39)
    j,o=base('npc_old_man'); t=j['foot'][1]-51; write('npc_miller','npc_old_man',recolour(o,[(280,360,t+9,t+40,38,.30,1.1)]),40)
    # the three miners in the gold cave (level 2)
    j,o=base('npc_wounded_man'); t=j['foot'][1]-56; write('npc_miner_a','npc_wounded_man',recolour(o,[(270,40,0,t+7,20,.5,1.0),(270,40,t+11,t+40,36,.55,1.05)]),41)
    j,o=base('npc_old_man'); t=j['foot'][1]-51; write('npc_miner_b','npc_old_man',recolour(o,[(200,360,t+9,t+40,26,.48,.95)]),40)
    j,o=base('npc_young_woman'); t=j['foot'][1]-53; write('npc_miner_c','npc_young_woman',recolour(o,[(270,360,0,t+9,24,.5,.9),(0,360,t+12,t+48,44,.5,1.0)],.66),39)
    # the innkeeper of the village and the old man's wife: a huntress with a grey braid, green cloth
    j,o=base('npc_young_woman'); t=j['foot'][1]-53; write('npc_innkeeper','npc_young_woman',recolour(o,[(270,360,0,t+9,28,.55,1.15),(0,360,t+12,t+48,352,.46,1.05)],.66),39)
    j,o=base('npc_young_woman'); t=j['foot'][1]-53; write('npc_marla','npc_young_woman',recolour(o,[(270,360,0,t+9,265,.10,2.1),(0,360,t+12,t+30,104,.36,1.05),(0,360,t+30,t+48,28,.34,.95)],.72),39)
