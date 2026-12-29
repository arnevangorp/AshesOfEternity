"""Every movement of The Unclaimed (unclaimed_rig.py) for the game: python3 build_unclaimed.py [show names step | gif names]. A movement is a list of poses in time with one smooth curve through them,
30 pictures a second; arms turn as angles, so a hand goes round and not straight through him. unclaimed.json gets the start of every picture ("times"), the moments that matter ("marks") and where his lantern
hangs ("lamp"). unclaimed_awake.png holds the same pictures with the eyes of the faces open."""
import sys,os,json,math,numpy as np; from PIL import Image; from multiprocessing import Pool
WHAT=sys.argv[1:]; sys.argv=sys.argv[:1]
import unclaimed_rig as R; from scipy.interpolate import PchipInterpolator
GAME=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game'); W,H=R.W,R.H; TAU=2*math.pi; sn=lambda t:math.sin(t*TAU); cs=lambda t:math.cos(t*TAU)
KEYS=[k for k in R.R0 if k not in('nE','nH','fE','fH','ph','clip','hold')]
class Track:
    def __init__(s,K):
        s.K=K; T=[t for t,_ in K]; s.end=T[-1]; s.f={k:PchipInterpolator(T,[p[k] for _,p in K]) for k in KEYS}; s.a={}
        for q in 'nf':
            L=[list(R.polar(p)[q]) for _,p in K]
            for i in(0,2):
                for j in range(1,len(L)):
                    d=L[j][i]-L[j-1][i]; d=(d+math.pi)%TAU-math.pi; w=K[j][1].get('turn',{}).get(q+str(i)); d=d+TAU*w if w else d; L[j][i]=L[j-1][i]+d
            s.a[q]=PchipInterpolator(T,np.array(L),axis=0)
    def __call__(s,t):
        t=min(max(t,0.),s.end); P=dict(R.R0,**{k:float(f(t)) for k,f in s.f.items()}); i=max(j for j,(u,_) in enumerate(s.K) if u<=t+1e-6); P['hold']=s.K[i][1]['hold']; P['clip']=1. if any(s.K[j][1]['clip'] for j in(i,min(i+1,len(s.K)-1))) else 0.
        for q,S0 in(('n',R.NS),('f',R.FS)): a=R.warp(P,*S0); a1,l1,a2,l2=s.a[q](t); e=(a[0]+math.cos(a1)*l1,a[1]+math.sin(a1)*l1); P[q+'E']=e; P[q+'H']=(e[0]+math.cos(a2)*l2,e[1]+math.sin(a2)*l2)
        return P
