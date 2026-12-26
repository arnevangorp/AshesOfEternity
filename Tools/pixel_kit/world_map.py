"""Draws the world map: 5 islands in one picture of 640 x 360. Shown 1:1 it is the whole map, shown 2:1 one island fills the screen.
Writes Game/assets/maps and Game/data/world.json. Run: python3 world_map.py"""
import os, json
from map_kit import *
GAME=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game'); OUTM=GAME+'/assets/maps'; os.makedirs(OUTM,exist_ok=True)
W0,H0=640,360; yy,xx=np.mgrid[0:H0,0:W0]
def pn(s,seed,w=W0,h=H0):
    a=rnd(seed).rand(h//s+5,w//s+5).astype(np.float32); b=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); return b[s:s+h,s:s+w]
def smooth(P,n=14):
    P=[P[0]]+list(P)+[P[-1]]; o=[]
    for a,b,c,d in zip(P,P[1:],P[2:],P[3:]):
        a,b,c,d=map(np.array,(a,b,c,d))
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return o+[np.array(P[-1],float)]
def stroke(P,w):
    z=np.zeros((H0,W0),np.uint8); q=(np.array(smooth(P))*16).astype(np.int32); cv2.polylines(z,[q.reshape(-1,1,2)],False,1,w,cv2.LINE_8,4); return z>0
def blob(P,seed,amp=5):
    z=np.zeros((H0,W0),np.uint8); cv2.fillPoly(z,[np.array(smooth(P+[P[0]],10),np.int32)],1); d=cv2.distanceTransform(z,cv2.DIST_L2,5)-cv2.distanceTransform(1-z,cv2.DIST_L2,5); m=(d+(pn(16,seed)-.5)*amp*2+(pn(6,seed+1)-.5)*amp*1.1)>0
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); return l==1+np.argmax(s[1:,4])
def below(m,h):
    d=np.zeros(m.shape,int); a=m.copy()
    for k in range(1,h+1): a=np.roll(m,k,0); d[(d==0)&a&~m]=k
    return d
C=np.zeros((H0,W0,3),np.uint8)
def put(m,c): C[m]=c
def dark(m,f=.72,c=(30,22,70)): C[m]=(C[m]*f+np.array(c)*(1-f)).astype(np.uint8)
def cliff(m,h,rk,seed,lava=False):
    hh=(h+(pn(5,seed)-.5)*5).astype(int); d=below(m,h+3); face=(d>0)&(d<=hh); col=(pn(7,seed+3)[0:1].repeat(H0,0)*.6+pn(3,seed+4)*.25+pn(9,seed+9)*.3); q=d/h
    put(face,rk[2]); put(face&(col>.62),rk[3]); put(face&(col<.50),rk[1]); put(face&(q>.62)&(col<.62),rk[1]); put(face&(q>.62)&(col<.46),rk[0]); put(face&(d<=2),rk[1]); put(face&(d==3)&(col>.5),rk[4]); vert=(np.roll(col,1,1)-col); put(face&(vert>.035)&(d>2),rk[4 if h>9 else 3]); put(face&(vert<-.045)&(d>2),rk[0]); return face,d
def ground(m,g,seed,rim=True):
    n=pn(26,seed)*.6+pn(11,seed+1)*.4; put(m,g[2]); put(m&(n<.42),g[1]); put(m&(n>.60),tuple(int(a*.55+b*.45) for a,b in zip(g[2],g[3]))); a=rnd(seed).rand(H0,W0); t=(a<.045)&m; put(t,g[3]); put(m&(a>.965),g[1]); put(m&(a>.994),g[4])
    e=m&~np.roll(m,-1,0); put(e,g[3]); put(np.roll(e,1,0)&m&(a>.4),g[1]) if 0 else None; e=m&~np.roll(m,1,0); put(e,g[1]); e=m&(~np.roll(m,1,1)|~np.roll(m,-1,1)); put(e&(a>.4),g[1])
def sea():
    n=pn(64,1)*.42+pn(24,2)*.33+pn(9,3)*.17+pn(3,5)*.08; s=ramp('1a2c58','1f3a68','264a78','2f5f8c'); C[:]=s[1]; put(n<.40,s[0]); put(n>.60,s[2]); r=rnd(4)
    for _ in range(520):
        x,y=r.randint(W0),r.randint(H0); L=r.randint(3,9); c=s[min(3,(n[y,x]>.4)+(n[y,x]>.6)+1)]; C[y,x:x+L]=c; 
        if L>6: C[max(0,y-1),x+2:x+L-2]=c
