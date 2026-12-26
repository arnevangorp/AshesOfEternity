"""Level 1, The Village: builds tiles, props, houses and the Godot scenes from the pixel kit.
Layout after ConceptArt/level_1_village.png (positions are pixels of that picture, S turns them into game pixels); all art is drawn by the kit.
Running this overwrites scenes/world/level_1.tscn, scenes/props/village and scenes/world/houses."""
import os, sys, json, base64, struct, warnings; warnings.filterwarnings('ignore')
from rooms import *; import terrain as TR, town_kit as TK; from village_homes import *
GAME=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game')); AS='assets/environment/village'; OUT=f'{GAME}/{AS}'; PR=f'{GAME}/scenes/props/village'; HO=f'{GAME}/scenes/world/houses'
for d in(OUT,PR,HO): os.makedirs(d,exist_ok=True)
S=1.9; TW,TH=127,68; T=32; PX,PY=TW*T,TH*T; q=rnd(11); G=lambda x,y:(int(round(x*S/2))*2,int(round(y*S/2))*2)
# The village grew (26 Dec 2026): 28 tiles wider and 12 higher. Old places keep their numbers and move with E(): the west and the south stay in the west, everything at and behind the river moves east.
DX,DY=28*32/1.9,12*32/1.9
def E(x,y,far=None): e=(x>=1105 or (x>=868 and y<535) or (x>=1000 and y<575) or (x>=796 and y<345)) if far is None else far; return x+(DX if e else 0),y+DY
EE=lambda p,far=None:[E(*a,far) for a in p]
# ------------------------------------------------------------------ the plan, in reference pixels
def smooth(p,n=10):
    r=[p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(r)-2):
        a,b,c,d=[np.array(v,float) for v in r[i-1:i+3]]
        for k in range(n): t=k/n; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(np.array(p[-1],float)); return np.array(o)
WR,HR=1700+472,960+202
new=lambda:np.zeros((HR,WR),np.uint8)
def stroke(m,p,w): cv2.polylines(m,[smooth(p).round().astype(np.int32)],False,1,int(w))
def poly(m,p): cv2.fillPoly(m,[np.array(p,np.int32)],1)
def ell(m,x,y,a,b): cv2.ellipse(m,(int(x),int(y)),(a,b),0,0,360,1,-1)
MAIN=[(195,838),(200,775),(212,722),(272,668),(335,606),(400,566),(470,545),(560,528),(680,520)]; TO_CAMP=[(1030,480),(1105,480),(1180,476),(1225,430),(1290,388),(1360,345)]; TO_GATE=[(1430,300),(1492,268),(1532,222),(1524,182),(1548,140),(1558,112),(1558,70)]
MAIN=EE(MAIN,False); TO_CAMP=EE(TO_CAMP,True); TO_GATE=EE(TO_GATE,True)+[(1558+DX,190),(1550+DX,120),(1556+DX,40)]
LANES=[([(590,430),(584,372),(556,326),(532,290)],34),([(456,494),(458,540)],34),([(862,610),(950,610)],34),([(292,436),(296,480),(322,520),(372,560)],34),([(690,430),(690,384)],40),([(836,500),(858,560),(862,620),(858,684)],34),([(772,692),(858,694),(960,704),(1040,724),(1010,762),(940,782),(898,792)],34)]
LANES=[(EE(p,False),w) for p,w in LANES[:4]+LANES[5:]+LANES[4:5]]
CAVE=[(150,528),(116,462),(128,408),(160,356),(182,300),(232,262),(272,216),(226,186)]; LEFT=[(150,528),(235,544),(330,566),(395,566)]; EAST=[(1262,410),(1340,418),(1430,428),(1500,462),(1430,512),(1345,566),(1322,596),(1350,650),(1475,692),(1558,760),(1500,828),(1384,872)]
CAVE=EE(CAVE,False); LEFT=EE(LEFT,False); EAST=EE(EAST,True)
FALLS=[(822,176,40),(1184,606,36),(1246,782,30)]
FALLS=[(*E(x,y,True),h) for x,y,h in FALLS]+[(1168,92,34)]
RIVER=[(700,-60),(738,40),(784,110),(822,150),(822,226),(848,280),(930,332),(1012,386),(1076,430),(1104,478),(1130,540),(1184,580),(1184,656),(1222,710),(1246,752),(1246,826),(1236,900),(1190,955)]
RIVER=[(1126,-60),(1146,30),(1168,96),(1166,150)]+EE(RIVER[1:],True)
# the new streets: upper street, lanes down to the market, market square, south street
LANES+=[([(392,392),(470,384),(600,380),(740,380),(880,384),(1040,388),(1100,412)],46),([(420,390),(392,440),(386,520),(378,600),(376,680),(388,760)],34),([(532,492),(538,440),(548,384)],34),([(872,384),(906,440),(930,520),(930,600),(926,700)],38),([(1100,412),(1120,450),(1118,486)],30),([(1009,650),(1009,700)],34),([(1172,650),(1172,700)],34),([(1322,650),(1322,700)],34),([(1000,508),(966,520),(930,516)],28),
 ([(1236,790),(1240,860),(1236,930)],40),([(1040,926),(1110,944),(1190,950),(1300,952),(1430,950),(1500,944)],38),([(1440,950),(1466,980),(1476,1016)],28)]
HOUSES=dict(house_long=house_front(98,3,.5,(.17,.83),(.1,.26,16,34,'wood'),.8),house_small=house_front(74,2,.34,(.76,),None,None),house_blue=house_front(86,1,.66,(.26,),(.06,.3,10,32,'cloth'),.76),house_awning=house_front(76,4,.4,(.8,),(.55,.78,8,28,'cloth'),.15,awning=True),house_gable=house_gable(66,5),house_cottage=house_gable(60,6,False,True,False))
HOUSES.update({k:f() for k,f in TK.HOUSES2.items()}); SN=S/2
def door_at(n): o=HOUSES[n]; y=np.where((o[...,3]>0).any(1))[0][-1]; x=np.where(o[y,:,3]>0)[0]; return ((x[0]+x[-1]+1)/2-o.shape[1]/2)/SN
HOMES_AT=[(n,*E(x,y,False),l,r_,t) for n,x,y,l,r_,t in OLD_HOMES]+[(n,x+door_at(n),y,l,r_,t) for n,x,y,l,r_,t in NEW_HOMES]
path=new()
for p,w in[(MAIN,54),(TO_CAMP,52),(TO_GATE,52),(CAVE[:3],32),(CAVE[5:],34),(LEFT,32),(EAST[2:],34)]+LANES: stroke(path,p,w)
ell(path,195,1038,104,42); ell(path,1450+DX,854,62,26); ell(path,898,994,44,24); ell(path,772,894,54,18); ell(path,960,910,60,20); ell(path,1150,744,176,76); ell(path,576,384,84,28); ell(path,1040,388,62,24)
poly(path,[(480,722),(500,654),(540,626),(640,606),(760,606),(860,622),(930,660),(1010,672),(1180,664),(1340,652),(1431,654),(1521,660),(1521,704),(1400,716),(1330,760),(1250,804),(1120,816),(1010,804),(930,772),(810,756),(690,762),(560,758),(470,762)]); poly(path,EE([(1010,272),(1080,250),(1200,240),(1330,240),(1450,250),(1500,275),(1450,330),(1350,358),(1290,352),(1220,336),(1060,312)],True))
for n,x,y,l,*_ in HOMES_AT:                    # from every front door straight down to the street
    col=np.where(path[int(y)+4:int(y)+130,int(x)]>0)[0]; assert len(col),('no street in front of',l); poly(path,[(x-19,y-14),(x+19,y-14),(x+19,y+4+col[0]+14),(x-19,y+4+col[0]+14)])
