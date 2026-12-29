"""Pictures of the two long quests as they would look in the game (640 x 360): The Last Letters and The House of the Old Death."""
import sys; sys.argv=sys.argv[:1]
import unclaimed_scene as S; from unclaimed_scene import put,glow,disc,ring,line as ln_,shot,hero,slim,crop,HERO,X2,Y2,B,up
import hollow_folk as HF, unclaimed_folk as UF, reader as RD, oldshadow as OS, rooms as RM, keep_kit as KK, stay_kit as SK, numpy as np, math, cv2, json; from PIL import Image,ImageDraw; from kit2 import *
from scipy import ndimage as ndi
MOON=(196,186,255); PAL_=(232,222,255); WAXC=(232,84,70); GOLDL=(255,214,140); VV='/home/claude/v/'
_g={}
def garden(cx,cy,night=False,flowers=1.):
    """a cut of the valley, 640 x 360, with the middle at cx, cy (points of the plan)"""
    if 'g' not in _g: _g['g']=np.array(Image.open(VV+'stay_empty.png').convert('RGB'))
    x,y=int(cx*1.9)-320,int(cy*1.9)-180; o=_g['g'][y:y+360,x:x+640].astype(float).copy(); return dark(o) if night else o
def dark(o,k=1.): g=(o@np.array((.3,.59,.11)))[...,None]; o=(o*.42+g*.58)*np.array((.40,.40,.72))+np.array((6,4,22)); return o
def folk(n,k=0): return crop(HF.npc(n))
def people(n,x,y,o,flip=False,**k): put(o,folk(n),x,y,flip=flip,**k)
def foe(kind,frame=0): j=json.load(open(f'{HF.A}enemies/{kind}/{kind}.json')); im=np.array(Image.open(f'{HF.A}enemies/{kind}/{kind}.png').convert('RGBA')); w,h=j['frame'][:2]; return crop(im[:h,w*frame:w*frame+w])
def heap(w,h,seed,n=None):
    """a heap of letters that nobody ever got"""
    q=np.random.RandomState(seed); o=np.zeros((h+16,w+14,4),np.uint8); P=[]
    for i in range(n or int(w*h/11)): u=q.uniform(-1,1); v=q.rand()**.8*(1-abs(u)**2.2); P.append((w/2+u*w/2,h+6-v*h))
    for x,y in sorted(P,key=lambda p:p[1]*0+(-(h+6-p[1])*.0)+q.rand()*0+p[1]): RD.letter(o,x,y,q.rand()<.5,q.randint(8,12),q.randint(5,8),q.choice([0,0,1,2]),q.uniform(-.45,.45))
    m=o[...,3]>0; Y=np.mgrid[0:o.shape[0],0:o.shape[1]][0]; d=np.clip((Y-h*.45)/(h*.8),0,1)[...,None]; o[...,:3]=np.where(m[...,None],o[...,:3]*(1-d*.42)+np.array((44,30,70))*d*.42,o[...,:3]).astype(np.uint8); return o