def shore(land):
    z=land.astype(np.uint8); d=cv2.distanceTransform(1-z,cv2.DIST_L2,5)+(pn(8,77)-.5)*3
    w=ramp('28507f','2f6c96','3f8fae'); o=~land; put(o&(d<15),w[0]); put(o&(d<9),w[1]); put(o&(d<4.5),w[2]); put(o&(d<1.6),WATER[5]); put(o&(d>5.4)&(d<6.4)&(pn(6,78)>.45),WATER[3]); put(o&(d>11)&(d<11.9)&(pn(7,79)>.56),WATER[2])
props=[]
def P(s,x,y,flip=False,sh=True): props.append((y,s,x,flip,sh))
LAVA=(FIRE[1],FIRE[2],FIRE[3],FIRE[4]); BLUE=(WATER[1],WATER[2],WATER[4],WATER[5]); GH=(H('216a86'),TEAL[1],TEAL[2],TEAL[3]); LIL=(H('5a4aa8'),H('7a70d0'),H('b8a8f0'),H('f4ecff'))
def river(PT,w,c,land,faces,seed):
    m=stroke(PT,w); g=m&land; rim=stroke(PT,w+2)&land&~m; r=rnd(seed).rand(H0,W0); f=np.zeros_like(m)
    dark(rim,.55); put(g,c[0]); put(g&(pn(5,seed)>.5),c[1]); put(g&(r<.05),c[2]); e=g&~np.roll(m,1,1); put(e,c[2] if c is LAVA else c[1]); return m
def falls(m,face,d,c,seed):
    f=m&face; cols=rnd(seed).rand(W0); put(f,c[1]); v=cols[None].repeat(H0,0); put(f&(v>.45),c[2]); put(f&(v>.78),c[3]); put(f&(v<.2),c[0]); put(f&(d<=1),c[3]); foot=f&~np.roll(f,-1,0); f2=np.roll(foot,1,0)|np.roll(foot,2,0); b=cv2.dilate(f2.astype(np.uint8),np.ones((2,5),np.uint8))>0; put(b&(rnd(seed+1).rand(H0,W0)>.25),c[3]); return f
