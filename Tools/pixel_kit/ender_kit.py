"""The last boss, his sword, the broken scythe and the lost souls. The figure is built on the 2 x 2 pixel grid of the ogres from the
concept art of the owner (ConceptArt/final), face, sword, scythe and the cosmic form are drawn here."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art_pipeline'))
from void_kit import *
import px, figs
STL=C('2a2148','4c4274','7569a0','a59bc8','d2c8e6','f6f0fc'); BNE=C('4a3148','86606c','c49c94','ecd2b8','fff4e0'); AUR=C('3f1f86','7a42d8','b583ff','e6ccff','ffffff'); RAG=C('3c2450','6a4076','96609a','c08cba')
DEAD=C('1c1a2c','3a384e','666480','9896ae','cccada')
def sword(sc=1.,aura=True,k=0,cosmic=False):
    """the sword that felled Death: notched blade, a raven skull on the guard, a ring of thorns, torn ribbons. Point up"""
    w,h=int(120*sc),int(300*sc); o=cv(w,h); X0=60; P=lambda p:[(x*sc,y*sc) for x,y in p]; M=lambda p,s=False:pm(w,h,P(p),s); LN=lambda p,a,b=None:lm(w,h,P(p),max(1,a*sc),None if b is None else max(.8,b*sc)); Y,X=grid(o)
    bl=STL if not cosmic else [lerp(a,b,.55) for a,b in zip(STL,NEB)]
    for s in(-1,1): 
        m=M([(X0+s*18,206),(X0+s*31,206),(X0+s*33,232),(X0+s*28,240),(X0+s*30,256),(X0+s*24,248),(X0+s*20,232)]); ink(o,m,RAG[1]); ink(o,LN([(X0+s*23,206),(X0+s*25,226),(X0+s*24,246)],3,1)&m,RAG[2])
    q=np.hypot(X/sc-X0,Y/sc-182); m=(np.abs(q-29)<2.6)&(Y/sc<200); ink(o,m,BNE[1]); ink(o,(np.abs(q-28)<1.2)&(Y/sc<200),BNE[3]); [ink(o,M([(X0+math.cos(a)*30-math.sin(a)*3,182+math.sin(a)*30+math.cos(a)*3),(X0+math.cos(a)*42,182+math.sin(a)*42),(X0+math.cos(a)*30+math.sin(a)*3,182+math.sin(a)*30-math.cos(a)*3)]),BNE[2]) for a in(-.15,-.62,math.pi+.15,math.pi+.62,-1.02,math.pi+1.02)]; m=(q<26)&(Y/sc<196); ink(o,m,AUR[0]) if sc>.5 else None
    # blade
    B=[(X0,2),(X0-15,32),(X0-13,36),(X0-13,54),(X0-11,58),(X0-11,140),(X0-17,146),(X0-11,152),(X0-11,176),(X0-15,190),(X0+15,190),(X0+11,176),(X0+11,58),(X0+13,54),(X0+13,36),(X0+15,32)]; m=M(B); ink(o,m,bl[3]); ink(o,m&(X/sc>X0),bl[2]); ink(o,m&(np.abs(X/sc-X0)<4.6)&(Y/sc>26),bl[1]); ink(o,m&(np.abs(X/sc-X0-1)<2.2)&(Y/sc>30),bl[0]); e=m&~np.roll(m,1,1); ink(o,e,bl[5]); e=m&(X/sc>X0+8.5)&(Y/sc>30); ink(o,e,bl[4]); ink(o,M([(X0,2),(X0-15,32),(X0-4,28)]),bl[5]); ink(o,M([(X0,2),(X0+15,32),(X0+4,28)]),bl[3])
    r=rnd(4)
    for y in range(40,176,17): x=r.choice([-1,1])*r.uniform(5.5,9); ink(o,LN([(X0+x,y),(X0+x*.8,y+r.uniform(4,9))],1.1)&m,bl[1])
    if cosmic: s=m&(rnd(6).rand(h,w)<.05); o[s,:3]=(255,255,255)
    # guard, skull
    for s in(-1,1):
        ink(o,M([(X0+s*4,194),(X0+s*20,206),(X0+s*36,203),(X0+s*46,184),(X0+s*50,196),(X0+s*47,216),(X0+s*42,212),(X0+s*36,214),(X0+s*20,216),(X0+s*6,214)],True),BNE[2]); ink(o,LN([(X0+s*6,198),(X0+s*20,207),(X0+s*35,204),(X0+s*45,188)],1.6),BNE[4]); ink(o,LN([(X0+s*8,214),(X0+s*20,215),(X0+s*36,212),(X0+s*46,213)],1.8),BNE[1])
    ink(o,M([(X0,162),(X0-3,184),(X0-10,192),(X0+10,192),(X0+3,184)]),BNE[3]); ink(o,M([(X0,176),(X0-9,188),(X0,200),(X0+9,188)]),BNE[2]); ink(o,M([(X0,181),(X0-4,188),(X0,195),(X0+4,188)]),AUR[2])
    ink(o,M([(X0-11,198),(X0-7,191),(X0+7,191),(X0+11,198),(X0+9,208),(X0+4,216),(X0,230),(X0-4,216),(X0-9,208)],True),BNE[3]); ink(o,LN([(X0-6,193),(X0+5,193)],2),BNE[4]); [ink(o,M([(X0+s*2,203),(X0+s*8,200),(X0+s*8,208),(X0+s*3,210)],True),H('1a1030')) for s in(-1,1)]; ink(o,LN([(X0,212),(X0,227)],1.2),BNE[1])
    for y0,y1,a in((230,238,8),(238,244,11)): m=M([(X0-a,y0),(X0+a,y0),(X0+a-2,y1),(X0-a+2,y1)]); ink(o,m,BNE[2]); ink(o,m&(Y/sc<y0+2.2),BNE[4])
    m=M([(X0-6.5,244),(X0+6.5,244),(X0+6.5,276),(X0-6.5,276)]); ink(o,m,RAG[0]); ink(o,m&(X/sc<X0-3),RAG[1]); [ink(o,LN([(X0-6,y),(X0+6,y+5)],1.6)&m,RAG[2]) for y in(248,256,264,271)]
    m=M([(X0-9,274),(X0+9,274),(X0+9,279),(X0-9,279)]); ink(o,m,BNE[3]); ink(o,M([(X0,298),(X0-9,284),(X0-11,277),(X0+11,277),(X0+9,284)]),BNE[1]); ink(o,M([(X0,296),(X0-5,285),(X0,279),(X0+5,285)]),AUR[2]); ink(o,M([(X0,292),(X0-2.5,285),(X0,281)]),AUR[4])
    if aura:
        for s0,y0,y1,ph in((1,40,110,0),(-1,96,176,1.4)):
            q_=[]; Ys=np.linspace(y0,y1,90); xs=[X0+s0*math.sin((y-y0)/(y1-y0)*4.4+ph+k*.8)*17 for y in Ys]; t=np.linspace(0,1,90); wd=np.sin(t*math.pi)**.7*(3.6+1.3*np.sin(t*17+k))+.5; m=np.zeros((h,w),bool); m2=m.copy(); m3=m.copy()
            for x,y,u in zip(xs,Ys,wd): d=np.hypot(X/sc-x,(Y/sc-y)*.8); m|=d<u; m2|=d<u*.62; m3|=d<u*.25
            for i in(20,45,70): x,y=xs[i],Ys[i]; m|=M([(x-3,y+4),(x+s0*9*np.sign(math.sin(i)+.01),y-13),(x+3,y+3)])
            ink(o,m,AUR[1]); ink(o,m2,AUR[2]); ink(o,m3,AUR[3])
        r=rnd(9+k); [box(o,x*sc,y*sc,x*sc+max(1,2.6*sc),y*sc+max(1,2.6*sc),AUR[r.choice([1,2,3])]) for x,y in zip(X0+r.uniform(-34,34,12),r.uniform(20,190,12))]
    return o
def scythe_parts(sc=1.):
    """Death's scythe, broken in two: the blade part (with its last glow) and the end of the shaft. Both lie flat"""
    w,h=int(230*sc),int(110*sc); L=(-.4,-.9); P=lambda p:[(x*sc,y*sc) for x,y in p]; a=cv(w,h); M=lambda p,s=True:pm(w,h,P(p),s); LN=lambda p,q,b=None:lm(w,h,P(p),max(1,q*sc),None if b is None else max(.8,b*sc)); Y,X=grid(a)
    def shaft(o,p,br):
        m=LN(p,7); ink(o,m,RAG[0]); ink(o,LN([(x,y-1.6) for x,y in p],2.4),RAG[2]); 
        for t in(.12,.34,.56): x=p[0][0]+(p[-1][0]-p[0][0])*t; y=p[0][1]+(p[-1][1]-p[0][1])*t; ink(o,LN([(x-3,y),(x+4,y)],9.5),BNE[2]); ink(o,LN([(x-3,y-3),(x+4,y-3)],1.6),BNE[4])
        x,y=p[-1]; s=1 if p[-1][0]>p[0][0] else -1; [ink(o,M([(x-s*2,y-3+d*3),(x+s*l,y-3+d*3.2),(x-s*2,y+d*3)],False),c) for d,l,c in((0,9,BNE[3]),(1,5,BNE[2]),(2,11,BNE[3]))]
    shaft(a,[(66,40),(120,37),(172,36)],1)
    m=M([(66,30),(54,26),(34,34),(16,52),(4,78),(2,98),(14,80),(32,64),(52,54),(70,50)]); form(a,m,STL,9*sc,L,1.7,.56,.12,4); e=M([(64,49),(50,54),(32,64),(14,80),(2,98),(10,76),(28,58),(50,47)]); ink(a,e,STL[5]); ink(a,LN([(58,33),(38,41),(20,58),(10,76)],1.6)&m,STL[1])
    for x,y in((36,58),(22,68)): ink(a,M([(x-4,y+6),(x,y-4),(x+5,y+3)],False),(0,0,0)); a[M([(x-4,y+6),(x,y-4),(x+5,y+3)],False)]=0       # notches
    q=np.hypot(X/sc-68,Y/sc-38); ink(a,q<15,BNE[1]); ink(a,q<13.4,BNE[3]); ink(a,q<10.4,H('2a1c44')); ink(a,q<4.4,AUR[1]); ink(a,q<2.6,AUR[3]); [ink(a,LN([(68,38),(68+math.cos(t)*12,38+math.sin(t)*12)],1.6)&(q>4),BNE[2]) for t in np.arange(.4,6.3,1.047)]; [ink(a,M([(68+math.cos(t)*13-math.sin(t)*3,38+math.sin(t)*13+math.cos(t)*3),(68+math.cos(t)*25,38+math.sin(t)*25),(68+math.cos(t)*13+math.sin(t)*3,38+math.sin(t)*13-math.cos(t)*3)],False),BNE[2]) for t in(-1.57,-.9,-2.3)]
    for p in([(172,36),(150,40),(146,34)],[(40,38),(44,48),(38,54)]): ink(a,LN(p,1.2)&(a[...,3]>0),AUR[2])
    b=cv(int(130*sc),int(40*sc)); w,h=b.shape[1],b.shape[0]; P0=P
    def S(p): return lm(w,h,P0(p),7*sc)
    shaftp=[(112,20),(70,18),(22,19)]; ink(b,lm(w,h,P0(shaftp),max(1,7*sc)),RAG[0]); ink(b,lm(w,h,P0([(x,y-1.6) for x,y in shaftp]),max(1,2.4*sc)),RAG[2]); [(ink(b,lm(w,h,P0([(x-3,19),(x+4,19)]),max(1,9.5*sc)),BNE[2]),ink(b,lm(w,h,P0([(x-3,16),(x+4,16)]),max(1,1.6*sc)),BNE[4])) for x in(100,74,50)]; ink(b,pm(w,h,P0([(128,20),(116,12),(108,20),(116,28)]),False),BNE[3]); ink(b,pm(w,h,P0([(122,20),(116,16),(112,20),(116,24)]),False),AUR[2]); [ink(b,pm(w,h,P0([(24,16+d*3),(24-l,16+d*3.2),(24,19+d*3)]),False),c) for d,l,c in((0,11,BNE[3]),(1,6,BNE[2]),(2,9,BNE[3]))]
    return a,b