D=lambda b=None,**k:{**(b or R.R0),**k}
REST=D(); LOW=D(sq=.95,lean=5.,boat=2.,hy=2.,tilt=12.); UP=D(nE=(112,26),nH=(138,-14),fE=(138,30),fH=(166,-10),lean=-9.,boat=-5.,lift=3.,mouth=.5,tilt=0.,hy=-2.,lamp=14.); UP2=D(UP,lean=-13.,boat=-8.,mouth=.8,nH=(132,-18),fH=(160,-16),lamp=22.)
SLAM=D(nE=(130,66),nH=(152,121),fE=(152,60),fH=(176,117),lean=17.,sq=.91,boat=7.,tilt=17.,mouth=1.,hy=5.,lamp=-34.); SLAMR=D(SLAM,boat=2.,lean=13.,sq=.94,mouth=.5,lamp=16.)
SB=D(nE=(82,80),nH=(56,108),fE=(146,66),fH=(158,115),lean=-7.,boat=-4.,tilt=0.,lamp=12.); SB2=D(SB,nE=(76,76),nH=(42,96),lean=-11.,boat=-6.,mouth=.4); SF=D(nE=(140,78),nH=(184,104),lean=15.,boat=6.,tilt=14.,mouth=.9,sq=.95,lamp=-30.); SF2=D(nE=(140,54),nH=(178,56),lean=10.,boat=3.,tilt=8.,mouth=.5,lamp=20.)
RU=D(nE=(120,46),nH=(146,20),lean=-6.,boat=-3.,tilt=4.,lamp=8.); RD=D(nE=(130,82),nH=(142,136),fE=(148,72),fH=(164,130),lean=13.,sq=.92,boat=5.,tilt=20.,hy=4.,clip=1.,lamp=-10.,mouth=.2)
TG=D(nE=(118,86),nH=(110,136),lean=6.,sq=.93,boat=3.,tilt=18.,clip=1.,hy=3.); TU=D(nE=(92,24),nH=(88,-22),lean=-9.,boat=-5.,tilt=-2.,hold=1.,mouth=.3,lamp=12.); TU2=D(TU,nE=(84,28),nH=(70,-14),lean=-13.,boat=-8.,mouth=.6); TF=D(nE=(140,58),nH=(184,64),lean=16.,boat=7.,tilt=12.,mouth=1.,lamp=-30.); TF2=D(TF,nE=(138,78),nH=(170,104),lean=11.,boat=3.,mouth=.4,lamp=14.)
SK=D(RD,sink=0.); SK2=D(RD,sink=150.,lean=6.); RI=D(UP2,sink=150.,clip=1.); RI2=D(UP2,sink=92.,clip=1.); RI3=D(SLAM,sink=0.,clip=1.,nH=(152,120),fH=(176,116),lean=6.,mouth=1.)
LI=D(nE=(120,82),nH=(118,119),fE=(150,66),fH=(168,114),lean=-6.,sq=1.05,boat=-6.,lift=2.,tilt=2.)
CR=D(sq=.90,lean=10.,tilt=22.,hy=5.,boat=5.); CU=D(nE=(108,86),nH=(96,121),fE=(148,64),fH=(172,113),lean=-10.,sq=1.06,boat=-7.,lift=3.,mouth=1.2,tilt=-4.,hy=-4.)
HEAP=D(sq=.50,lean=3.,boat=9.,hx=-14.,hy=9.,tilt=28.,eyes=0.,nE=(110,106),nH=(134,121),fE=(122,104),fH=(150,119),lift=-2.,drop=2.)
PA=D(sq=.90,lean=11.,tilt=20.,hy=6.,eyes=.5,drop=66.,boat=4.,nE=(121,86),nH=(132,120),fE=(145,72),fH=(158,115))
MOVES=dict(
 slam=([(0,REST),(.22,LOW),(.72,UP),(1.06,UP2),(1.18,SLAM),(1.42,D(SLAM,boat=9.,sq=.90)),(1.75,SLAMR),(2.25,REST)],dict(hit=1.17)),
 slam2=([(0,D(SLAM,boat=9.,sq=.90)),(.40,UP),(.62,UP2),(.74,SLAM),(.98,D(SLAM,boat=9.,sq=.90)),(1.3,SLAMR),(1.8,REST)],dict(hit=.73)),
 sweep=([(0,REST),(.42,SB),(.78,SB2),(.90,D(nE=(118,92),nH=(122,124),lean=5.,boat=1.,tilt=8.,mouth=.8,sq=.97)),(.99,SF),(1.18,SF2),(1.5,D(SF2,nE=(134,56),nH=(162,72),lean=5.,mouth=0.,lamp=-8.)),(1.95,REST)],dict(lock=.55,hit=.93)),
 dig=([(0,REST),(.36,RU),(.52,RU),(.66,RD)],{'in':.62}),undig=([(0,RD),(.25,D(RD,lean=15.,sq=.90)),(.8,REST)],{}),
 throw=([(0,REST),(.42,TG),(.60,TG),(.61,D(TG,hold=1.)),(.98,TU),(1.30,TU2),(1.42,TF),(1.62,TF),(1.9,TF2),(2.4,REST)],dict(grab=.58,go=1.43)),
 sink=([(0,REST),(.40,RU),(.56,RD),(.72,SK),(1.18,SK2)],dict(gone=1.05)),rise=([(0,RI),(.30,RI2),(.46,D(RI2,sink=84.)),(.66,RI3),(.9,D(SLAMR,mouth=1.)),(1.5,REST)],dict(hit=.60)),
 lamp_in=([(0,REST),(.3,LOW),(.8,LI)],{}),lamp_out=([(0,LI),(.6,REST)],{}),
 cry_in=([(0,REST),(.4,CR),(.62,D(CR,sq=.88)),(.80,CU)],dict(open=.74)),cry_out=([(0,CU),(.6,REST)],{}),
 greet=([(0,HEAP),(.5,D(HEAP,sq=.52,boat=6.)),(.9,D(HEAP,sq=.60,boat=11.,hy=7.)),(1.25,D(HEAP,sq=.60,boat=7.,eyes=0.)),(2.1,D(REST,sq=.90,lean=8.,tilt=24.,hy=5.,eyes=0.,boat=4.)),(2.5,D(REST,sq=.92,lean=7.,tilt=22.,hy=4.,eyes=1.,boat=3.)),(3.0,CR),(3.25,CU),(4.3,D(CU,lean=-8.)),(4.8,REST)],dict(eyes=2.35,roar=3.18)),
 pant_in=([(0,REST),(.12,D(LOW,drop=4.)),(.36,D(PA,drop=70.)),(.50,D(PA,drop=58.)),(.62,PA)],dict(clank=.35)),pant_out=([(0,PA),(.35,D(PA,sq=.88)),(.8,D(REST,mouth=.4)),(1.0,REST)],{}),
 hurt=([(0,D(lean=-7.,tilt=-2.,boat=-3.,mouth=.4)),(.4,REST)],{}))