def island(cfg):
    ox,oy=cfg['at']; L=lambda q:[(a+ox,b+oy) for a,b in q]; s=cfg['seed']; g,rk,pt=cfg['g'],cfg['rk'],cfg['path']; m=blob(L(cfg['shape']),s,5); 
    cf,cd=cliff(m,16,rk,s); ground(m,g,s); cl=[(cf,cd)]; up=np.zeros_like(m); block=np.zeros_like(m)
    for i,(q,h) in enumerate(cfg.get('high',[])):
        t=blob(L(q),s+20+i,3)&cv2.erode(m.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool); f,d=cliff(t,h,rk,s+30+i); f&=True; ground(t,g,s+40+i); sd=below(t|f,3)>0; dark(sd&m,.7); cl.append((f,d)); block|=f; up|=t
    wat=np.zeros_like(m)
    for i,(q,w,c) in enumerate(cfg.get('rivers',[])):
        r=river(L(q),w,c,m,cl,s+60+i); wat|=r&m
        for f,d in cl: 
            ff=falls(stroke(L(q),w),f,d,c,s+70+i)
    rd=np.zeros_like(m); dotm=np.zeros_like(m)
    for q,kind in cfg['roads']:
        r=stroke(L(q),4 if kind=='main' else 3)&(m)
        if kind=='main': dark(stroke(L(q),6)&m&~r&~rd,.72)
        if kind=='dots':
            z=np.zeros_like(m); qq=np.array(smooth(L(q),40)); dd=np.r_[0,np.cumsum(np.hypot(*np.diff(qq,axis=0).T))]
            for k in np.arange(3,dd[-1]-2,6): j=np.searchsorted(dd,k); x,y=qq[j]; z[int(y):int(y)+2,int(x):int(x)+3]=1
            put(z,pt[3]); keepdots=r; dotm|=r; continue
        rd|=r; a=rnd(s+5).rand(H0,W0); put(r,pt[2]); put(r&(a<.20),pt[1]); put(r&(a>.86),pt[3]); put(r&~np.roll(r,1,0),pt[3]); put(r&~np.roll(r,-1,0),pt[1])
        st=r&block; put(st&(yy%3==0),pt[3]); put(st&(yy%3==1),pt[2]); put(st&(yy%3==2),pt[0])
    # bridges where a road crosses water
    x=rd&wat; n,lb,sts,_=cv2.connectedComponentsWithStats(cv2.dilate(x.astype(np.uint8),np.ones((3,3),np.uint8))); wd=cfg.get('bridge',WOOD)
    br=cv2.dilate(x.astype(np.uint8),np.ones((3,7),np.uint8))>0; br&=cv2.dilate(rd.astype(np.uint8),np.ones((3,3),np.uint8))>0; put(br,wd[2]); put(br&(xx%3==0),wd[1]); put(br&~np.roll(br,1,0),wd[4]); put(br&~np.roll(br,-1,0),wd[4]); dark(np.roll(br,2,0)&~br&wat,.6)
    keep=cv2.dilate((rd|wat|block|dotm).astype(np.uint8),np.ones((5,7),np.uint8))>0
    for (px,py) in cfg['nodes']: keep|=(np.abs(xx-px-ox)<9)&(np.abs(yy-py-oy)<8)
    for q in cfg['props']:
        sp,x,y=q[:3]; h,w=sp.shape[:2]; P(sp,x+ox,y+oy,len(q)>3 and q[3]); keep|=(np.abs(xx-x-ox)<w/2+3)&(yy>y+oy-h*(1.05 if h>45 else .62))&(yy<y+oy+9)
    r=rnd(s+9); dn=pn(22,s+50); inner=cv2.erode(m.astype(np.uint8),np.ones((7,7),np.uint8))>0; taken=[]; edge=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)
    for _ in range(5200):
        x,y=r.randint(ox,ox+240),r.randint(oy,oy+175)
        if not(0<=x<W0 and 0<=y<H0) or not inner[y,x] or keep[y,x]: continue
        if keep[max(0,y-9):y+1,max(0,x-3):x+4].any(): continue
        pr=1 if dn[y,x]>.49 else .12
        if edge[y,x]<13: pr=max(pr,.5)
        if r.rand()>pr*cfg.get('dense',1) or any(abs(a-x)<5.5 and abs(b-y)<3.6 for a,b in taken): continue
        taken.append((x,y)); T=cfg['trees'](r,x-ox,y-oy,dn[y,x]); T is not None and P(T,x,y,r.rand()<.5)
    for _ in range(160):
        x,y=r.randint(ox,ox+240),r.randint(oy,oy+175)
        if 0<=x<W0 and 0<=y<H0 and inner[y,x] and not keep[y,x]: c=cfg['fl'][r.randint(len(cfg['fl']))]; C[y,x]=c; (r.rand()<.5) and C.__setitem__((y,min(W0-1,x+2)),c); (r.rand()<.4) and C.__setitem__((y-1,min(W0-1,x+1)),c)
    for _ in range(26):
        x,y=r.randint(ox,ox+240),r.randint(oy,oy+175)
        if 0<=x<W0-6 and 0<=y<H0 and inner[y,x] and not keep[y,x]: w,h=r.randint(3,6),r.randint(2,5); C[y-h:y,x:x+w]=rk[2]; C[y-h:y-h+1,x:x+w]=rk[4]; C[y-h:y,x:x+1]=rk[3]; C[y-h+1:y,x+w-1:x+w]=rk[1]
    return m