SOU=C('2c3450','4a5a7e','7088a4','9cc4cc','c8f0ee'); SKL=C('4c4a68','7a7a9c','a8a6c6','cfcce4','f2eefc')
def soul(sc=1.,k=0,flip=False):
    """a lost soul: a whole skull (nothing broken off) with a tail of cold smoke"""
    w,h=int(72*sc),int(112*sc); o=cv(w,h); P=lambda p:[(x*sc,y*sc) for x,y in p]; a=k*1.571; W=lambda y,q=1.:math.sin(a+y*.07)*5*q; LN=lambda p,u,b:lm(w,h,P(p),max(1,u*sc),max(.8,b*sc))
    for p,u,b,c in(([(34,30),(24+W(20),22),(22+W(8),10),(34+W(0),2)],8,1.4,0),([(32,30),(25+W(20),22),(25+W(8),12),(36+W(0),4)],4,1,1),([(24,52),(12+W(60),58),(6+W(50),48),(12+W(40),38)],5,1.2,1),([(50,56),(58+W(64),68),(54+W(80),80)],5,1.2,1),([(34,40),(24+W(60),58),(36+W(74),72),(26+W(90),90),(18+W(108),108)],22,1.6,0),([(36,42),(28+W(60),58),(38+W(74),72),(27+W(90),90),(19+W(106),106)],14,1.4,1),([(38,46),(32+W(60),60),(39+W(74),73),(29+W(90),88)],8,1.4,2),([(38,54),(36+W(64),64),(39+W(74),74),(31+W(88),86)],3.4,1,3)): ink(o,LN(p,u,b),SOU[c])
    y0=math.sin(a)*1.5; Q=lambda p:P([((x-44)*.96-(y-36)*.16+44,(y-36)*.98+(x-44)*.16+36+y0) for x,y in p]); m=pm(w,h,Q([(43,14),(32,17),(26,27),(28,39),(33,46),(38,53),(43,66),(48,66),(52,53),(57,46),(62,37),(62,26),(55,17)])); form(o,m,SKL,13*sc,(-.5,-.85),1.7,.56,.05,3)
    for p in([(30,34),(35,30),(41,33),(42,41),(38,46),(32,43)],[(50,38),(53,31),(59,31),(60,38),(56,44),(51,45)]): ink(o,pm(w,h,Q(p)),H('10122a'))
    ink(o,pm(w,h,Q([(45,42),(43,49),(47,49)]),False),SKL[0]); ink(o,pm(w,h,Q([(40,53),(45,55),(50,53),(48,64),(45,69),(42,64)]),False),SOU[3]); ink(o,pm(w,h,Q([(42,56),(45,57),(48,56),(46.5,63),(45,65),(43.5,63)]),False),SOU[4]); [ink(o,lm(w,h,Q(p),max(1,1.5*sc)),SKL[0]) for p in([(48,14),(46,20),(51,24),(49,29)],[(51,24),(57,26)])]
    ink(o,lm(w,h,Q([(30,32),(35,28.5),(41,31)]),max(1,1.4*sc)),SKL[1]); r=rnd(k+2); [box(o,x*sc,y*sc,x*sc+max(1,3*sc),y*sc+max(1,3*sc),SOU[r.choice([2,3])]) for x,y in((60,6),(66,58),(8,66),(62,86),(12,100),(46,98))]
    return o[:,::-1].copy() if flip else o