def office(empty=False):
    """the Room of Lost Letters under the fortress of the ogres"""
    if 'o' in _g: return _g['o'].copy()
    t=cv(320,180); pv=KK.paving(); n=pv.shape[0]
    for y in range(0,180,n):
        for x in range(0,320,n): c=pv[:min(n,180-y),:min(n,320-x)]; t[y:y+n,x:x+n,:3]=c; t[y:y+n,x:x+n,3]=255
    t[...,:3]=(t[...,:3]*np.array((.66,.58,.70))).astype(np.uint8); KK.bricks(t,0,0,320,52,4,14,8,1); q=rnd(3)
    for x0 in range(10,318,62):                                       # walls of pigeonholes
        if x0 in(134,): continue
        w=52; rect(t,x0-2,4,x0+w+2,50,WOOD[1]); rect(t,x0-2,4,x0+w+2,6,WOOD[4]); rect(t,x0-2,6,x0,50,WOOD[3])
        for j in range(4):
            for i in range(4):
                x,y=x0+1+i*13,8+j*10; rect(t,x,y,x+11,y+8,H('1d1430')); 
                if q.rand()<.8: k=q.randint(1,4); [RD.letter(t,x+1+q.randint(0,2),y+7-a*2-3,q.rand()<.4,8,4,1,0) for a in range(k)]
        rect(t,x0-2,49,x0+w+2,52,WOOD[0])
    d=cv(44,50); rect(d,0,0,44,50,KK.BL[1]); rect(d,3,3,41,50,KK.BL[3]); rect(d,6,6,38,50,H('150e26')); paste(t,d,138,4)
    for y in range(52,64): t[y,:,:3]=(t[y,:,:3]*(.55+(y-52)*.035)).astype(np.uint8)
    for x,y in((131,40),(185,40)): f=KK.walltorch(0); paste(t,f,x-8,y-34)
    P=[(heap(70,34,1),30,112),(heap(60,30,2),292,116),(heap(96,40,3),36,172),(heap(90,36,4),288,176),(heap(50,18,5),98,66),(heap(56,20,6),226,66),(heap(34,10,7),70,140),(heap(34,10,8),252,150)]
    for h,x,y in P: paste(t,h,x-h.shape[1]//2,y-h.shape[0]+4)
    q=rnd(9)
    for _ in range(60): x,y=q.randint(60,262),q.randint(68,172); RD.letter(t,x,y,q.rand()<.5,q.randint(7,10),q.randint(4,6),q.randint(0,3),q.uniform(-.4,.4)) if abs(x-160)>50 or q.rand()<.25 else None
    o=up(t[...,:3]).astype(float); o=o*np.array((.86,.74,.78)); [glow(o,x*2,y*2-40,r,(255,150,70),a) for x,y,r,a in((131,40,150,.55),(185,40,150,.55),(30,96,120,.22),(292,96,120,.22))]; _g['o']=o; return o.copy()
def reader(o,x,y,flip=False,**k): s=RD.picture(**k); s=s[:RD.GY+3]; m=s[...,3]>0; put(o,crop(s),x,y,1.,2,flip)
def shadow(o,x,y,flip=False,a=1.,**k): s=OS.picture(**k)[:OS.GY+1]; ox=OS.W/2-OS.CX; put(o,s,x+(ox if not flip else -ox)*2,y,a,2,flip,sh=False); disc(o,x,y,0,0,(0,0,0),0)
# ---- The Reader
def r_stamp():
    o=office(); cx,cy=250,266; glow(o,cx,cy,90,(255,80,50),.35,40); disc(o,cx,cy,74,30,(120,26,44)); disc(o,cx,cy,66,26,(188,44,58)); ring(o,cx,cy,54,21,(255,150,110),4); put(o,seal(),cx,cy+15,1.,2,sh=False); [ring(o,cx,cy,r,r*.42,WAXC,w,a) for r,w,a in((118,4,.8),(150,3,.45))]; reader(o,400,300,True,sc=((RD.CX+30,RD.GY-34),(RD.CX+62,RD.GY+0))); hero(o,140,320); return o
def seal(): o=cv(38,22); [dot(o,19+x,10+y,H('ffd0a0')) for x,y in((0,-7),(0,-6),(-1,-5),(0,-5),(1,-5),(-1,-4),(0,-4),(1,-4),(-4,-3),(-3,-3),(3,-3),(4,-3),(-5,-2),(-4,-2),(-3,-2),(-1,-2),(0,-2),(1,-2),(3,-2),(4,-2),(5,-2),(-5,-1),(-4,-1),(-3,-1),(-2,-1),(-1,-1),(0,-1),(1,-1),(2,-1),(3,-1),(4,-1),(5,-1),(-3,0),(-2,0),(-1,0),(0,0),(1,0),(2,0),(3,0),(0,1),(0,2),(-2,2),(-1,2),(1,2),(2,2),(0,3),(0,4))]; return o
def r_storm():
    o=office(); reader(o,330,236); q=np.random.RandomState(3)
    for k in range(3):
        for i in range(15):
            x=26+i*42+k*14; y=258+k*36+int(6*math.sin(i*.9+k))
            if abs(x-(430-k*120))<62: continue
            s=cv(16,14); RD.letter(s,3,3,q.rand()<.6,10,7,0,q.uniform(-.4,.4)); put(o,s,x,y+14,1.,2); ln_(o,(x,y-14),(x,y-26),(255,236,206),2,.35)
    hero(o,310,300,'idle_up'); return o
def r_words():
    """he reads aloud: the lines of a letter come over the floor"""
    o=office(); reader(o,500,300,True,sc=None); T=('I waited for you at the bridge.','The house is so quiet now.','Please come home.')
    from PIL import ImageFont
    for i,t in enumerate(T):
        y=196+i*50; o[y-2:y+26,60:370]=o[y-2:y+26,60:370]*.72+np.array((90,30,50))*.28; im=slim(o); d=ImageDraw.Draw(im); d.text((70+i*8,y),t,font=JSF(20),fill=(255,232,200)); o=np.array(im).astype(float)
    hero(o,250,336,'idle_up'); return o
def JSF(n): from design_secret_pages import JS; return JS(n)
def r_bag():
    o=office(); reader(o,320,290); [ring(o,320,280,r,r*.42,(255,236,206),w,a) for r,w,a in((178,5,.7),(168,3,.5))]; q=np.random.RandomState(5)
    for i in range(16): a=i*.393; s=cv(16,14); RD.letter(s,3,3,q.rand()<.6,10,7,0,q.uniform(-.4,.4)); put(o,s,320+math.cos(a)*200,286+math.sin(a)*82,1.,2)
    hero(o,540,330,flip=True); return o
def r_pant(): o=office(); reader(o,330,290,sc=((RD.CX+34,RD.GY-1),(RD.CX+74,RD.GY-14)),hot=0); h=heap(50,16,3); put(o,h,250,306,1.,2); hero(o,190,300); return o
def r_end():
    o=office(); reader(o,390,270,True,sc=None); l=cv(20,16); RD.letter(l,3,3,True,14,10,0,0); put(o,l,300,262,1.,2); glow(o,300,246,60,(255,226,170),.7); hero(o,230,276); return o
# ---- The Last Shadow
def night(cx=628,cy=560):
    o=garden(cx,cy,True); return o
def s_reap():
    o=night(); d=np.hypot((X2-330),(Y2-240)/.46); an=np.arctan2((Y2-240)/.46,X2-330); m=(d<222)&(d>70)&(np.abs(np.arctan2(np.sin(an-.5),np.cos(an-.5)))<1.25); o[m]=o[m]*.55+np.array((120,96,230))*.45; e=m&(d>208); o[e]=PAL_; shadow(o,330,240,hand=(196,74),sc=((176,112),(212,30)),scs=1.4,scf=1); hero(o,250,320,flip=False); return o
def s_flowers():
    """where he looks the flowers close, and the ground takes hold of you"""
    o=night(); q=np.random.RandomState(4)
    for i,(x,y,r) in enumerate(((130,196,60),(300,320,72),(520,300,60),(210,120,40))): S.black(o,x,y,r,r*.42,1.,i,(176,160,255)); [put(o,OSarm(),x+k*20-20,y+4+abs(k-1)*4,1.,1,sh=False) for k in range(3)] if i<3 else None
    shadow(o,440,226); hero(o,232,250); return o
def OSarm(): return crop(UF.crop(S.U.pool_arm(-1.5,34,.8,1,.3)[:111])) if 0 else S.arm(.8,-1.5,.3,34,3)
def s_moon():
    """he takes the light away. Only around the flowers that still glow you can see"""
    o=night()*.34
    for x,y in((160,250),(330,310),(500,230)):
        d=np.hypot(X2-x,(Y2-y)/.5); m=np.clip(1-d/110,0,1); m=np.floor(m*4+B*.9)/4; o+=(garden(628,560)*.55-o)*m[...,None]*.8; glow(o,x,y,40,(214,200,255),.4,22)
    for x,y,f in((420,250,1),(250,190,0),(560,300,1)): 
        for dx in(0,10): o[y:y+2,x+dx:x+dx+6]=PAL_
    hero(o,164,262); return o
def s_souls():
    o=night(); shadow(o,470,220,True,hand=(196,60),sc=((190,120),(200,30))); 
    for i,(x,y) in enumerate(((330,250),(290,210),(250,290),(200,236))): s=foe('lost_wisp'); put(o,s,x,y,1.,2,flip=True); glow(o,x,y-24,34,(170,160,255),.5); ln_(o,(x+24,y-24),(x+70,y-30),(200,190,255),2,.4)
    hero(o,120,290); return o
def s_step():
    o=night(); [shadow(o,x,y,True,a,sc=None) for x,y,a in((500,190,.25),(420,210,.45))]; shadow(o,300,240,True,hand=(196,60),sc=((180,104),(206,30)),scs=1.3); disc(o,190,300,60,24,(150,130,240),.35); ring(o,190,300,60,24,PAL_,3,.9); hero(o,96,250); return o
def s_dawn():
    o=garden(628,540); glow(o,320,90,330,(255,190,130),.40,220); q=np.random.RandomState(2); s=OS.picture(sc=None,eyes=0); s=s[:OS.GY+1]; put(o,s,330+ (OS.W/2-OS.CX)*2,236,.38,2,sh=False)
    for i in range(70): x,y=int(200+q.rand()*220)//2*2,int(60+q.rand()*180)//2*2; o[y:y+2,x:x+2]=(255,236,196)
    hero(o,240,280,'idle_up'); return o
# ---- the rooms of the house: memories
def room(kind,things=(),fire=True,drop=(),tone=(1.06,.98,.80),k=.8):
    t,L,(x0,y0,y1)=RM.room(kind,fire); L=[l for l in L if l[0] not in drop]+[(n,p,x0+x,y0+y) for n,p,x,y in things]
    for n,p,x,y in sorted(L,key=lambda l:l[3]): paste(t,p,int(x-p.shape[1]//2),int(y-p.shape[0]))
    o=up(t[...,:3]).astype(float); g=(o@np.array((.3,.59,.11)))[...,None]; return (o*k+g*(1-k))*np.array(tone)
def gardener(n='idle_down',flip=False):
    """he has your face. No cloak, an apron with earth on it"""
    o=crop(HERO[n][0]).copy(); r=[o[...,i].astype(int) for i in range(3)]; Y=np.mgrid[0:o.shape[0],0:o.shape[1]][0]; l=HF.lum(o); m=(o[...,3]>0)&(Y>16)&~((r[0]>150)&(r[0]-r[2]>24)); C=np.array([H(c) for c in('3a2c3a','5e4a4a','86705c','b09a74','d8c69c')]); o[m,:3]=C[np.clip((l[m]/44).astype(int),0,4)]; return o
def cups(): return __import__('hollow_homes').cups()
def m1():
    fl=lambda s:np.pad(SK.bed(30,10,[SK.BLOOM,SK.WIST,SK.ROSEC],s,2.),((0,0),(0,0),(0,0)))
    o=room(3,[('cups',cups(),104,70),('bed',RM.bed(LINEN),188,54),('fl',fl(3),40,98),('fl2',fl(5),170,100)],drop=('table_3','crate','barrel','hay_small')); glow(o,230,110,150,GOLDL,.4); glow(o,430,110,150,GOLDL,.4); put(o,gardener(),260,214); hero(o,340,300,'idle_up'); q=np.random.RandomState(1); [o.__setitem__((slice(y,y+2),slice(x,x+2)),(255,240,200)) for x,y in zip(q.randint(140,500,40)//2*2,q.randint(60,280,40)//2*2)]; return o
def m2():
    b=lambda c:RM.bed(c); o=room(1,[('b1',b(WATER),24,56),('b2',b(WATER),66,56),('b3',b(WATER),142,56),('b4',b(WATER),184,56)],False,('bed_1','hearth','table_plain','stool','crate','barrel','drawers'),(.62,.60,.98),.6)*.62
    x,y=336,252; glow(o,x,y-10,170,(255,206,130),.75,120); hero(o,x,y); lamp_(o,x+22,y-14); [people(n,a,c,o,f) for n,a,c,f in(('npc_grandmother',282,270,False),('npc_wounded_man',246,254,False))]; people('npc_young_woman',474,214,o,True,tint=(.55,.52,.8)); 
    for i,(a,c) in enumerate(((150,300),(520,290),(420,150))): put(o,S.figure(i,1.,1.),a,c,sh=False,flip=a>x)
    return o
def lamp_(o,x,y): s=lantern_(); put(o,s,x,y+16,1.,1,sh=False); glow(o,x,y+4,26,(255,220,150),1.)
def lantern_(big=False):
    """his lantern: old brass, a white lily for a flame"""
    o=cv(17,26); BR=ramp('4a2c3c','8a5a44','c08a50','eec27a','fff0c4'); rect(o,7,0,10,2,BR[3]); rect(o,5,2,6,6,BR[2]); rect(o,11,2,12,6,BR[1]); rect(o,6,1,11,3,BR[3]); rect(o,4,6,13,8,BR[2]); rect(o,4,6,13,7,BR[4]); rect(o,2,8,15,10,BR[2]); rect(o,2,8,15,9,BR[3]); rect(o,3,10,14,21,H('ffd890')); rect(o,4,10,13,20,H('fff2c8')); rect(o,2,10,3,21,BR[2]); rect(o,14,10,15,21,BR[1]); rect(o,1,21,16,24,BR[2]); rect(o,1,21,16,22,BR[4]); rect(o,2,24,15,25,BR[0])
    for j,r in enumerate(('....w....','.w..w..w.','.ww.w.ww.','..wwwww..','...www...','....g....','..g.g....','...gg.g..','....gg...')):
        for i,c in enumerate(r): c!='.' and dot(o,4+i,11+j,(255,255,255) if c=='w' else H('6a9455'))
    return o
def candle(k): o=cv(6,16); h=3+k*2; rect(o,1,15-h,5,15,LINEN[3]); rect(o,4,15-h,5,15,LINEN[1]); rect(o,2,12-h,4,14-h,FIRE[3]); dot(o,2,11-h,FIRE[4]); rect(o,0,15,6,16,LINEN[1]); return o
def m3():
    q=np.random.RandomState(7); C=[(f'c{i}',candle(q.randint(0,5)),int(x),int(y)) for i,(x,y) in enumerate(zip(q.randint(4,204,120),q.randint(14,108,120))) if not(74<x<136 and 34<y<96)]
    o=room(2,[('s1',RM.shelf(2),60,14),('s2',RM.shelf(9),146,14)]+C,False,('bed_2','hay_small','barrel','crate','stool','table_2','hearth'),(.86,.66,.86),.7)*.60; [glow(o,(56+c[2])*2,(54+c[3])*2-24,30,(255,190,110),.34) for c in C[::2]]; hero(o,320,250,'attack_right' if 'attack_right' in HERO else 'idle_right')
    for i,(a,c) in enumerate(((210,196),(420,176),(470,270),(180,290),(300,160))): put(o,S.figure(i,1.,1.),a,c,sh=False,flip=a>320)
    return o
def friend():
    """the shape of the one who came: from the owner's own drawing of him, seen from behind. Nobody says a name"""
    a=np.array(Image.open('/home/claude/proj/ConceptArt/final/a76bb326-365f-4665-810e-69a69cafcfa7.png').convert('RGB')).astype(int); h,w=a.shape[:2]; k=w/640.; a=a[int(20*k):int(292*k),int(274*k):int(428*k)]; bg=np.median(a[:20,:20].reshape(-1,3),0); m=(np.abs(a-bg).sum(2)>16).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=l==1+s[1:,4].argmax(); y=np.where(m.any(1))[0]; x=np.where(m.any(0))[0]; return m[y[0]:y[-1]+1,x[0]:x[-1]+1]
def m4():
    """the last evening: the tea is ready, and somebody stands in the open door. You only see the shadow"""
    o=room(0,[('cups',cups(),104,70)],True,('table_0','bed_0','drawers','stool'),(.92,.72,.78),.75)*.78; glow(o,320,110,200,(255,150,70),.35);
    m=friend(); h,w=m.shape; L=196
    for yy in range(L):
        sy=int((yy/L)*h); r=m[sy]; f=(1.15+(1-yy/L)*.75)*150/h; y=330-L+yy; xs=np.arange(int(-w/2*f),int(w/2*f)); k=np.clip((xs/f+w/2).astype(int),0,w-1); on=xs[r[k]]+322+int((L-yy)*.12); on=on[(on>116)&(on<524)]; o[y,on]=o[y,on]*.34+np.array((14,6,30))*.66
    o[:]=o[Y2,X2]; put(o,gardener('idle_down'),262,206); o[330:346,290:356]=np.array((40,34,80)); return o
# ---- the chapters of the letters
def clean(o,x0,y0,x1,y1,dy=14): o=o.copy(); o[y0:y1,x0:x1]=o[y0+dy:y1+dy,x0:x1]; return o
def paper(o,x,y,z=2,g=.6): l=cv(20,14); RD.letter(l,3,3,True,12,8,0,0); put(o,l,x,y,1.,z); g and glow(o,x,y-10,46,(255,226,170),g)
def c_emil(): o=clean(shot('sc_emil'),250,134,372,150,18); hero(o,232,232,'idle_right'); paper(o,274,222,1,.4); return o
def c_emil2(): o=clean(shot('sc_emil'),250,134,372,150,18); hero(o,262,250,'idle_right'); return o
def c_brothers(): o=clean(shot('sc_brothers'),362,158,458,176,22); people('npc_grandmother',330,232,o); hero(o,250,250); paper(o,366,238,1,.5); return o
def c_factory(): o=clean(shot('sc_aurelio'),210,126,436,146,-22); hero(o,262,232); paper(o,292,222,1,.5); return o
def c_king():
    o=clean(shot('sc_king'),286,146,352,156,40); hero(o,240,300,'idle_up'); paper(o,300,280,1,.55)
    for k,x,y in (('ashbound_warrior',110,240),('ashbound',540,220),('ashbound_warrior',500,330),('ashbound',70,330)): put(o,foe(k),x,y,1.,2,flip=x>320)
    return o
def c_road():
    o=shot('sc_road').copy(); o[:60]=o[60:120][::-1]
    for i,(k,x,y) in enumerate((('hollow_ghoul',120,150),('hollow_ghoul',530,170),('hollow_ghoul',470,320),('hollow_ghoul',90,320),('hollow_wanderer',320,190))):
        put(o,foe(k),x,y,1.,2,flip=x>320)
        if i==4: [ring(o,x,y-50,r,r*.7,(255,226,170),2,a) for r,a in((40,.9),(62,.6),(86,.35))]; glow(o,x,y-40,60,(255,216,150),.35)
    hero(o,230,270); return o
def c_office(): o=office(); reader(o,330,250); hero(o,300,330,'idle_up'); return o
def c_falls():
    o=shot('sc_fall1').copy()
    for yy in range(56,152): w=26; o[yy,302-w+4:302+w-4]=np.array((22,14,44)); o[yy,302-w:302-w+4]=(220,250,248); o[yy,302+w-4:302+w]=(220,250,248)      # the water goes aside like a curtain
    glow(o,302,128,56,(255,220,150),.8,60)
    for i in range(5): y=158+i*14; disc(o,302+(i%2)*16-8,y,17,6,(150,140,180)); disc(o,302+(i%2)*16-8,y-2,17,5,(190,182,214))
    hero(o,296,222,'idle_up'); return o
def c_garden(): o=garden(560,540); hero(o,300,240,'idle_up'); return o
def c_house(): o=garden(628,345); hero(o,322,330,'idle_up'); return o
def c_after(): o=garden(520,440); people('npc_oldwanderer',302,196,o); put(o,UF.orla(),430,262,flip=True); hero(o,372,300); return o
def w_seal():
    o=garden(628,560); disc(o,330,230,120,50,(120,26,44)); disc(o,330,230,112,45,(188,44,58)); ring(o,330,230,98,38,(255,150,110),4); put(o,seal(),330,250,1.,3,sh=False)
    for x,y in((262,222),(400,240),(350,206)): put(o,foe('ogre_raider'),x,y,1.,2,flip=x>330)
    hero(o,300,290,'idle_up'); s=cv(60,70); RD.stamp(s,(20,62),(34,22),1); put(o,s,330,300,1.,1,sh=False); return o
def w_lantern():
    o=night(628,560)*.6; l=garden(628,560); d=np.hypot((X2-320),(Y2-230)/.52); m=np.floor(np.clip(1.15-d/210,0,1)*4+B*.9)/4; o+=(l*1.02-o)*np.clip(m,0,1)[...,None]; ring(o,320,230,196,102,(255,236,180),3,.7)
    for x,y in((214,220),(430,250),(380,190)): put(o,np.rot90(foe('hollow_ghoul'),1),x,y,1.,2)
    for x,y in((60,130),(590,120),(570,320)): put(o,foe('hollow_ghoul'),x,y,1.,2,flip=x>320,tint=(.45,.42,.7))
    hero(o,320,250); lamp_(o,344,238); q=np.random.RandomState(3)
    for i in range(36): a=q.rand()*6.28; r=q.rand()**.5*180; x,y=int(320+math.cos(a)*r)//2*2,int(226+math.sin(a)*r*.5-q.rand()*30)//2*2; o[y:y+2,x:x+2]=(255,250,210)
    return o
if __name__=='__main__':
    L=[c_emil(),c_brothers(),c_factory(),c_king(),c_road(),c_office(),c_falls(),c_garden(),c_house(),c_after(),w_seal(),w_lantern(),m4(),s_reap(),s_flowers(),r_storm()]; W=Image.new('RGB',(4*484,4*274)); [W.paste(slim(o).resize((480,270)),(i%4*484,i//4*274)) for i,o in enumerate(L)]; W.save('/tmp/h/qs.png')