PINES=[pine(i) for i in range(6)]; LEAFS=[leaf(i) for i in range(6)]
AG=ramp('33233e','473046','5f3f52','7d5560','a87468'); AP=ramp('33233c','6d4a5a','a27468','cf9f86'); HG=ramp('232c4c','34466a','466078','5f7f8c','8db0ae'); HP=ramp('3a3f64','747ba0','a3abc4','d2dae4')
GG=ramp('5a6a48','849050','a7a458','cdbd68','f0df98'); GR=ramp('5a4468','86688a','b0909c','d2b4aa','f4e0c4'); GP=ramp('8a6a6e','c2a08e','e8d2b0','fff2d4'); GL=ramp('6d5a4a','a3743f','d49a45','f0c55c','fff0a4'); GL2=ramp('4c5f4a','6d8450','94a856','c0c868','eeeaa0'); BL=ramp('7c5a86','b87aa6','e2a4c2','f8cede','fff0f4')
VG=ramp('241f4a','322b60','423a78','5d5096','8a78bc'); VR=ramp('231c46','3a2f66','574a8a','7d6cb0','b0a0da'); VP=ramp('3b3068','8073b0','b3a5d6','e2d8f4'); VPN=ramp('1b1a42','272a5a','353c72','4c5690','7c86ba')
ap=ramp('33233c','4a2f40','7a3f46','c25a4a','f0924e'); GLS=[leaf(i,GL) for i in range(4)]; GLT=[leaf(i+4,GL2) for i in range(4)]; BLS=[leaf(i+8,BL) for i in range(4)]; WS=[wist(i) for i in range(6)]; VPS=[pine(i,VPN) for i in range(5)]; HPS=[pine(i,ramp('1d2546','2b3c60','3c5678','547890','86aab0')) for i in range(4)]; DS=[dead(i) for i in range(3)]; DA=[dead(i,ramp('20182c','3a2a40','6a4854')) for i in range(3)]; AS=[leaf(i,ap) for i in range(3)]
t_iron=lambda r,x,y,n:(PINES if n>.56 or r.rand()<.35 else LEAFS)[r.randint(6)]
t_ash=lambda r,x,y,n:(spikes() if r.rand()<.35 else DA[r.randint(3)] if r.rand()<.6 else AS[r.randint(3)])
t_hol=lambda r,x,y,n:(HPS[r.randint(4)] if n>.56 else DS[r.randint(3)])
t_gil=lambda r,x,y,n:(GLS if r.rand()<.4 else GLT if r.rand()<.65 else BLS)[r.randint(4)]
t_vei=lambda r,x,y,n:(WS[r.randint(6)] if r.rand()<.55 else VPS[r.randint(5)])
shape=[(18,40),(48,12),(100,4),(150,10),(196,6),(222,36),(214,74),(226,104),(196,136),(150,140),(112,150),(70,140),(30,146),(6,112),(16,76)]
IS={
'ironfang':dict(at=(6,8),seed=11,g=GRASS,rk=ROCK,path=DIRT[1:],shape=[(14,46),(30,20),(66,8),(104,12),(134,4),(176,6),(212,18),(220,46),(212,74),(214,100),(192,126),(168,140),(128,138),(104,148),(62,144),(26,146),(8,124),(18,98),(8,74)],trees=t_iron,fl=(LINEN[3],LILAC[2],LILAC[3]),
 high=[([(20,34),(52,16),(100,8),(112,24),(100,40),(60,48),(24,50)],11),([(140,20),(168,10),(204,12),(216,34),(208,58),(170,62),(138,50)],13)],
 rivers=[([(92,26),(94,42),(98,60),(110,76),(112,96),(108,116),(116,134),(118,160)],6,BLUE)],
 roads=[([(42,122),(62,130),(84,124),(92,121)],'main'),([(92,121),(80,108),(62,100),(56,88)],'main'),([(56,88),(60,72),(76,68)],'main'),([(76,68),(92,72),(116,80),(134,82)],'main'),([(134,82),(150,94),(144,112),(142,120)],'main'),([(142,120),(158,124),(174,116),(182,102)],'main'),([(182,102),(196,90),(194,78),(180,72)],'main'),([(180,72),(177,62),(177,52)],'main'),([(76,68),(58,56),(62,42),(72,36)],'dots')],
 nodes=[(42,122),(92,121),(56,88),(76,68),(134,82),(142,120),(182,102),(180,72),(177,52),(72,36)],
 props=[(gorath(),177,50),(ogre(),40,48),(circle(),78,34),(hut(),34,112),(mill(),28,140),(hut(),52,142),(ruin(),90,113),(ruin(),82,142,True),(quarry(),36,86),(ogrehut(),92,62),(ogrehut(),72,60,True),(fire(.7),82,82),(cave(),134,76),(swords(),146,138),(camp(),182,126)]),
'ashen':dict(at=(402,8),seed=22,g=AG,rk=AR,path=AP,shape=[(20,42),(34,14),(70,2),(112,8),(150,4),(196,10),(226,34),(220,62),(230,92),(218,126),(188,142),(150,138),(116,150),(78,146),(48,132),(36,110),(40,90),(18,72)],trees=t_ash,dense=.9,fl=(FIRE[1],FIRE[2],AG[4]),bridge=ramp('241a33','382742','6a4a56','a3757a','cfa08e'),
 high=[([(24,30),(60,12),(120,8),(140,26),(124,48),(70,54),(26,50)],12),([(150,22),(180,12),(212,20),(216,46),(196,62),(158,58),(146,40)],13)],
 rivers=[([(84,46),(82,66),(98,82),(94,104),(108,122),(106,160)],6,LAVA),([(140,60),(150,76),(170,84),(204,84),(230,96)],5,LAVA)],
 roads=[([(56,122),(68,126),(80,116)],'main'),([(80,116),(74,104),(54,98),(46,84)],'main'),([(46,84),(56,74),(66,76),(84,86),(124,92)],'main'),([(124,92),(134,106),(126,122),(138,128)],'main'),([(138,128),(158,130),(176,120)],'main'),([(176,120),(198,118),(206,104)],'main'),([(206,104),(190,84),(196,74)],'main'),([(196,74),(186,70),(182,60),(182,54)],'main'),([(206,104),(214,88),(216,74)],'dots')],
 nodes=[(56,122),(80,116),(46,84),(124,92),(138,128),(176,120),(206,104),(196,74),(182,54),(216,74)],
 props=[(volcano(),82,56),(magma(),182,52),(cave(FIRE,AR),124,84),(forge(),62,112),(forge(),84,142,True),(ruin(AR),156,120),(spikes(),134,138),(cave(FIRE,AR),190,138),(forge(),164,106),(ruin(AR),46,74)]),
'hollow':dict(at=(206,102),seed=33,g=HG,rk=ramp('24284c','3a4270','58648e','7f8db0','b8c8d8'),path=HP,shape=[(30,92),(52,72),(48,46),(74,14),(112,2),(152,10),(176,38),(174,62),(200,80),(206,104),(180,122),(168,142),(130,150),(104,160),(74,150),(56,130),(34,118)],trees=t_hol,dense=1.3,fl=(TEAL[2],TEAL[1],HG[4]),
 high=[([(76,22),(110,8),(148,16),(154,40),(146,56),(112,60),(78,56),(70,40)],13)],
 rivers=[([(80,30),(74,54),(78,76),(94,92),(126,88),(150,98),(186,98),(208,112),(212,130)],8,GH),([(94,92),(88,112),(92,134),(94,168)],7,GH)],
 roads=[([(46,110),(56,118),(70,122)],'main'),([(70,122),(74,104),(60,86),(56,72)],'dots'),([(70,122),(84,128),(108,124),(122,114)],'main'),([(122,114),(142,120),(160,132)],'main'),([(160,132),(178,124),(188,112),(180,96),(182,84)],'main'),([(182,84),(170,74),(152,74),(134,76)],'main'),([(134,76),(114,74),(112,66),(112,56)],'main')],
 nodes=[(46,110),(68,121),(104,125),(128,115),(160,131),(188,110),(180,82),(140,75),(112,56),(56,72)],
 props=[(azrael(),112,54),(ferry(),50,104),(graves(),86,146),(bones(),134,136),(ghostfire(),92,76),(ghostfire(),130,66),(circle(HR,TEAL[2]),56,70),(ghostfire(),102,144),(ruin(HR),160,40),(ghostfire(),146,114),(ruin(HR),160,122),(graves(),168,64),(ghostfire(),108,114)]),
'gilded':dict(at=(6,186),seed=44,g=GG,rk=GR,path=GP,shape=[(16,50),(36,18),(70,6),(100,16),(134,4),(178,4),(206,22),(208,50),(222,78),(214,112),(224,132),(196,146),(158,138),(130,150),(92,142),(56,152),(18,144),(6,112),(18,82)],trees=t_gil,dense=1.0,fl=(LINEN[3],BL[2],GOLD[3]),bridge=MB,
 high=[([(120,24),(150,10),(204,12),(218,38),(206,60),(160,64),(118,54)],13),([(22,30),(54,12),(92,12),(100,32),(80,48),(30,50)],10)],
 rivers=[([(60,40),(62,60),(84,76),(110,84),(116,106),(108,124),(112,160)],6,BLUE)],
 roads=[([(34,122),(56,130),(76,120)],'main'),([(76,120),(66,102),(42,92),(34,82)],'main'),([(34,82),(48,72),(72,64),(92,62)],'main'),([(92,62),(104,72),(122,78),(136,88)],'main'),([(136,88),(144,102),(134,118),(144,128)],'main'),([(144,128),(168,130),(190,118)],'main'),([(190,118),(206,104),(196,88),(182,80)],'main'),([(182,80),(170,74),(166,64),(166,54)],'main'),([(34,82),(26,64),(36,46),(48,38)],'dots')],
 nodes=[(34,122),(76,120),(34,82),(92,62),(136,88),(144,128),(190,118),(182,80),(166,54),(48,38)],
 props=[(immortal(),166,52),(temple(),64,34),(field(0),44,146),(hut(ramp('6a3a44','9a5048','c4704e','e89a66','f8c890')),28,114),(hut(ramp('6a3a44','9a5048','c4704e','e89a66','f8c890')),52,116),(glasshouse(),80,90),(temple(),38,74),(orrery(),154,92),(fountain(),156,116),(field(1),192,140),(temple(),94,140),(temple(),200,86)]),
'shadows':dict(at=(402,186),seed=55,g=VG,rk=VR,path=VP,shape=[(34,48),(54,16),(92,8),(122,18),(156,4),(204,8),(226,34),(216,64),(228,96),(214,130),(180,146),(146,138),(108,152),(66,146),(28,148),(14,122),(34,98),(20,76)],trees=t_vei,dense=.9,fl=(LILAC[2],LILAC[3],H('b8a8f0')),bridge=SR,
 high=[([(136,26),(160,12),(208,14),(218,40),(206,62),(164,64),(134,52)],13),([(24,34),(52,14),(98,14),(104,34),(84,52),(32,52)],10)],
 rivers=[([(84,38),(88,58),(104,74),(98,96),(112,112),(110,160)],6,LIL)],
 roads=[([(30,120),(52,130),(78,122)],'main'),([(78,122),(72,104),(48,96),(36,84)],'main'),([(36,84),(54,72),(78,78),(116,84),(132,82)],'main'),([(132,82),(146,96),(134,112),(142,124)],'main'),([(142,124),(166,132),(190,120)],'main'),([(190,120),(208,106),(196,92),(178,86)],'main'),([(178,86),(172,76),(176,64),(176,56)],'main'),([(36,84),(20,66),(38,48),(54,40)],'dots')],
 nodes=[(30,120),(78,122),(36,84),(66,74),(132,82),(142,124),(190,120),(178,86),(176,56),(54,40)],
 props=[(cathedral(),176,54),(moongate(),68,38),(wist(3,True),62,94),(wist(7,True),130,144),(ruin(SR),88,114),(hut(SR),36,114),(hut(SR),44,144),(crystals(),146,80),(crystals(2),200,136),(ruin(SR),38,74),(wist(9,True),164,116),(ruin(SR),160,143),(crystals(4),208,84)]),
}
def fix(c): 
    c['shape']=[(a,b) for a,b in c['shape']]; return c