# ------------------------------------------------------------------ the figure
FACE={'down':(26,10,('HHHHHHH','HHSSSHH','HSSSSSH','HBBSBBH','SEeSeES','SSSNSSs','.SSSSs.','.sMMMs.','..sss..')),'right':(0,0,())}
SK=C('5c4866','9c8098','d4bcc4','f4e6e4'); HAIR=C('0c0a18','171428','282340','3c3560')
def base(v,ht=168):
    n='final_boss_'+v; F=figs.F[n]; figs.F[n+'x']=(F[0],F[1],F[2],ht,46,F[5],F[6]); i,m,p=figs.cut(n+'x'); return px.down(i.astype(np.int32),m,16,p,.44)
def masks(a):
    c=a[...,:3].astype(int); on=a[...,3]>0; r,g,b=c[...,0],c[...,1],c[...,2]; L=px.lab(a[...,:3])[...,0]; gold=on&(r-b>22)&(L>34); skin=on&(L>62)&(np.abs(r-b)<34)&(r>150)&~gold; pur=on&(b-g>26)&~gold&~skin&(L>14); return on,gold,skin,pur,L
def lift(a,m,R,t,L): 
    for k,c in enumerate(R): a[m&(np.digitize(L,t)==k),:3]=c
ARMR=C('131024','211b3a','342c58','4d437c','6e62a4','9a8ecb'); CLO=C('241048','3c1c72','5c2f9e','8048c6','a870e4'); GOLD=C('6b4048','a87450','dcae6c','fbe0a0')
def ender(v,cosmic=False,seed=4):
    a=base(v); on,gold,skin,pur,L=masks(a); h,w=a.shape[:2]; Y,X=grid(a); o=a.copy()
    lift(o,on&~gold&~skin&~pur,ARMR,(7,13,19,26,36),L); lift(o,pur,CLO,(17,24,31,38),L); lift(o,gold,GOLD,(48,58,68),L)
    top=Y<h*.115 if v!='pose' else (Y<h*.105)&(X<w*.62)
    stone=on&top; lift(o,stone&~gold,VST[1:],(8,16,26,38),L)
    face(o,v,cosmic)
    if not cosmic: rim(o,H('8f82c8'),1,0,.35); rim(o,H('b9aee6'),0,1,.35); return o
    N=nebula(h,w,seed+7); dark=on&~gold&~skin; f=np.clip((L-6)/34.,0,1); q=o.copy(); n=fbm(h,w,11,seed); v_=np.where(pur|(top),n*.75+f*.50+.12,n*.70+f*.42-.24); q[dark,:3]=ramp_at(NEB[:5],v_,bayer(h,w),.6)[dark]; s=dark&(rnd(seed).rand(h,w)<.014); q[s,:3]=(255,255,255); q[gold,:3]=np.array(ramp_at([H('a26cf0'),H('dcb8ff'),H('fff6ff')],(L-34)/40.))[gold]
    face(q,v,True); veins(q,v,on&~top,seed); rim(q,H('c79cff'),1,0,.8); rim(q,H('c79cff'),-1,0,.55); rim(q,H('f0deff'),0,1,.6); return q