water=new(); stroke(water,RIVER,70); ell(water,1150+DX,1147,110,26); soil=new(); poly(soil,[(404,802),(676,802),(676,924),(404,924)]); poly(soil,[(168,654),(260,654),(260,704),(168,704)]); poly(soil,[(1128,984),(1284,984),(1284,1036),(1128,1036)])
op=new()
for p,w in((MAIN,124),(TO_GATE,120),(EAST,96),(CAVE,70),(LEFT,80)): stroke(op,p,w)
for p in(EE([(34,742),(130,726),(270,742),(352,772),(330,868),(200,892),(70,884),(36,820)],False),[(130,594),(196,532),(200,488),(330,470),(352,380),(362,300),(440,262),(640,250),(860,254),(1070,254),(1200,280),(1307,380),(1307,470),(1397,520),(1487,610),(1531,642),(1531,722),(1581,782),(1621,892),(1607,985),(1530,1056),(1340,1074),(1120,1062),(1050,1000),(960,1018),(840,1020),(700,1000),(600,982),(420,970),(366,908),(372,842),(300,772),(170,762),(104,672)],EE([(1150,436),(1150,520),(1230,470),(1400,400),(1520,350),(1620,296),(1624,170),(1660,128),(1440,120),(1450,214),(1300,214),(1080,196),(930,206),(900,268),(1010,344),(1120,400)],True),EE([(1404,112),(1654,112),(1654,236),(1590,262),(1470,250),(1432,206)],True),EE([(1346,560),(1420,540),(1560,548),(1572,670),(1490,700),(1350,672)],True)): poly(op,p)
ell(op,228,398,66,40); ell(op,1390+DX,1070,56,34); ell(op,898,992,74,40)
wet=cv2.dilate(water,np.ones((23,23),np.uint8)); woods=1-(op|wet); woods[:112+202,1528+472:1592+472]=0; woods[:,:12]=1; woods[:,1655+472:]=1; woods[925+202:]=1; woods&=1-cv2.dilate(water,np.ones((9,9),np.uint8))
# corners of the tile grid; everything after this looks at the real tiles, not at the drawing
at=lambda m:np.array([[m[min(HR-1,int(j*T/S)),min(WR-1,int(i*T/S))] for i in range(TW+1)] for j in range(TH+1)],bool)
V_=dict(path=at(path),water=at(water),soil=at(soil),woods=at(woods)); V_['path']&=~V_['water']; k8=np.array([[1,1,1],[1,0,1],[1,1,1]])
for _ in range(2): nb=ndi.convolve(V_['woods'].astype(int),k8,mode='nearest'); V_['woods']&=nb>3
W,Hh=PX//2,PY//2; full=lambda v:cv2.resize(cv2.copyMakeBorder(v.astype(np.float32),0,0,0,0,cv2.BORDER_REPLICATE),None,fx=16,fy=16,interpolation=cv2.INTER_LINEAR)[8:8+Hh,8:8+W]>.5
path,water,soil,woods=[full(V_[k]) for k in('path','water','soil','woods')]; op=~woods&~water; grassy=op&~path&~soil; SN=S/2                # masks in big pixels
# ------------------------------------------------------------------ pictures
IMG={}
def reg(name,o,trim=True):
    if trim:
        ys=np.where((o[...,3]>0).any(1))[0]; o=o[ys[0]:ys[-1]+1]; xs=np.where((o[...,3]>0).any(0))[0]; a=min(xs[0],o.shape[1]-1-xs[-1]); o=o[:,a:o.shape[1]-a] if a else o
    if o.shape[1]%2: o=np.pad(o,((0,0),(0,1),(0,0)))
    if name not in IMG: IMG[name]=o; Image.fromarray(o).save(f'{OUT}/{name}.png')
    return name
def sheet(name,frames): o=np.concatenate(frames,1); IMG[name]=o; Image.fromarray(o).save(f'{OUT}/{name}.png'); return name
def fence_v(n=3):
    o=cv(8,n*17+20)
    for i in range(n): rect(o,3,i*17+8,5,(i+1)*17+8,WOOD[3]); rect(o,5,i*17+8,6,(i+1)*17+8,WOOD[1])
    for i in range(n+1): beam(o,2,i*17,i*17+19)
    return outline(o)
def sprout(): o=cv(11,10); [rect(o,x,9-h,x+1,9,LEAF[3]) for x,h in((2,4),(5,7),(8,5))]; [dot(o,x,y,LEAF[4]) for x,y in((1,5),(5,2),(9,4))]; dot(o,4,4,LEAF[2]); return outline(o)
def trellis():
    o=cv(56,40); [beam(o,x,0,40,3) for x in(0,26,53)]; rail(o,0,3,55,3); rail(o,0,18,55,18); r=rnd(3)
    for _ in range(150): x,y=r.randint(2,52),r.randint(6,36); k=r.randint(1,4); rect(o,x,y,x+3,y+2,LEAF[k]); dot(o,x,y,LEAF[min(4,k+1)])
    for _ in range(16): x,y=r.randint(4,50),r.randint(9,33); rect(o,x,y,x+3,y+3,FIRE[1]); dot(o,x,y,FIRE[3]); dot(o,x+2,y+2,FIRE[0])
    return outline(o)