sea(); masks={}; land=np.zeros((H0,W0),bool); keepC=C.copy()
for k in ('ironfang','ashen','hollow','gilded','shadows'): masks[k]=island(fix(IS[k]))
# shore under the cliffs: draw on the sea copy, then put the land back
top=(C!=keepC).any(2); top=cv2.morphologyEx(top.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))>0; L=C.copy(); C[:]=keepC; shore(top)
r=rnd(8)
for _ in range(34):
    x,y=r.randint(4,W0-12),r.randint(6,H0-4)
    if not cv2.dilate(top.astype(np.uint8),np.ones((9,9),np.uint8))[y,x]: w,h=r.randint(4,10),r.randint(4,10); q=rock(w*2,h*2,r.randint(99),False)[::2,::2]; hh,ww=q.shape[:2]; paste(C,q,x,y-hh); C[min(H0-1,y),max(0,x-1):x+ww+1]=WATER[5]; C[min(H0-1,y+1),x+1:x+ww+2]=WATER[2]
C[top]=L[top]
route=[('ironfang',(200,112)),('ashen',(30,118)),('hollow',(200,90)),('gilded',(190,60)),('shadows',(30,118))]
def dots(q):
    qq=np.array(smooth(q,60)); d=np.r_[0,np.cumsum(np.hypot(*np.diff(qq,axis=0).T))]
    for k in np.arange(2,d[-1],7):
        x,y=qq[np.searchsorted(d,k)].astype(int)
        if 0<=x<W0-3 and 0<=y<H0 and not top[y,x:x+3].any(): C[y,x:x+4]=LINEN[3]; C[y+1,x:x+4]=H('2b3f70')