def veins(o,v,m,seed,n=7):
    """light under the skin: long thin branches from the heart to hands, head and feet"""
    r=rnd(seed); h,w=o.shape[:2]; cx={'down':.47,'right':.55,'up':.47,'pose':.36}[v]*w; cy=h*.33; c=(H('fff8ff'),H('e2c4ff'),H('b27cff')); D=np.zeros((h,w),int)
    def go(x,y,an,l,lev):
        x0=an
        for k in range(l):
            X,Y=int(round(x)),int(round(y))
            if 0<=X<w and 0<=Y<h and m[Y,X] and (D[max(0,Y-1):Y+2,max(0,X-1):X+2]>0).sum()<4: o[Y,X,:3]=c[min(2,lev+(k>l*.45)+(k>l*.8))]; D[Y,X]=1
            if k>4 and r.rand()<.11 and lev<2: go(x,y,an+r.choice([-1,1])*r.uniform(.6,1.1),int(l*.45),lev+1)
            an+=(x0-an)*.25+r.uniform(-.45,.45); x+=math.cos(an); y+=math.sin(an)
    for an,l in((-1.57,.16),(2.6,.26),(.55,.26),(1.85,.52),(1.32,.52),(2.2,.34),(.95,.34)): go(cx+math.cos(an)*2,cy+math.sin(an)*2,an,int(h*l),0)
    X,Y=int(cx),int(cy); o[Y-1:Y+2,X,:3]=255; o[Y,X-1:X+2,:3]=255