def falls_frames(w,h,seed,N=6):
    """water dropping over a ledge, as a loop: rounded lip, strands that run down, foam and rings"""
    r=rnd(seed); n=w; tone=np.repeat(r.randint(0,10,n//2+2),2)[:n]; end=np.repeat(r.randint(0,5,n//3+2),3)[:n]; ph=r.randint(0,12,n); blobs=[(r.normal(n/2,n*.30),r.normal(2,3.4),r.uniform(1.4,3.6),r.randint(N)) for _ in range(95)]; o_=[]
    for f in range(N):
        o=cv(w,h+34); y0=7
        for i in range(-6,0): rect(o,0,y0+i,w,y0+i+1,WATER[3 if i<-3 else 4]); [dot(o,x,y0+i,WATER[4 if i<-3 else 5]) for x in range((i*7+f*2)%7,w,7)]
        for j in range(n):
            t=tone[j]; base=2 if t<2 else 3 if t<6 else 4
            for y in range(h+3-end[j]): k=5 if y<3 else base; k=min(5,k+1) if y>=3 and (y-f*2+ph[j//2])%12<4 else k; k=max(1,k-1) if y>=3 and (y-f*2+ph[j//2]+6)%12==0 else k; dot(o,j,y0+y,WATER[k])
            if t==0 and 6<j<n-6 and j%2==0: rect(o,j,y0+8,j+1,y0+h-4,ROCK[1])
        rk=rock(13,16,seed+1,False); paste(o,rk,int(n*.5)-6,y0-7 if y0>7 else 0); rect(o,int(n*.5)-7,y0+8,int(n*.5)+7,y0+11,WATER[4])
        for x,y,R,p in blobs:
            R=R*(1+.25*math.sin((f+p)/N*6.283)); x+=math.sin((f+p*2)/N*6.283)*1.2
            for yy_ in range(int(-R),int(R)+1):
                for xx_ in range(int(-R*1.4),int(R*1.4)+1):
                    if math.hypot(xx_/1.4,yy_)<=R: dot(o,x+xx_,y0+h+y+yy_,WATER[5 if yy_<R*.3 else 4])
        for q_ in range(3):
            g=(q_+f/N); ry=y0+h+8+g*5; rx=n*.32+g*4
            for t in np.arange(.15,math.pi-.15,.03):
                if int(t*14+q_)%5: dot(o,n/2+math.cos(t)*rx,ry+math.sin(t)*3,WATER[4 if g<2 else 3])
        o_.append(o)
    return o_
TR.build(OUT)
def door_x(o_name):        # middle of the stone step under the door = middle of the lowest row
    o=IMG[o_name]; x=np.where(o[-1,:,3]>0)[0]; return (x[0]+x[-1]+1)/2-o.shape[1]/2
for k,o in HOUSES.items(): reg(k,o)
MI=mill(); reg('mill',MI); DOOR={k:door_x(k) for k in HOUSES}; DOOR['mill']=0.0
[reg(k,f()) for k,f in TK.THINGS.items()]
SA=[mill_sails(a) for a in range(0,90,15)]; m_=max(x.shape[0] for x in SA); sheet('mill_sails',[x[:m_,:m_] for x in SA])
bk,fr=bridge(140); [t.__setitem__((y,slice(x,x+3)),np.concatenate([(t[y,x,:3]*.85).astype(np.uint8),[255]])) for t in(bk,) for x,y in zip(rnd(4).randint(3,136,200),rnd(5).randint(18,44,200))]; reg('bridge_deck',bk,False); reg('bridge_rail',fr,False)
for i,(x,y,h) in enumerate(FALLS): sheet(f'falls_{i+1}',falls_frames(64,int(h*SN),i+3))
ch=chest(); op_=np.pad(ch,((8,0),(0,0),(0,0))); lid=op_[8:18].copy(); op_[8:18]=0; op_[2:12]=lid; op_[2:12,:,:3]=(op_[2:12,:,:3]*.8).astype(np.uint8); rect(op_,2,12,24,18,H('3b2a55')); rect(op_,4,16,22,18,THATCH[3]); sheet('chest',[np.pad(ch,((8,0),(0,0),(0,0))),op_])
g0,g1=gate(),gate(True); sheet('gate',[g0,g1])
for n,o in dict(well=well(),sign=sign(),laundry=laundry(),woodpile=woodpile(),woodpile_small=woodpile(5),crate=crate(),barrel=barrel(),hay=hay(),hay_small=hay(.75),cart=cart(),shed=shed(),sheep=sheep(),trellis=trellis(),scarecrow=scarecrow(),fence=fence(3,0,1),fence_short=fence(2,0,4),fence_side=fence_v(3),fence_side_long=fence_v(5),campfire=campfire(),log=loglogs(1,2,34),logs=loglogs(3,3),logs_big=loglogs(3,4),stump=stump(),ruin_arch=ruin(0),ruin_pillar=ruin(1),ruin_blocks=ruin(2),cave=cave(),palisade_a=palisade(8,1),palisade_b=palisade(8,2),tent=tent(),banner=banner(),bench=bench(),barricade_a=barricade(2),barricade_b=barricade(3),
 rock_a=rock(46,36,1),rock_big=rock(80,66,3),rock_small=rock(30,22,5),rock_tall=rock(40,58,6),rock_b=rock(54,40,8),rock_huge=rock(64,78,9),rock_c=rock(38,50,12),rock_d=rock(44,56,14),pine_1=pine(92,1),pine_2=pine(104,2),pine_3=pine(84,3),pine_4=pine(112,4),pine_5=pine(98,8),pine_s1=pine(56,5),pine_s2=pine(48,6),pine_s3=pine(64,7),leaf_1=leaf(104,1),leaf_2=leaf(96,2),leaf_3=leaf(112,4),leaf_4=leaf(100,6),lilac_1=bush_lilac(0),lilac_2=bush_lilac(1),lilac_3=bush_lilac(2),bush_1=bush(0,34,24),bush_2=bush(1,38,26),bush_3=bush(2,42,28),reeds_1=reeds(0),reeds_2=reeds(1),cabbage=cabbage(),carrot=carrot(),sprout=sprout()).items(): reg(n,o)
for i in range(4): reg(f'flowers_{i+1}',flowers(i))
reg('flowers_5',flowers(9,LILAC[3])); reg('flowers_6',flowers(12,THATCH[4])); [reg(f'pebble_{i+1}',pebble(i)) for i in range(6)]
# ------------------------------------------------------------------ scene writer
class Scene:
    def __init__(s): s.ext=[]; s.sub=[]; s.nodes=[]
    def e(s,t,p):
        for i,(a,b) in enumerate(s.ext):
            if b==p: return f'ExtResource("{i+1}")'
        s.ext.append((t,p)); return f'ExtResource("{len(s.ext)}")'
    def r(s,t,**k):
        for i,x in enumerate(s.sub):
            if x==(t,k): return f'SubResource("s{i+1}")'
        s.sub.append((t,k)); return f'SubResource("s{len(s.sub)}")'
    def n(s,name,type=None,parent='.',inst=None,**k): s.nodes.append(f'[node name="{name}"'+(f' type="{type}"' if type else '')+(f' parent="{parent}"' if parent else '')+(f' instance={inst}' if inst else '')+']\n'+''.join(f'{a} = {b}\n' for a,b in k.items()))
    def save(s,p):
        o=f'[gd_scene load_steps={len(s.ext)+len(s.sub)+1} format=4]\n\n'+''.join(f'[ext_resource type="{t}" path="{q}" id="{i+1}"]\n' for i,(t,q) in enumerate(s.ext))+'\n'
        for i,(t,k) in enumerate(s.sub): o+=f'[sub_resource type="{t}" id="s{i+1}"]\n'+''.join(f'{a} = {b}\n' for a,b in k.items())+'\n'
        open(f'{GAME}/{p}','w').write(o+'\n'.join(s.nodes))
Ve=lambda a,b:f'Vector2({a:g}, {b:g})'; X2='Vector2(2, 2)'; A='res://'+AS+'/'; TX='Texture2D'; PS='PackedScene'; SC='Script'; J=json.dumps
# solid part of a prop: share of the width, depth and lift in big pixels; shadow kind; fades when you stand behind it
SPEC=dict(house_long=(.76,30,9,'house',1),house_small=(.74,30,9,'house',1),house_blue=(.75,30,9,'house',1),house_awning=(.80,30,9,'house',1),house_gable=(.64,30,9,'house',1),house_cottage=(.62,30,9,'house',1),mill=(.92,34,2,'house',1),well=(.80,18,3,'round',0),sign=(.2,4,0,'round',0),laundry=(.94,4,0,'round',0),woodpile=(.9,10,1,'round',0),woodpile_small=(.9,10,1,'round',0),crate=(.9,8,1,'round',0),barrel=(.9,7,1,'round',0),hay=(.86,14,1,'round',0),hay_small=(.86,10,1,'round',0),cart=(.62,18,4,'round',0),shed=(.92,24,6,'house',0),sheep=(.7,7,1,'round',0),trellis=(.96,6,1,'round',0),scarecrow=(.25,4,0,'round',0),fence=(1,5,2,'round',0),fence_short=(1,5,2,'round',0),fence_side=(.7,60,2,'',0),fence_side_long=(.7,94,2,'',0),campfire=(.8,12,2,'',0),log=(.8,12,3,'round',0),logs=(.86,20,4,'round',0),logs_big=(.86,20,4,'round',0),stump=(.9,8,1,'round',0),ruin_arch=None,ruin_pillar=(.9,9,1,'round',0),ruin_blocks=(.9,12,1,'round',0),cave=None,palisade_a=(1,6,1,'round',0),palisade_b=(1,6,1,'round',0),tent=None,banner=(.12,4,0,'round',0),bench=(.9,8,1,'round',0),barricade_a=(.9,12,2,'round',0),barricade_b=(.9,12,2,'round',0),rock_a=(.88,16,1,'round',0),rock_big=(.9,30,1,'round',0),rock_small=(.88,10,1,'round',0),rock_tall=(.88,18,1,'round',0),rock_b=(.9,18,1,'round',0),rock_huge=(.9,32,1,'round',0),rock_c=(.88,18,1,'round',0),rock_d=(.88,20,1,'round',0))
for i in(1,2,3,4,5): SPEC[f'pine_{i}']=(.14,6,1,'round',1)
for i in(1,2,3): SPEC[f'pine_s{i}']=(.2,5,1,'round',0)
for i in(1,2,3,4): SPEC[f'leaf_{i}']=(.12,6,1,'round',1)
for k in(*TK.HOUSES2,'house_wanderer_lit'): SPEC[k]=(.64 if k in('house_nonna','house_barn','house_south') else .66 if k=='chapel' else .76,30,9,'house',1)
SPEC.update(stall_glass=(.96,16,2,'round',0),stall_food=(.96,16,2,'round',0),stall_moth=(.96,16,2,'round',0),anvil=(.7,8,1,'round',0),cookpot=(.8,10,1,'round',0),hive=(.8,7,1,'round',0),grave_1=(.8,6,3,'',0),grave_2=(.8,6,3,'',0),grave_3=(.8,6,3,'',0),open_grave=(.96,18,2,'',0),lamp=(.3,4,0,'round',0),great_tree=(.66,26,3,'',1),patio=(.96,14,2,'soft',0))
IND=dict(hearth=(.98,14,0,'',0),table=(.96,18,2,'soft',0),stool=(.9,6,1,'soft',0),bed=(.96,40,1,'soft',0),shelf=(.98,12,0,'soft',0),drawers=(.98,14,0,'soft',0),pot=(.8,8,1,'soft',0),counter=(.98,14,1,'soft',0),cask=(.9,10,1,'soft',0),pew=(.98,10,1,'soft',0),altar=(.94,14,1,'',0),oven=(.98,14,1,'',0),forge=(.96,16,1,'',0),desk=(.98,12,1,'soft',0),sacks=(.94,10,1,'soft',0),letters=(.8,10,1,'soft',0),yarn=(.9,8,1,'soft',0),honey=(.98,12,0,'soft',0))
BOX=dict(ruin_arch=[(-46,-12,32,18),(42,-12,34,18)],cave=[(-82,-80,60,150),(84,-80,64,150),(0,-120,240,70)],tent=[(0,-96,180,24),(0,-6,10,10),(-100,-6,10,10),(100,-6,10,10)])
def prop(name,sp,folder,shape=None):
    h,w=IMG[name].shape[:2]; s=Scene(); boxes=BOX.get(name) or [(0,-(sp[2]+sp[1]/2)*2,w*2*sp[0],sp[1]*2)]
    if name=='house_awning': boxes=[(-28,-48,(w-28)*2*.88,60),(70,-34,44,24)]
    s.n(name.title().replace('_',''),'StaticBody2D',None,script=s.e(SC,'res://scripts/world/prop.gd'),collision_layer=1,collision_mask=0,**({'shadow':J(sp[3])} if sp and sp[3] else {}),**({'fades':'true'} if (sp and sp[4]) or name in('tent','cave','ruin_arch') else {})); s.n('Sprite','Sprite2D',texture=s.e(TX,A+name+'.png'),position=Ve(0,-h),scale=X2)
    for i,(x,y,a,b) in enumerate(boxes): s.n('Shape' if i==0 else f'Shape{i+1}','CollisionShape2D',position=Ve(round(x),round(y)),shape=s.r('RectangleShape2D',size=Ve(round(a),round(b))))
    if name=='campfire': s.n('Fire','Node2D',script=s.e(SC,'res://scripts/world/fire_glow.gd'),position=Ve(0,-26))
    if name in('hearth','oven','forge'): s.n('Fire','Node2D',script=s.e(SC,'res://scripts/world/fire_glow.gd'),position=Ve(0,-24))
    if name=='mill': s.n('Sails','Sprite2D',texture=s.e(TX,A+'mill_sails.png'),hframes=6,scale=X2,position=Ve(0,-(h-16)*2),script=s.e(SC,'res://scripts/world/mill_sails.gd'))
    if name in('house_long','house_blue','house_gable','house_slate','house_bake','house_moss','house_smithy','house_rose','house_market','house_hive','inn'):
        o=IMG[name]; c=np.where(o[2,:,3]>0)[0] if name!='house_gable' else np.arange(w//2+13,w//2+26); s.n('Chimney','Node2D',position=Ve(round((c.mean()-w/2)*2),-h*2+4),script=s.e(SC,'res://scripts/world/chimney.gd'))
    s.save(f'{folder}/{name}.tscn')
for n,sp in SPEC.items(): prop(n,sp,'scenes/props/village')
# ------------------------------------------------------------------ tile set
def corners(c):
    a,b,d,e=[(c>>i)&1 for i in range(4)]; H_=T/2; o=[]
    for (px,py,f),m,nx in(((-H_,-H_,a),(0,-H_),b),((H_,-H_,b),(H_,0),e),((H_,H_,e),(0,H_),d),((-H_,H_,d),(-H_,0),a)):
        if f: o.append((px,py))
        if f!=nx: o.append(m)
    return o
PHT=8; SRC=dict(grass=0,path=1,soil=2,water=3,woods=4,water_open=5); ts=['[gd_resource type="TileSet" load_steps=12 format=3]\n']+[f'[ext_resource type="Texture2D" path="{A}terrain_{n}.png" id="{i+1}"]' for i,n in enumerate(('grass','path','soil','water','woods'))]
for n,i in SRC.items():
    ts.append(f'\n[sub_resource type="TileSetAtlasSource" id="a{i}"]\nresource_name = "{n}"\ntexture = ExtResource("{i+1 if i<5 else 4}")\ntexture_region_size = Vector2i({T}, {T})')
    for x,y in ([(x,y) for y in range(8) for x in range(8)] if n=='grass' else [(c%4*8+x,c//4*8+y) for c in range(1,16) for y in range(8) for x in range(8)]):
        ts.append(f'{x}:{y}/0 = 0')
        if n in('water','woods'): ts.append(f'{x}:{y}/0/physics_layer_0/polygon_0/points = PackedVector2Array('+', '.join(f'{v:g}' for p in corners(y//8*4+x//8) for v in p)+')')
ts.append('\n[resource]\ntile_size = Vector2i(32, 32)\nphysics_layer_0/collision_layer = 1\nphysics_layer_0/collision_mask = 0'); ts+=[f'sources/{i} = SubResource("a{i}")' for i in SRC.values()]; open(f'{OUT}/village_tiles.tres','w').write('\n'.join(ts)+'\n')
bx,by=G(*E(1105,480))
def cells(n,v):
    o=[]
    for j in range(TH):
        for i in range(TW):
            c=15 if v is None else int(v[j,i])|int(v[j,i+1])<<1|int(v[j+1,i])<<2|int(v[j+1,i+1])<<3
            if c: a=(i%8,j%8) if v is None else (c%4*8+i%8,c//4*8+j%8); o.append((i,j,5 if n=='water' and abs(i*T+16-bx)<150 and abs(j*T+16-by)<40 else SRC[n],*a))
    return 'PackedByteArray("'+base64.b64encode(struct.pack('<H',0)+b''.join(struct.pack('<hhHHHH',*c_,0) for c_ in o)).decode()+'")'
# ------------------------------------------------------------------ the level
s=Scene(); N=s.n; N('Level1','Node2D',None,script=s.e(SC,'res://scripts/world/level.gd'),level_id=J('level_1'),level_name=J('The Village'),level_size=f'Vector2i({PX}, {PY})',music=J('music_village'),objective=J('Talk to the village chief at the well.'))
TSR=s.e('TileSet',f'{A}village_tiles.tres'); N('Ground','Node2D',z_index=-20)
for n in('grass','soil','path','water','woods'): N(n.title(),'TileMapLayer',parent='Ground',tile_set=TSR,tile_map_data=cells(n,None if n=='grass' else V_[n]),**(dict(material=s.r('ShaderMaterial',shader=s.e('Shader','res://shaders/river.gdshader'))) if n=='water' else {}))
N('Decals','Node2D',z_index=-10); N('Walls','StaticBody2D',collision_layer=1,collision_mask=0); N('World','Node2D',y_sort_enabled='true'); cnt={}; occ=[]
def nm(n): b=n.title().replace('_',''); cnt[b]=cnt.get(b,0)+1; return b+(f'_{cnt[b]}' if cnt[b]>1 else '')
def put(n,x,y,flip=0,name=None,off=0):
    X,Y=G(x,y); X-=int(round(off))*2; h,w=IMG[n].shape[:2]; occ.append((X/2,Y/2,w,h)); N(name or nm(n),parent='World',inst=s.e(PS,f'res://scenes/props/village/{n}.tscn'),position=Ve(X,Y),**(dict(flip='true') if flip else {})); return X,Y
def flat(n,x,y,flip=0): X,Y=G(x,y); N(nm(n),'Sprite2D',parent='Decals',texture=s.e(TX,A+n+'.png'),position=Ve(X,Y),scale=X2,**(dict(flip_h='true') if flip else {}))
for i,(x,y,h) in enumerate(FALLS): X,Y=G(x,y); hh=IMG[f'falls_{i+1}'].shape[0]; N(f'Falls{i+1}','Sprite2D',parent='Decals',texture=s.e(TX,f'{A}falls_{i+1}.png'),hframes=6,scale=X2,position=Ve(X,Y-14+hh),script=s.e(SC,'res://scripts/world/mill_sails.gd'),speed=9.0)
dh=IMG['bridge_deck'].shape[0]; N('BridgeDeck','Sprite2D',parent='Decals',texture=s.e(TX,A+'bridge_deck.png'),scale=X2,position=Ve(bx,by-64+dh)); N('BridgeRail','Sprite2D',parent='World',texture=s.e(TX,A+'bridge_rail.png'),scale=X2,position=Ve(bx,by+34),offset=Ve(0,-32-17+dh/2))
for i,y in enumerate((-31,29)): N(f'Rail{i+1}','CollisionShape2D',parent='Walls',position=Ve(bx,by+y),shape=s.r('RectangleShape2D',size=Ve(278,8)))
for i,(x,y,w,h) in enumerate(((-8,PY/2,16,PY),(PX+8,PY/2,16,PY),(PX/2,-8,PX,16),(PX/2,PY+8,PX,16))): N(f'Edge{i+1}','CollisionShape2D',parent='Walls',position=Ve(x,y),shape=s.r('RectangleShape2D',size=Ve(w,h)))
def home(n,x,y,label,room,title): X,Y=put(n,x,y,off=DOOR[n],name=label); X,_=G(x,y); N(label+'Door','Node2D',parent='World',script=s.e(SC,'res://scripts/world/house_door.gd'),position=Ve(X,Y),room=s.e(PS,f'res://scenes/world/houses/{room}.tscn'),title=J(title),**(dict(opens_at=1) if label=='WandererHouse' else {}))
for h_ in HOMES_AT: home(*h_)
put_=put; put=lambda n,x,y,*a,**k: put_(n,*E(x,y),*a,**k)
for n,x,y,*f in(('great_tree',1132,772),('stall_glass',1052,816),('stall_food',1212,816),('stall_moth',1306,764),('anvil',1086,668),('cookpot',1240,684),('patio',520,406),('patio',640,410),('barrel',664,358),('barrel',676,362),('crate',480,358),('hive',1412,1012),('hive',1440,1034),('hive',1506,1022),('hive',1536,1002),('hive',1384,1040),
 ('grave_1',1138,400),('grave_2',1166,402),('grave_1',1146,440),('grave_3',1176,440),('open_grave',1156,492),('fence',1126,374),('fence_short',1176,374),('fence',1134,524),('lamp',500,392),('lamp',806,364),('lamp',940,366),('lamp',964,664),('lamp',1102,642),('lamp',1370,660),('lamp',1262,862),('lamp',878,770),('lamp',1400,938),('lamp',420,700),
 ('laundry',784,474),('woodpile',958,362),('crate',1246,642),('barrel',1108,652),('crate',1376,640),('barrel',966,640),('cart',1400,790),('hay',1372,926),('woodpile',1530,926),('sign',842,408),('barrel',360,356),('laundry',340,566),('bench',700,412),
 ('fence',1118,1052),('fence',1184,1052),('fence_short',1246,1052),('fence_side',1300,1048),('trellis',1056,470)): put_(n,x,y,*f)
for n,x,y,f in(('well',684,508,0),('sign',392,590,0),('laundry',640,300,0),('woodpile',214,438,0),('woodpile',548,494,0),('woodpile_small',468,296,0),('woodpile',1150,254,0),('hay',604,402,0),('hay_small',630,406,0),('hay',1040,690,0),('hay_small',1066,700,0),('cart',786,790,0),('shed',985,706,0),('sheep',966,716,0),('sheep',1004,722,1),('trellis',640,640,0),('scarecrow',560,676,0),
 ('campfire',936,446,0),('log',906,462,0),('stump',968,464,0),('ruin_arch',94,806,0),('ruin_pillar',141,780,0),('ruin_pillar',318,806,0),('ruin_blocks',62,846,0),('ruin_arch',1462,640,0),('ruin_pillar',1402,648,0),('ruin_blocks',1534,654,0),('cave',208,180,0),('tent',1298,276,0),('banner',1200,240,0),('banner',1404,240,0),('logs_big',1010,262,0),('logs',1412,292,0),('bench',1124,252,0),('campfire',1234,326,0),('log',1292,356,0),('barricade_a',1112,350,0),('barricade_b',1172,366,0),('barricade_a',1430,376,1),('palisade_a',944,280,0),('stump',1500,330,0),('stump',1244,374,0),('palisade_a',1408,116,0)): put(n,x,y,f)
for x,y in((366,436),(748,392),(706,690),(1192,262),(1208,252),(980,446),(1010,612)): put('crate',x,y)
for x,y in((764,392),(904,420),(1386,264),(838,686)): put('barrel',x,y)
for x in(424,490,556,622): put('fence',x,600); put('fence',x,744)
for n,x,y in(('fence_side_long',386,742),('fence_side',694,668),('fence_short',192,446),('fence',184,522),('fence_short',240,522),('fence_side',150,520),('fence',934,744),('fence',1000,744),('fence_short',1066,742),('fence_side_long',1100,742),('fence_short',1080,640),('fence',1016,440),('fence_short',1420,474)): put(n,x,y)
for i in range(8): put('palisade_a' if i%2 else 'palisade_b',1062+i*59,206)
y0=int(math.ceil(802*S/T))
for r_ in range(7):
    for c in range(14):
        x=416+c*18.4; y=(y0+r_)*T+14
        if (r_<2 and c>10) or y/S>918: continue
        n=['cabbage','cabbage','carrot','carrot','sprout','sprout','cabbage'][r_]; X=int(round((x*S+q.uniform(-3,3))/2))*2; N(nm(n),'Sprite2D',parent='Decals',texture=s.e(TX,A+n+'.png'),scale=X2,position=Ve(X,y-IMG[n].shape[0]//2))
for r_ in range(2):
    for c in range(5): flat('cabbage',182+c*17,668+r_*18)
for r_ in range(2):
    for c in range(8): flat(['carrot','sprout'][r_],1142+c*18,1000+r_*20)
for (cx,top,h) in FALLS:
    for n,dx,dy,f in(('rock_d',-54,h+4,0),('rock_c',55,h+2,1),('rock_b',-62,h+22,1),('rock_a',62,h+20,0),('rock_small',-50,h+30,0),('rock_small',53,h+32,1),('rock_tall',-54,2,1),('rock_c',55,-4,0)): put_(n,cx+dx,top+dy,f)
for n,x,y,f in(('rock_tall',896,240,1),('rock_b',800,308,0),('rock_tall',956,318,0),('rock_a',884,380,0),('rock_b',1034,358,1),('rock_big',1262,556,0),('rock_b',1046,552,0),('rock_huge',1138,910,0),('rock_big',1318,860,1),('rock_tall',1300,920,0),('rock_b',508,800,0),('rock_a',306,546,0),('rock_a',126,694,0),('rock_small',1478,560,0),('rock_b',1530,694,1),('rock_small',1392,694,0),('rock_a',1470,812,0),('rock_a',1330,498,0),('rock_a',304,178,0),('rock_tall',150,332,0),('rock_small',58,852,0),('rock_a',1612,300,1),('rock_small',836,808,1),('rock_b',1452,172,0),('rock_small',660,784,0),('rock_c',1086,426,0),('rock_small',898,322,0),('rock_small',1050,414,0),('rock_small',1132,556,1),('rock_small',1214,716,0),('rock_small',1240,878,1)): put(n,x,y,f)
for n,x,y in(('pine_s3',224,396),('pine_s1',330,330),('pine_s2',742,776),('pine_s3',1000,370),('pine_s1',1120,664),('pine_s3',1232,500),('pine_s2',1590,254),('pine_s3',1572,346),('pine_s1',1386,500),('pine_s3',1592,590),('pine_s1',1424,790),('pine_s3',298,778),('pine_s1',336,792)): put(n,x,y,q.rand()<.5)
# ---- growth: trees sink into blue the deeper they stand in the wood
deep=ndi.distance_transform_edt(~op); free=op|water; pts=[]; Gs='World/Forest'; N('Forest','Node2D',parent='World',y_sort_enabled='true'); nt=0
def tinted(n,d):
    k=round(min(.62,max(0,d-14)/170)*6)
    if k<=0: return n
    o=IMG[n].copy(); o[...,:3]=mix(o[...,:3].astype(float),(30,48,88),k/6).astype(np.uint8); return reg(f'{n}_deep{k}',o,False)
def grow(n,X,Y,d=0):
    global nt; nt+=1; n=tinted(n,d); h=IMG[n].shape[0]; N(f'T{nt}','Sprite2D',parent=Gs,texture=s.e(TX,A+n+'.png'),scale=X2,position=Ve(int(X)*2,int(Y)*2),offset=Ve(0,-h/2+2),**(dict(flip_h='true') if q.rand()<.5 else {}))
def clear(X,Y,h,w): a,b,c,d=int(max(0,Y-h)),int(min(Hh-1,Y-8)),int(max(0,X-w)),int(min(W-1,X+w)); return b<=a or free[a:b,c:d].mean()<.08
for n,x,y in(('lilac_1',612,804),('lilac_2',160,650),('lilac_3',424,268),('lilac_1',1580,560),('lilac_2',1470,452),('lilac_3',240,576),('lilac_2',96,742),('lilac_1',988,812),('lilac_3',610,240),('lilac_2',1372,722),('lilac_3',1630,196),('bush_1',440,232),('bush_2',846,562),('bush_3',1060,596),('bush_2',398,506),('bush_3',372,404),('bush_1',726,690),('bush_2',720,574)): (lambda a,b_:grow(n,a*SN,b_*SN))(*E(x,y))
gate_l,gate_r=1400*SN,1700*SN
for y in np.arange(4,Hh+100,15):
    for x in np.arange(-10,W+20,25):
        X,Y=x+q.randint(-7,8)+(12 if int(y/15)%2 else 0),y+q.randint(-5,6); xi=int(np.clip(X,0,W-1)); yi=int(min(Y,Hh-1))
        if yi<0 or not woods[yi,xi] or not woods[yi,max(0,xi-6)] or not woods[yi,min(W-1,xi+6)] or any(abs(X-a)<19 and abs(Y-b)<12 for a,b in pts[-160:]): continue
        if (1030+DX)*SN<X<(1490+DX)*SN and 392*SN<Y<442*SN: continue
        n=None; big=['leaf_1','leaf_2','leaf_3','leaf_4'] if q.rand()<.22 else ['pine_1','pine_2','pine_3','pine_4','pine_5']; t=big[q.randint(len(big))]; h,w=IMG[t].shape[:2]
        if clear(X,Y,h*.92,w*.3): n=t
        else:
            t=['pine_s1','pine_s2','pine_s3'][q.randint(3)]
            if clear(X,Y,IMG[t].shape[0]*.8,12): n=t
            elif q.rand()<.55: n=['lilac_1','lilac_2','lilac_3','bush_1','bush_2','bush_3','bush_1','bush_2','bush_3','rock_small'][q.randint(10)]
        if n: pts.append((X,Y)); grow(n,X,Y,deep[yi,xi])
near=ndi.binary_dilation(water,iterations=8)&grassy
for _ in range(700):
    x,y=q.randint(12,W-12),q.randint(20,Hh-8)
    if near[y,x] and not any(abs(x-X)<w_/2+6 and abs(y-Y)<16 for X,Y,w_,h_ in occ) and q.rand()<.5: grow(f'reeds_{q.randint(1,3)}',x,y); near[max(0,y-9):y+9,max(0,x-9):x+9]=False
def open_(x,y,a,b): return grassy[y-b:y+b,x-a:x+a].all() and not any(abs(x-X)<w_/2+a-2 and -h_*.5<y-Y<b+2 for X,Y,w_,h_ in occ)
nf=0
for _ in range(12000):
    x,y=q.randint(12,W-12),q.randint(12,Hh-12)
    if nf<270 and open_(x,y,12,8): flat(f'flowers_{q.randint(1,7)}',x/SN,y/SN); nf+=1
    elif 270<=nf<560 and open_(x,y,5,4): flat(f'pebble_{q.randint(1,7)}',x/SN,y/SN); nf+=1
# ---- things to find, people, ogres, player
def inst(name,p,x,y,**k): X,Y=G(*(E(x,y) if not k.pop('raw',0) else (x,y))); N(name,parent='World',inst=s.e(PS,p),position=Ve(X,Y),**k)
inst('Chest','res://scenes/world/chest.tscn',222,192,weapon_id=J('battle_axe')); inst('LilyFont','res://scenes/world/lily_font.tscn',1450,656); inst('PotionNook','res://scenes/world/pedestal_health.tscn',898,784); inst('PotionCamp','res://scenes/world/pedestal_health.tscn',1322,262); inst('PotionEast','res://scenes/world/pedestal_mana.tscn',1392,862); inst('PotionStart','res://scenes/world/pedestal_health.tscn',94,792)
NP='res://scenes/actors/npc.tscn'; inst('OldMan',NP,612,520,npc_id=J('npc_old_man')); inst('Elder',NP,764,514,npc_id=J('npc_elder_woman')); inst('Chief',NP,694,556,npc_id=J('npc_chief'))
N('Quest','Node',script=s.e(SC,'res://scripts/world/quest.gd'),quest_id=J('village'),giver='NodePath("../World/Chief")')
GX=1558+DX-(114.5-g0.shape[1]/2+1)*2/S; X,Y=G(GX,116+DY); N('Gate',parent='World',inst=s.e(PS,'res://scenes/world/village_gate.tscn'),position=Ve(X,Y))
def ogre(name,x,y,room,sight,patrol=()): e_=E(x,y)[0]>x; a,b=G(*E(room[0],room[1],e_)); c,d=G(*E(room[2],room[3],e_)); inst(name,'res://scenes/actors/ogres/ogre_raider.tscn',x,y,sight=f'{sight:.1f}',**{'metadata/room':f'Rect2({a}, {b}, {c-a}, {d-b})'},**(dict(patrol='PackedVector2Array('+', '.join(f'{v*S:g}' for p in patrol for v in(p[0]-x,p[1]-y))+')') if patrol else {}))
ap=(180,560,520,790); ogre('Scout1',300,640,ap,150,[(300,640),(222,704)]); ogre('Scout2',430,556,(300,500,600,700),140,[(430,556),(352,596)]); vi=(800,430,1060,560); ogre('Bully1',900,490,vi,150,[(900,490),(985,486)]); ogre('Bully2',1010,496,vi,130)
ca=(1000,235,1500,400); ogre('Logger1',1085,292,ca,125,[(1085,292),(1150,300)]); ogre('Logger2',1190,322,ca,115); ogre('Logger3',1290,304,ca,120); ogre('Logger4',1370,322,ca,125,[(1370,322),(1440,294)]); gu=(1430,112,1650,260); ogre('GuardWest',1504,154,gu,170); ogre('GuardEast',1612,154,gu,170)
def who(node,id_,x,y,route=(),speed=26): X,Y=G(x,y); N(node,parent='World',inst=s.e(PS,NP),position=Ve(X,Y),npc_id=J('npc_'+id_),**(dict(route='PackedVector2Array('+', '.join(f'{v*S:.0f}' for p in route for v in(p[0]-x,p[1]-y))+')',speed=f'{speed:.1f}') if route else {}))
for p in PEOPLE: who(*p)
[sheet(f'chicken_{k+1}',[TK.chicken_sheet(k)]) for k in range(3)]; sheet('goat',[TK.goat(),TK.goat(True)])
def critter(node,pic,x,y,fr,**k): X,Y=G(x,y); N(node,'Node2D',parent='World',script=s.e(SC,'res://scripts/world/critter.gd'),position=Ve(X,Y),picture=s.e(TX,A+pic+'.png'),frames=fr,**k)
for i,(k,x,y) in enumerate(CHICKENS): critter(f'Chicken{i+1}',f'chicken_{k}',x,y,4)
for i,(x,y) in enumerate(((1330,806),(1362,818),(1346,834))): inst(f'Dummy{i+1}','res://scenes/world/training_dummy.tscn',x,y,raw=1)
critter('Goat','goat',566,560,2,walks='false')
# the quiet places have their own watch
cv_=(190,190,340,300); ogre('CaveOgre1',262,232,cv_,130,[(262,232),(240,262)]); ogre('CaveOgre2',214,248,cv_,120); fo=(1360,570,1580,760); ogre('FontOgre1',1400,650,fo,140,[(1400,650),(1470,690)]); ogre('FontOgre2',1500,700,fo,130)
ea=(1370,780,1570,900); ogre('EastOgre1',1440,850,ea,130,[(1440,850),(1500,822)]); ogre('EastOgre2',1400,884,ea,110); ogre('NookOgre',950,778,(850,740,1080,812),110)
inst('Player','res://scenes/actors/player.tscn',195,842); N('Petals','Node2D',script=s.e(SC,'res://scripts/ui/petals.gd'),count=90,area=Ve(PX,PY),z_index=30,colors='PackedColorArray(0.93, 0.75, 0.93, 1, 0.81, 0.84, 0.52, 1, 0.64, 0.87, 0.86, 1)')
N('Hud',inst=s.e(PS,'res://scenes/ui/hud.tscn')); N('Menus','CanvasLayer',layer=5); N('PauseMenu',parent='Menus',inst=s.e(PS,'res://scenes/ui/pause_menu.tscn')); s.save('scenes/world/level_1.tscn')
# ------------------------------------------------------------------ gate and chest
s=Scene(); gh,gw=g0.shape[:2]; d0=(115+1-gw/2)*2; dw=92; s.n('VillageGate','StaticBody2D',None,script=s.e(SC,'res://scripts/world/village_gate.gd'),collision_layer=1,collision_mask=0); s.n('Sprite','Sprite2D',texture=s.e(TX,A+'gate.png'),hframes=2,scale=X2,position=Ve(0,-gh)); l=gw+d0-dw/2; r_=gw-d0-dw/2
s.n('PostWest','CollisionShape2D',position=Ve(-gw+l/2,-12),shape=s.r('RectangleShape2D',size=Ve(round(l),24))); s.n('PostEast','CollisionShape2D',position=Ve(gw-r_/2,-12),shape=s.r('RectangleShape2D',size=Ve(round(r_),24))); s.n('Door','CollisionShape2D',position=Ve(d0,-12),shape=s.r('RectangleShape2D',size=Ve(dw+4,24)))
for i,x in enumerate((66+12,140+12)): s.n(f'Fire{i+1}','Node2D',script=s.e(SC,'res://scripts/world/fire_glow.gd'),position=Ve((x+1-gw/2)*2,(36-gh)*2))
s.save('scenes/world/village_gate.tscn')
s=Scene(); h,w=IMG['chest'].shape[:2]; s.n('Chest','StaticBody2D',None,script=s.e(SC,'res://scripts/world/chest.gd'),collision_layer=1,collision_mask=0); s.n('Shape','CollisionShape2D',position=Ve(0,-9),shape=s.r('RectangleShape2D',size=Ve(48,16))); s.n('Glow','Sprite2D',material=s.r('CanvasItemMaterial',blend_mode=1),texture=s.e(TX,'res://assets/effects/fx_glow.png'),position=Ve(0,-16),modulate='Color(0.95, 0.8, 0.45, 0.5)'); s.n('Sprite','Sprite2D',texture=s.e(TX,A+'chest.png'),hframes=2,scale=X2,position=Ve(0,-h)); s.n('Weapon','Sprite2D',visible='false',position=Ve(0,-52)); s.save('scenes/world/chest.tscn')
# ------------------------------------------------------------------ houses: one room, four looks, seven homes
HB='Come in, before they see you.'
HOMES=dict(
 garden_house=(1,[('npc_young_woman',150,64)],dict(drawers=('Look in the drawers','Seeds, all sorted by name. And a mana potion.','mana'),bed_1=('Look at the bed','Two beds. Only one of them is used.',''))),
 back_house=(2,[],dict(shelf_b=('A shelf with books','"Wood, and how to cut it." Someone wrote in it: "For them now."',''),shelf_c=('A shelf with jars','Herbs against pain. All the jars are empty.',''),bed_2=('Look at the bed','Nobody has slept here for a long time.',''),crate=('Look in the crate','A healing potion between the wood chips.','health'))),
 shop=(1,[],dict(drawers=('Look in the drawers','Old coins. Nobody buys anything any more.',''),crate=('Look in the crate','Empty. The ogres were here first.',''))),
 farm_house=(2,[],dict(shelf_b=('A shelf with books','A child has drawn a hooded figure with a kind face.',''),shelf_c=('A shelf with books','"When is grandfather allowed to sleep?" is written on the inside of a cover.',''),bed_2=('Look at the bed','Neatly made.',''))),
 cottage=(0,[],dict(shelf_a=('A shelf with books','Stories about Death. In every one he knocks before he comes in.',''),drawers=('Look in the drawers','A white lily, dried and pressed.',''),bed_0=('Look at the bed','A small pillow lies next to the big one.',''))),
 mill=(3,[],dict(drawers=('Look in the drawers','A healing potion, dusty with flour.','health'),shelf_a=('A shelf with books','The mill\'s accounts. The last hundred years were not written down.',''),crate=('Look in the crate','Flour. The mill still turns, so there is still bread.',''))))
[reg(n,f()) for n,f in TK.INSIDE.items()]
s=Scene(); s.n('Wardrobe','StaticBody2D',None,script=s.e(SC,'res://scripts/world/wardrobe.gd'),collision_layer=1,collision_mask=0); s.n('Sprite','Sprite2D',texture=s.e(TX,'res://assets/environment/missions/wardrobe.png'),hframes=3,scale=X2,position=Ve(0,-66)); s.n('Shape','CollisionShape2D',position=Ve(0,-10),shape=s.r('RectangleShape2D',size=Ve(104,24))); s.save('scenes/world/wardrobe.tscn')
ROOMP={}
for kind in range(4):
    t,L,(X0,Y0,Y1)=room(kind); Image.fromarray(np.dstack([t[...,:3],np.full(t.shape[:2],255,np.uint8)])).save(f'{OUT}/room_{kind}.png'); ROOMP[kind]=(L,X0,Y0,Y1)
    for name,o,x,y in L:
        if name not in SPEC and name not in IMG: reg(name,o); prop(name,IND[name.split('_')[0]],'scenes/props/village')
for n in TK.INSIDE: prop(n,IND[n],'scenes/props/village')
JOBS=[(h_,k,f'room_{k}',ROOMP[k][0],p,f) for h_,(k,p,f) in HOMES.items()]
for h_,(k,L_,p,f) in HOMES2.items():
    t,_,(X0,Y0,Y1)=room(k); pic=f'room_{k}'
    if h_ in('barn','smithy'):            # no carpet here
        g_=room.__globals__; old=g_['rug']; g_['rug']=lambda w,h,c:cv(w,h); t,_,_=room(k); g_['rug']=old; pic=f'room_{h_}'; Image.fromarray(np.dstack([t[...,:3],np.full(t.shape[:2],255,np.uint8)])).save(f'{OUT}/{pic}.png')
    if h_=='nonna_house': TK.scarf_floor(t,X0,Y0,RW,RH); pic='room_nonna'; Image.fromarray(np.dstack([t[...,:3],np.full(t.shape[:2],255,np.uint8)])).save(f'{OUT}/{pic}.png')
    JOBS.append((h_,k,pic,[(n,None,X0+x,Y0+y) for n,x,y in L_],p,f))
for home_,kind,pic,L,people,finds in JOBS:
    _,X0,Y0,Y1=ROOMP[kind]; s=Scene(); s.n('House','Node2D',None,script=s.e(SC,'res://scripts/world/house_room.gd'),exit_point=Ve(320,Y1*2-26)); s.n('Room','Sprite2D',texture=s.e(TX,f'{A}{pic}.png'),centered='false',scale=X2,z_index=-10)
    s.n('Walls','StaticBody2D',collision_layer=1,collision_mask=0); a,b=X0*2,(X0+RW)*2; c=Y0*2; d=Y1*2
    for i,(x0,y0_,x1,y1) in enumerate(((a-60,c-140,b+60,c+2),(a-60,c-100,a+4,d+60),(b-4,c-100,b+60,d+60),(a-60,d-2,320-28,d+60),(320+28,d-2,b+60,d+60),(280,d+22,360,d+60))): s.n(f'Wall{i+1}','CollisionShape2D',parent='Walls',position=Ve((x0+x1)/2,(y0_+y1)/2),shape=s.r('RectangleShape2D',size=Ve(x1-x0,y1-y0_)))
    seen={}; done=set()
    for name,o,x,y in L:
        seen[name]=seen.get(name,0)+1; k=name.title().replace('_','')+(f'_{seen[name]}' if seen[name]>1 else ''); s.n(k,parent='.',inst=s.e(PS,f'res://scenes/props/village/{name}.tscn'),position=Ve(x*2,y*2))
        if name in finds and name not in done: done.add(name); f=finds[name]; s.n(k+'Look','Node2D',script=s.e(SC,'res://scripts/world/searchable.gd'),position=Ve(x*2,y*2+(4 if not name.startswith('bed') else -20)),find_id=J(f'{home_}_{name}'),label=J(f[0]),text=J(f[1]),gift=J(f[2]),reach=f'{36 if not name.startswith("bed") else 52}.0')
    for i,(who_,x,y) in enumerate(people): s.n('Villager'+(str(i+1) if i else ''),parent='.',inst=s.e(PS,NP),position=Ve((X0+x)*2,(Y0+y)*2),npc_id=J(who_))
    if home_=='wanderer_house':       # the wardrobe with his clothes, and a bed that is yours now
        s.n('Wardrobe',parent='.',inst=s.e(PS,'res://scenes/world/wardrobe.tscn'),position=Ve((X0+172)*2,(Y0+13)*2)); s.n('Sleep','Node2D',script=s.e(SC,'res://scripts/world/sleep_bed.gd'),position=Ve((X0+30)*2,(Y0+46)*2))
    s.nodes[0]=s.nodes[0].rstrip('\n')+'\ny_sort_enabled = true\n'; s.save(f'scenes/world/houses/{home_}.tscn')
print('trees',nt,'props',len(occ),'pictures',len(IMG),'doors',{k:round(v,1) for k,v in DOOR.items()},'gate',gw,gh)