for q in ([(222,74),(250,38),(318,14),(382,32),(420,66)],[(446,140),(436,160),(420,176),(412,184)],[(250,232),(240,246),(236,262),(228,276)],[(226,322),(270,338),(340,340),(390,326),(420,312)]): dots(q)
for y,s,x,fl,sh in sorted(props,key=lambda q:q[0]):
    h,w=s.shape[:2]; col=np.where(s[-3:,:,3].any(0))[0]
    if len(col): a,b=x-w//2+col.min(),x-w//2+col.max()+1; hw=(b-a)/2+1; dark((((xx-(a+b)/2-2)/hw)**2+((yy-y)/max(1.6,hw*.28))**2<1),.62)
    paste(C,s,x-w//2,y-h,fl)

# ------------------------------------------------------------------ what the game loads
def city():
    """City of the Dying: only shown when all five islands are done"""
    o=cv(76,64); c=ramp('6d64a8','a99dcb','d8cfea','f6f0fa','ffffff'); g=ramp('b8a8f0','e4d8ff','ffffff','ffffff'); Y,X=np.mgrid[0:64,0:76]
    e=((X-37.5)/37)**2+((Y-52)/10.5)**2; o[e<1]=(*WATER[3],255); o[(e<.93)]=(*WATER[5],255); o[e<.84]=(*ROCK[1],255); e=((X-37.5)/33)**2+((Y-49)/8.6)**2; o[e<1]=(*ROCK[3],255); e=((X-37.5)/33)**2+((Y-47)/8.4)**2; o[e<1]=(*H('b9aee0'),255); o[(e<1)&((X*7+Y*5)%23==0)]=(*c[3],255)
    d=((X-37.5)/16)**2+((Y-8)/4.4)**2; o[(d<1)&(d>.62)]=(*c[3],255)
    for x0,x1,y0 in((12,17,38),(58,63,38),(19,24,31),(51,56,31),(26,32,25),(43,49,25)): tower(o,x0,x1,y0,48,c,'spire',c)
    R(o,24,38,52,49,c[2]); R(o,24,38,30,49,c[3]); R(o,24,37,52,38,c[4]); tower(o,34,42,20,50,c,'spire',c); glowdoor(o,38,50,7,10,g); steps(o,38,50,3,8,c)
    for x in(14,60,21,53,29,45): win(o,x,41 if x in(14,60) else 36,H('9a86d8'),3)
    return o
def cloud(w,seed):
    q=rnd(seed); o=cv(w+16,w//2+10); c=ramp('4d4a8c','6d64a8','9c8dcb','cdbbe8'); Y,X=np.ogrid[:o.shape[0],:o.shape[1]]; B=[(8+i*w/8+q.uniform(-2,2),w*.30+q.uniform(-3,2),w*.09+q.uniform(1,4)*(1.5-abs(i-4)/4)) for i in range(9)]
    for lv,(k,dy) in enumerate(((1,1),(.9,-.5),(.66,-1.8),(.4,-3))):
        for a,b,rr in B: o[((X-a+lv*.5)**2+((Y-b-dy)*1.35)**2)<(rr*k)**2]=(*c[lv],255)
    ys,xs=np.where(o[...,3]>0); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
save=lambda a,n: Image.fromarray(a).save(f'{OUTM}/{n}.png')
save(C,'world'); save(boat(),'boat'); ct=city(); save(ct,'city')
save(np.concatenate([stonemark(k) for k in('closed','now','done','boss','secret')],1),'stones')
CW=(30,36,42,46,50,54,58,34); clouds=[cloud(w,100+i) for i,w in enumerate(CW)]; [save(c,f'cloud_{i}') for i,c in enumerate(clouds)]
NAME=dict(ironfang='Ironfang Dominion',ashen='Ashen Furnace',hollow='Hollow Crossing',gilded='Gilded Expanse',shadows='Veil of Shadows'); LABEL=dict(ironfang=(116,172),ashen=(516,174),hollow=(322,282),gilded=(122,348),shadows=(528,348))
IRON=[('level_1','The Village','battle_axe'),('level_2','The Old Ruins','hand_axe_b'),('level_3',"The Warden's Keep",'stone_maul'),('level_4','The Gold Cave','mace'),('level_5','Last Hearth','sword_earth'),('level_6','Field of the Great Sword','greatsword'),('level_7','The Horned Fortress','war_hammer'),('level_8',"The King's Bridge",'spear'),('palace',"Gorath's Palace",''),('secret','The Lily Grave','scythe')]; BOSS=dict(ashen='Magma Knight',hollow='Azrael',gilded='The Immortal King',shadows='Unknown')
SCENES={f'level_{i}':f'res://scenes/world/level_{i}.tscn' for i in (1,2,3,4,5,6,7,8)}|{'palace':'res://scenes/world/palace.tscn','secret':'res://scenes/world/secret_1.tscn'}      # add a line here when a level is built (or fill in "scene" in data/world.json)
PLACES=dict(ironfang=[(1,1),(1,2),(1,3),(2,1),(2,2),(3,1),(3,2),(4,1),(4,2),(0,0)])      # level and place; levels 2 and 3 of the ogres are two places each, level 4 is the last one
rows=[]
for q,(k,v) in enumerate(IS.items()):
    ys,xs=np.where(masks[k]); m=cv2.dilate(masks[k].astype(np.uint8),np.ones((3,3),np.uint8))>0; own=[p for p in props if masks[k][min(H0-1,int(p[0])-1),min(W0-1,max(0,int(p[2])))]]
    for y,sp,x,fl,sh in own: z=np.zeros((H0,W0,4),np.uint8); paste(z,sp,x-sp.shape[1]//2,y-sp.shape[0],fl); m|=z[...,3]>0
    m|=below(masks[k],18)>0; l=C@np.array((.3,.59,.11)); l=l*(66/max(1,l[m].mean())); dim=np.zeros((H0,W0,4),np.uint8); dim[...,:3]=np.clip(l[...,None]*np.array((.40,.36,.62))+np.array((26,20,58)),0,255); dim[...,3]=m*255
    ay,ax=np.where(m); b=(ax.min(),ay.min(),ax.max()+1,ay.max()+1); save(dim[b[1]:b[3],b[0]:b[2]],'closed_'+k)
    rr=rnd(60+q); w=xs.max()-xs.min(); h=ys.max()-ys.min(); cl=[]
    for i,(uu,vv) in enumerate([(uu,vv) for vv in (.20,.45,.70,.93) for uu in (.12,.5,.86)]):
        n=rr.randint(8); cw,ch=clouds[n].shape[1],clouds[n].shape[0]; cl.append([int(n),int(np.clip(xs.min()+(uu+(i//3%2)*.12-.06)*w-cw/2+rr.randint(-8,9),xs.min()-6,xs.max()-cw+6)),int(ys.min()+vv*h-ch/2+rr.randint(-6,7))])
    cx,cy=(xs.min()+xs.max())//2,(ys.min()+ys.max())//2+4; view=[int(min(max(0,cx-160),W0-320)),int(min(max(0,cy-90),H0-180))]
    N=[]
    for i,(x,y) in enumerate(v['nodes']):
        kind='boss' if i==8 else 'secret' if i==9 else 'level'; a=IRON[i] if k=='ironfang' else (f'{k}_{i+1}' if i<8 else f'{k}_{kind}','' if i<8 else BOSS[k] if i==8 else '','')
        N.append(dict(id=a[0],label=str(i+1) if i<8 else '',level=PLACES[k][i][0] if k in PLACES else 0 if i==9 else i//3+1,place=PLACES[k][i][1] if k in PLACES else 0 if i==9 else i%3+1,name=a[1],kind=kind,pos=[int(x+v['at'][0]),int(y+v['at'][1])],scene=SCENES.get(a[0],''),weapon=a[2]))
    rows.append(dict(id=k,name=NAME[k],label=list(LABEL[k]),view=view,closed=[int(b[0]),int(b[1])],clouds=cl,nodes=N))
rows.append(dict(id='city',name='City of the Dying',label=[322,92],view=[162,0],closed=[284,26],clouds=[],hidden=True,nodes=[dict(id='city',label='',level=0,place=0,name='The Last Gate',kind='boss',pos=[322,80],scene='',weapon='')]))
json.dump(dict(_readme='World map, made by Tools/pixel_kit/world_map.py. Places are in map pixels. The order of islands and nodes is the order of the story. scene empty = level is not built yet. weapon = planned weapon find. Names are working titles. hidden = only shown when the five islands are done.',islands=rows,boats=[[312,0],[300,304]],sea_clouds=[[0,-14,-6],[1,262,64],[4,592,-6],[7,-20,160],[0,620,160],[2,262,298],[3,356,340],[4,-14,344],[5,600,346],[0,380,82],[1,218,2]]),open(GAME+'/data/world.json','w'),indent=1)
print('world map:',{r['id']:len(r['nodes']) for r in rows})