FD=('hhhHHhh','hHSSSHh','HSSSSSH','HBBSBBH','SEESEES','sSSNSSs','.sSMSs.','..sss..'); FR=('hhHHH.','hHHSSS','hHSSSS','hHSBBS','hHSSEE','hHsSSS','.HssSM','..Hss.')
FP=('hhHHH.','hHSSSS','HSSSSS','HSBSBB','HSESEE','HsSSNS','.sSSM.','..ss..')
def face(o,v,cosmic):
    if v=='up': return
    x0,y0,R={'down':(23,10,FD),'right':(16,11,FR),'pose':(25,11,FP)}[v]; C_={'H':HAIR[1],'h':HAIR[2],'S':SK[2],'s':SK[1],'B':HAIR[1],'E':AUR[2],'N':SK[1],'M':SK[0]}
    if cosmic: C_.update(H=NEB[1],h=NEB[2],S=H('b49ae8'),s=H('7d62c8'),B=NEB[1],E=H('ffffff'),N=H('8f74d8'),M=NEB[1])
    c=o[y0-1:y0+14,max(0,x0-4):x0+12]; q=(c[...,3]>0)&(c[...,0]>120)&~((c[...,0].astype(int)-c[...,2]>35)&(np.mgrid[0:c.shape[0],0:c.shape[1]][0]>9)); c[q,:3]=np.array(HAIR[1] if not cosmic else NEB[1]).astype(int)
    for y,r in enumerate(R):
        for x,c in enumerate(r):
            if c!='.' and 0<=x0+x<o.shape[1]: o[y0+y,x0+x]=(*np.array(C_[c]).astype(int),255)