def walk(t):
    def hand(x0,x1,g,u): u=u%1.; return (x1+(x0-x1)*(u/.6),g) if u<.6 else (lambda v:(x0+(x1-x0)*(v*v*(3-2*v)),g-24*math.sin(math.pi*v)))((u-.6)/.4)
    n=hand(112,150,119,t); f=hand(138,176,113,t+.5); up=lambda q,s:(s[0]+(q[0]-s[0])*.62+6,s[1]+(q[1]-s[1])*.30-2+0*q[1])
    return D(nH=n,fH=f,nE=(95+(n[0]-95)*.45+13,58+(n[1]-58)*.28),fE=(116+(f[0]-116)*.45+14,50+(f[1]-50)*.24),lean=4+3.*cs(2*t),sq=.985+.02*cs(2*t+.1),boat=1.6*sn(2*t+.15),tilt=9+3*sn(2*t),lamp=14*sn(t*2+.3))
LOOPS=dict(
 idle=(2.4,30,lambda t:D(sq=1+.014*sn(t),lean=1.2*sn(t-.1),boat=.9*sn(t-.18),hy=1.2*sn(t-.2),tilt=8+1.6*sn(t-.25),lamp=5*sn(t-.1),nE=(123,74+1.*sn(t+.5)),fE=(146,64+1.*sn(t+.45)))),
 walk=(1.5,36,walk),
 asleep=(3.0,18,lambda t:D(HEAP,sq=.50+.008*sn(t),boat=9+.8*sn(t-.1))),
 digging=(.6,12,lambda t:D(RD,lean=13+1.2*sn(t),boat=5+1.*sn(t+.3),hy=4+1.*sn(t+.2),nH=(142,136+1.5*sn(t)),fH=(164,130-1.5*sn(t)),lamp=-10+8*sn(t),mouth=.35)),
 lamp=(1.8,44,lambda t:D(LI,lamp=56*sn(t),boat=-6+3*sn(t-.08),lean=-6-3*sn(t-.1),tilt=2+6*sn(t-.1),hx=2*sn(t-.1))),
 cry=(.36,8,lambda t:D(CU,lean=-10+1.4*sn(t),hy=-4+1.2*cs(t),boat=-7+1.2*sn(t+.3),lamp=10*sn(t),mouth=1.15+.1*sn(t))),
 pant=(1.6,24,lambda t:D(PA,sq=.90+.022*sn(t),lean=11+1.6*sn(t-.1),hy=6+1.8*sn(t-.15),tilt=20+3*sn(t-.15),boat=4+1.2*sn(t-.2))))
def jobs():
    J=[]; TM={}; MK={}
    def add(n,fn,T_,loop=0,at=None):
        ts=at or ([round(T_*i/loop,4) for i in range(loop)] if loop else [round(i/30.,4) for i in range(int(math.ceil(T_*30-1e-6)))])
        for i,t in enumerate(ts):
            p=fn(t); p['ph']=TAU*t/T_ if loop else t*TAU/2.4; tr=None
            if not loop and n not in('down',):
                L=[fn(max(0.,t-.10*(1-j/9.)))['nH'] for j in range(10)]; v=math.hypot(L[-1][0]-L[-4][0],L[-1][1]-L[-4][1]); l=sum(math.hypot(L[k+1][0]-L[k][0],L[k+1][1]-L[k][1]) for k in range(9)); tr=L if l>44 and v>7 and p['sink']<1 and not p['hold'] else None
            J.append((n,i,p,tr))
        TM[n]=[*ts,round(T_,4)]
    for n,(K,mk) in MOVES.items(): f=Track(K); add(n,f,f.end); MK[n]=mk
    for n,(T_,c,fn) in LOOPS.items(): add(n,(lambda t,fn=fn,T_=T_:fn(t/T_)),T_,c)
    DH=D(HEAP,sq=.56,drop=60.); f=Track([(0,CU),(.45,D(PA,sq=.92)),(.8,D(PA,sq=.86,lean=8.,boat=10.,eyes=.5)),(1.1,D(DH,sq=.60)),(1.3,D(DH,sq=.53,boat=12.)),(1.5,DH)]); ts=[i/12. for i in range(18)]+[1.5+i*.25 for i in range(8)]; add('down',lambda t:f(t) if t<1.5 else D(DH,sq=.56+.008*sn((t-1.5)/2.)),3.5,0,ts)
    return J,TM,MK
LOOP=set(LOOPS)
def one(j):
    n,k,p,tr=j; a=R.picture(p,False,tr); b=R.picture(p,True,tr); return n,k,a,b,R.lamp_at(p)