def big(o,z): return np.repeat(np.repeat(o,z,0),z,1)
def turn(o,deg,z=1.):
    """turned picture with hard pixels, big enough to hold it"""
    h,w=o.shape[:2]; d=int(math.hypot(h,w)*z)+4; M=cv2.getRotationMatrix2D((w/2,h/2),deg,z); M[:,2]+=(d/2-w/2,d/2-h/2); return cv2.warpAffine(o,M,(d,d),flags=cv2.INTER_NEAREST)
if __name__=='__main__':
    W=cv(520,330); W[:]=(92,82,140,255); x=6
    for cs in(0,1):
        x=6
        for v in('down','right','up','pose'): a=ender(v,cs); over(W,a,x,92-a.shape[0]+cs*96); x+=a.shape[1]+8
    x=6
    for k in range(4): over(W,soul(.32,k),x,200); x+=30
    over(W,sword(.30),200,190); over(W,sword(.30,cosmic=True),240,190); a,b=scythe_parts(.45); over(W,a,290,200); over(W,b,400,210); over(W,sword(.95),400,0) if 0 else None
    Image.fromarray(W[...,:3]).resize((520*4,330*4),0).crop((0,0,2080,1320)).save('/tmp/wd/e.png')
    W=cv(640,320); W[:]=(46,40,72,255); over(W,sword(1.),10,10); a,b=scythe_parts(1.); over(W,a,150,20); over(W,b,170,140); [over(W,soul(1.5,k),380+k*120,20) for k in range(2)]; over(W,guardian(1.4),150,170); over(W,throne(1.)[:,:],270,140); Image.fromarray(W[...,:3]).resize((1920,960),0).save('/tmp/wd/e2.png')