def pack(res,TM,MK,LP):
    key=lambda a,b:(a[...,0].astype(np.int64)<<40)|(a[...,1].astype(np.int64)<<32)|(a[...,2].astype(np.int64)<<24)|(b[...,0].astype(np.int64)<<16)|(b[...,1].astype(np.int64)<<8)|b[...,2].astype(np.int64)
    allk={}; cnt={}
    for q,(a,b) in res.items(): k=key(a,b); k[a[...,3]==0]=-1; allk[q]=k; u,c=np.unique(k,return_counts=True); [cnt.__setitem__(int(x),cnt.get(int(x),0)+int(y)) for x,y in zip(u,c)]
    cnt.pop(-1,None); cols=sorted(cnt,key=lambda x:-cnt[x]); print(len(cols),'pairs of colours'); keep=cols[:255]; un=lambda k:np.array([(k>>s)&255 for s in(40,32,24,16,8,0)],float); KP=np.array([un(k) for k in keep]); mp={k:i+1 for i,k in enumerate(keep)}; [mp.__setitem__(k,1+int(((KP-un(k))**2).sum(1).argmin())) for k in cols[255:]]; mp[-1]=0
    cut=[]
    for (n,k),z in allk.items(): u,inv=np.unique(z,return_inverse=True); o=np.array([mp[int(x)] for x in u],np.uint8)[inv].reshape(z.shape); (o.any()) or o.__setitem__((R.OY,R.OX),1); ys=np.where(o.any(1))[0]; xs=np.where(o.any(0))[0]; cut.append((n,k,xs[0],ys[0],o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]))
    cut.sort(key=lambda c:-c[4].shape[0]); SW=4000; big=np.zeros((14000,SW),np.uint8); x=y=h=0; pos={}; seen={}
    for n,k,mx,my,o in cut:
        q=(o.shape,o.tobytes())
        if q in seen: pos[n,k]=(*seen[q],mx,my); continue
        if x+o.shape[1]+2>SW: x=0; y+=h+2; h=0
        big[y:y+o.shape[0],x:x+o.shape[1]]=o; seen[q]=(x,y,o.shape[1],o.shape[0]); pos[n,k]=(*seen[q],mx,my); x+=o.shape[1]+2; h=max(h,o.shape[0])
    big=big[:y+h]; subs=[]; an=[]
    for a,n in enumerate(TM):
        fr=[]
        for i in range(len(TM[n])-1): X,Y,w,h_,mx,my=pos[n,i]; subs.append(f'[sub_resource type="AtlasTexture" id="f_{a}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({X}, {Y}, {w}, {h_})\nmargin = Rect2({mx}, {my}, {W-w}, {H-h_})\n'); fr.append('{\n"duration": %.4f,\n"texture": SubResource("f_%d_%d")\n}'%((TM[n][i+1]-TM[n][i])*10,a,i))
        an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_side",\n"speed": 10.0\n}'%(', '.join(fr),'true' if n in LOOP else 'false',n))
    d=f'{GAME}/assets/characters/enemies/unclaimed'; os.makedirs(d,exist_ok=True)
    for f,c in(('unclaimed',0),('unclaimed_awake',3)): im=Image.fromarray(big,'P'); pal=np.zeros((256,3),np.uint8); pal[1:1+len(KP)]=KP[:,c:c+3]; im.putpalette(pal.tobytes()); im.save(f'{d}/{f}.png',transparency=0)
    open(f'{d}/unclaimed_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/unclaimed/unclaimed.png" id="1"]\n\n'%(len(subs)+2)+'\n'.join(subs)+'\n[resource]\nanimations = [%s]\n'%', '.join(an))
    json.dump(dict(id='unclaimed',frame=[W,H],foot=[R.OX,R.OY],body=[150,190],hover=0,directions=['side'],pixel=2,fall=18,anchors={},times=TM,marks=MK,lamp={n:[[round(v,1) for v in(LP[n,i][0]-78,LP[n,i][1]+5-118)] for i in range(len(TM[n])-1)] for n in TM}),open(f'{d}/unclaimed.json','w')); print(big.shape,len(cut),'pictures')
def sheet(names,out,Js,step=1,cols=7):
    im=[Image.fromarray(one(j)[2]) for j in [j for j in Js if j[0] in names][::step]]; r=-(-len(im)//cols); o=Image.new('RGB',(W*cols,H*r),(110,100,150)); [o.paste(m,(i%cols*W,i//cols*H),m) for i,m in enumerate(im)]; o.save(out); print(len(im),o.size)
if __name__=='__main__':
    J,TM,MK=jobs(); print(len(J))
    if 'show' in WHAT: sheet(WHAT[1].split(','),'/tmp/k5/s.png',J,int(WHAT[2]) if len(WHAT)>2 else 1); sys.exit()
    with Pool(2) as pool: L=pool.map(one,J,8)
    pack({(n,k):(a,b) for n,k,a,b,_ in L},TM,MK,{(n,k):l for n,k,_,_,l in L})
