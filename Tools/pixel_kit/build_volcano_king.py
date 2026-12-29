"""Every movement of the King of the Volcano (king_rig.py) for the game: python3 build_volcano_king.py [show|check]. A movement is a list of key poses in time with one smooth curve through
them, 30 pictures a second. volcano_king.json gets the start of every picture ("times") and the moments that matter ("marks"); scripts/actors/ash/volcano_king.gd reads both.
b_ = second half: the lava is in him. u_ and d_ = the same punches to somebody who stands higher up or lower down."""
import sys,os,json,math,numpy as np; from PIL import Image; from multiprocessing import Pool
import king_rig as R, volcano_king_maps as V; from scipy.interpolate import PchipInterpolator
GAME=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game'); W,H=R.W,R.H; TAU=2*math.pi; sn=lambda t:math.sin(t*TAU)
NUM=('lean','head','tw','rA','rB','hip','wind','sA','sB','open','knee'); PT=('root','A','B','fA','fB')
G=dict(A=(330,606),B=(590,455),tw=.25,lean=3,head=0,hip=16,wind=0,rA=0,rB=0,root=(0,0),fA=(150,862),fB=(585,860),open=0,knee=0)
class Track:
    def __init__(s,keys):
        cur=dict(R.FALL,**G); T=[]; v={k:[] for k in NUM+PT}
        for t,p in keys: cur={**(dict(R.FALL,**G) if p.get('_new') else cur),**{k:x for k,x in p.items() if k!='_new'}}; T.append(t); [v[k].append(np.array(cur[k],float)) for k in v]
        s.f={k:PchipInterpolator(T,np.array(x),axis=0) for k,x in v.items()}; s.end=T[-1]
    def __call__(s,t): t=min(max(t,0.),s.end); return {k:(float(f(t)) if k in NUM else tuple(float(q) for q in f(t))) for k,f in s.f.items()}
E_=dict(_new=1)
def fists(dy=0,dx=0):
    """six quick ones, a pause in which he winds up, and the hard one. dy: to somebody lower (+) or higher (-)"""
    K=[(0,E_),(.30,dict(A=(300,560),B=(520,500),tw=-.25,lean=-5,hip=36)),(.44,dict(A=(292,556),lean=-7,hip=40))]; t=.50; mk={}
    for i in range(6):
        w=i%3*9
        if i%2==0: K+=[(t,dict(A=(745-dx,452+dy-w),B=(480,490),tw=1.,lean=11+dy*.05,hip=24,wind=.6,rA=18)),(t+.05,dict(A=(728-dx,455+dy),tw=.92))]
        else: K+=[(t,dict(B=(790-dx,446+dy+w),A=(430,520),tw=-.35,lean=8+dy*.05,hip=28,wind=.5,rA=0)),(t+.05,dict(B=(770-dx,450+dy),tw=-.3))]
        mk[f'hit{i+1}']=round(t,3); t+=.155
    K+=[(1.46,dict(A=(330,570),B=(590,470),tw=0.,lean=0,hip=20,wind=0)),(1.76,dict(A=(236,566),B=(610,450),tw=-.6,lean=-11,hip=48,rA=-10)),(1.96,dict(A=(228,562),lean=-13,hip=54)),(2.04,dict(A=(770-dx,470+dy),B=(450,520),tw=1.,lean=19,hip=56,wind=1.1,fA=(96,862),fB=(660,860),rA=26)),(2.30,dict(A=(752-dx,478+dy),lean=17,wind=.3)),(2.95,E_)]; mk.update(wait=1.40,lock=1.66,hit7=2.03); return K,mk
MOVES=dict(
 fists=fists(),u_fists=fists(-74,34),d_fists=fists(96,46),
 step=([(0,E_),(.34,dict(hip=78,lean=17,A=(330,600),B=(540,540),tw=.05)),(.48,dict(hip=88,lean=21)),(.55,dict(lean=30,hip=66,wind=1.4,A=(330,560),B=(500,540))),(.70,dict(lean=24,hip=74)),(.86,dict(lean=-6,hip=44,wind=0,A=(262,560),B=(600,460),tw=-.5)),(1.24,dict(lean=-11,hip=54,A=(236,562),tw=-.6)),(1.32,dict(A=(770,482),B=(450,510),tw=1.,lean=18,hip=48,wind=.9,fA=(110,862),fB=(640,860))),(1.56,dict(A=(752,490),lean=16,wind=.2)),(2.15,E_)],dict(go=.50,stop=.68,lock=.98,hit=1.31)),
 wait=([(0,E_),(.42,dict(A=(430,590),B=(690,450),open=1,lean=-4,hip=26,tw=.1)),(1.1,dict(A=(436,584),B=(694,444),hip=30)),(1.9,dict(A=(430,590),B=(690,450),hip=26))],dict(ready=.40)),
 throw=([(0,dict(A=(436,584),B=(694,446),open=1,lean=-2,hip=28,tw=.1)),(.09,dict(A=(620,440),B=(720,410),lean=10,tw=.55)),(.26,dict(A=(600,430),B=(700,400),lean=8)),(.50,dict(A=(430,250),B=(560,230),lean=-12,tw=.1,hip=20,open=0)),(.66,dict(A=(350,600),B=(480,640),lean=26,tw=.1,hip=84,wind=.9)),(.95,dict(lean=22,hip=80)),(1.5,E_)],dict(catch=.08,up=.40,slam=.64)),
 charge=([(0,E_),(.45,dict(lean=-12,hip=52,A=(280,600),B=(580,500),tw=-.3,root=(-30,0))),(.74,dict(lean=-15,hip=60)),(.84,dict(lean=27,hip=44,A=(400,620),B=(500,560),tw=.85,wind=1.4,root=(0,0),knee=0))],dict(lock=.52,go=.80)),
 crash=([(0,dict(lean=27,hip=44,A=(400,620),B=(500,560),tw=.85,wind=1.2)),(.05,dict(lean=12,hip=26,wind=-.6)),(.28,dict(lean=-15,hip=60,A=(300,610),B=(590,590),tw=0.,wind=0,fA=(110,862))),(.62,dict(lean=9,hip=74,A=(310,650),B=(580,620),head=12,fA=(150,862)))],{}),
 greet=([(0,E_),(.45,dict(A=(490,560),B=(560,560),lean=8,hip=36,tw=.1,head=8)),(.62,dict(A=(500,552),B=(552,552),hip=40)),(.80,dict(A=(176,276),B=(700,300),lean=-9,head=-13,hip=8,tw=0,wind=-.8,fA=(130,862),fB=(610,860)))]+[(.80+i*.09,dict(lean=-9+(i%2)*2,head=-13+(i%2)*4,hip=8+(i%2)*4)) for i in range(1,9)]+[(2.0,E_)],dict(crack=.58,roar=.80)),
 hurt=([(0,dict(lean=-7,hip=30,head=-9)),(.12,dict(lean=-10,hip=34)),(.4,E_)],{}))
def uppercut():
    K=[(0,E_),(.30,dict(A=(300,556),tw=-.25,lean=-5,hip=38)),(.46,dict(A=(290,552),lean=-7,hip=42)),(.54,dict(A=(760,452),B=(480,490),tw=1.,lean=13,hip=30,wind=.8)),(.60,dict(A=(742,456))),(.78,dict(B=(794,444),A=(430,520),tw=-.35,lean=9,hip=32)),(.85,dict(B=(772,448))),(1.10,dict(A=(420,720),B=(560,480),tw=.2,lean=20,hip=96,wind=0)),(1.36,dict(A=(424,730),hip=104,lean=22)),(1.48,dict(A=(640,236),B=(440,590),tw=.85,lean=-9,hip=0,wind=-1.1,fA=(230,836),fB=(560,820),rA=40)),(1.70,dict(A=(626,214),lean=-13,fA=(250,826),fB=(550,812))),(1.92,dict(A=(560,380),hip=70,lean=8,wind=.6,fA=(150,862),fB=(585,860),rA=0)),(2.02,dict(A=(480,560),hip=92,lean=14)),(2.6,E_)]
    return K,dict(hit1=.53,hit2=.77,lock=1.10,up=1.40,hit3=1.46,land=1.92)
def rain():
    K=[(0,E_),(.35,dict(hip=70,lean=12,A=(360,620),B=(560,600),tw=0))]; t=.55
    for i in range(12): K+=[(t,dict(A=(470,220),B=(560,480),tw=.35,lean=-7,hip=24,rA=40) if i%2==0 else dict(B=(610,210),A=(390,500),tw=-.15,lean=-6,hip=26,rA=0))]; t+=.17
    return K+[(t+.1,dict(A=(390,560),B=(570,520),lean=4,hip=40)),(3.1,E_)],dict(first=.55,beat=.17,count=12)
B_ONLY=dict(
 ground=([(0,E_),(.40,dict(A=(400,250),B=(560,480),lean=-10,tw=.1,hip=12)),(.72,dict(A=(396,238),lean=-13)),(.82,dict(A=(560,800),B=(450,560),lean=33,tw=.75,hip=100,wind=.9,rA=30,fB=(620,860))),(2.0,dict(lean=31,hip=98)),(2.55,E_)],dict(hit=.81)),
 burn=uppercut(),rain=rain(),
 crouch=([(0,E_),(.40,dict(hip=96,lean=17,A=(340,660),B=(560,650),tw=0)),(.52,dict(hip=104,lean=19)),(.62,dict(hip=0,lean=-3,A=(420,250),B=(570,250),fA=(250,836),fB=(500,846),wind=-1.))],dict(up=.54)),
 smash=([(0,dict(hip=20,lean=-6,A=(400,226),B=(570,226),fA=(250,836),fB=(500,846),wind=-.8,tw=0)),(.10,dict(A=(470,690),B=(560,690),lean=24,hip=106,tw=.2,wind=1.1,fA=(140,862),fB=(610,860))),(.34,dict(hip=112,lean=26)),(.80,dict(hip=100,lean=20,A=(390,650),B=(570,640),wind=0))],dict(land=.08)))
def bob(t): return max(0.,sn(t))
LOOPS=dict(
 idle=(1.6,20,lambda t:dict(G,hip=18+6*sn(t),lean=3+1.4*sn(t-.06),head=-1.6*sn(t-.12),A=(330+4*sn(t),606+9*sn(t-.08)),B=(592+3*sn(t),457+9*sn(t-.14)),ph=TAU*t)),
 walk=(.72,18,lambda t:dict(G,hip=24-9*abs(sn(t)),lean=6+1.6*sn(t),head=-1.5*sn(t),tw=.16*math.cos(TAU*t+math.pi),A=(330-88*math.cos(TAU*t),640-26*abs(math.cos(TAU*t))),B=(612+62*math.cos(TAU*t),500-34*math.cos(TAU*t)),fA=(176+40*math.cos(TAU*t),862-30*bob(t)),fB=(560+40*math.cos(TAU*t+math.pi),860-30*bob(t+.5)),ph=TAU*t*2,wind=.25)),
 run=(.46,14,lambda t:dict(G,hip=30-12*abs(sn(t)),lean=25+2*sn(t*2),head=-9,A=(470-190*math.cos(TAU*t),610-70*abs(math.cos(TAU*t+.5))),B=(560+170*math.cos(TAU*t),590-70*math.cos(TAU*t)),tw=.45-.30*math.cos(TAU*t),knee=1,fA=(300+92*math.cos(TAU*t),862-74*bob(t)),fB=(486+92*math.cos(TAU*t+math.pi),860-74*bob(t+.5)),ph=TAU*t*2,wind=1.4)),
 pant=(1.5,20,lambda t:dict(G,hip=78+9*sn(t),lean=17+3*sn(t-.05),head=9+5*sn(t-.1),A=(410+2*sn(t),690+8*sn(t)),B=(588,650+8*sn(t-.05)),tw=.12,ph=TAU*t)),
 dizzy=(1.3,20,lambda t:dict(G,hip=66+8*sn(t*2),lean=2+10*sn(t),head=14*sn(t-.18),A=(318+22*sn(t-.1),650),B=(572+22*sn(t-.1),628),tw=0.,root=(10*sn(t),0),ph=TAU*t)))
KN=dict(G,hip=118,lean=20,head=16,tw=.1,A=(400,820),B=(596,690),fA=(82,846),fB=(590,860),knee=1)
def jobs():
    J=[]; TM={}; MK={}
    def add(n,fn,T_,b,loop=0,fast=True):
        ts=[round(T_*i/loop,4) for i in range(loop)] if loop else [round(i/30.,4) for i in range(int(math.ceil(T_*30-1e-6)))]; ph=0.
        for i,t in enumerate(ts):
            p=fn(t); p['ph']=p.get('ph',0.)+(t*6.5 if not loop else 0.); tr=None
            if not loop: L=[R.hands(fn(max(0.,t-.062*(1-j/6.)))) for j in range(7)]; tr={k:[x[k] for x in L] for k in'ab'}
            J.append((n,i,p,b,tr))
        TM[n]=[*ts,round(T_,4)]
    for b in(0,1):
        pre='b_' if b else ''
        for n,(K,mk) in MOVES.items(): f=Track(K); add(pre+n,f,f.end,b); MK[n]=mk
        for n,(T_,c,fn) in LOOPS.items(): add(pre+n,(lambda t,fn=fn,T_=T_:fn(t/T_)),T_,b,c)
        f=Track([(0,dict(lean=-9,hip=30,head=-10,_new=1)),(.30,dict(hip=70,lean=8,A=(400,640),B=(570,600),head=6,knee=0)),(.55,dict(hip=100,lean=16,A=(404,700),B=(580,660),head=14)),(.92,dict(KN,hip=122,head=18))]); g=lambda t,f=f:f(t) if t<.93 else dict(KN,hip=122+3*sn((t-.93)/2.4),head=18+2*sn((t-.93)/2.4),ph=TAU*(t-.93)/2.4)
        ts=[i/18. for i in range(17)]+[.945+i*.3 for i in range(8)]; [J.append((pre+'down',i,g(t),b,None)) for i,t in enumerate(ts)]; TM[pre+'down']=[round(t,4) for t in ts]+[3.345]
    for n,(K,mk) in B_ONLY.items(): f=Track(K); add('b_'+n,f,f.end,1); MK[n]=mk
    add('b_hover',lambda t:dict(G,hip=6+6*sn(t/.8),lean=-6,A=(400+4*sn(t/.8),232),B=(572,232),tw=0,fA=(250,836+6*sn(t/.8)),fB=(500,846),wind=-.5,ph=TAU*t/.8*1),.8,1,16)
    add('kneel',lambda t:dict(KN,hip=118+4*sn(t/1.4),lean=20+2*sn(t/1.4),ph=TAU*t/1.4),1.4,0,16)
    f=Track([(0,dict(KN)),(.70,dict(KN,B=(600,232),open=1,lean=6,head=-14,hip=108)),(1.0,dict(B=(598,226)))]); add('reach',lambda t:dict(f(t),knee=1),1.0,0)
    f2=Track([(0,dict(G,hip=94,lean=17,A=(390,640),B=(560,640),tw=0)),(.10,dict(hip=40,lean=0,A=(300,560),B=(640,520))),(.30,dict(A=(172,262),B=(706,284),lean=-10,head=-13,hip=6,wind=-1.1,fA=(130,862),fB=(610,860)))]+[(.30+i*.09,dict(hip=6+(i%2)*4,head=-13+(i%2)*4)) for i in range(1,12)]+[(1.8,E_)]); add('b_burst',f2,1.8,1)
    return J,TM,MK
def one(j): n,k,p,b,tr=j; return n,k,R.picture(p,bool(b),tr)
LOOP={'idle','walk','run','pant','dizzy','hover','kneel'}
def pack(Rs,TM,MK,id_='volcano_king'):
    cut=[]
    for (n,k),o in Rs.items(): ys=np.where(o.any(1))[0]; xs=np.where(o.any(0))[0]; cut.append((n,k,xs[0],ys[0],o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]))
    cut.sort(key=lambda c:-c[4].shape[0]); SW=4000; big=np.zeros((12000,SW),np.uint8); x=y=h=0; pos={}; seen={}
    for n,k,mx,my,o in cut:
        key=(o.shape,o.tobytes())
        if key in seen: pos[n,k]=(*seen[key],mx,my); continue
        if x+o.shape[1]+2>SW: x=0; y+=h+2; h=0
        big[y:y+o.shape[0],x:x+o.shape[1]]=o; seen[key]=(x,y,o.shape[1],o.shape[0]); pos[n,k]=(*seen[key],mx,my); x+=o.shape[1]+2; h=max(h,o.shape[0])
    big=big[:y+h]; subs=[]; an=[]
    for a,n in enumerate(TM):
        fr=[]
        for i in range(len(TM[n])-1): X,Y,w,h_,mx,my=pos[n,i]; subs.append(f'[sub_resource type="AtlasTexture" id="f_{a}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({X}, {Y}, {w}, {h_})\nmargin = Rect2({mx}, {my}, {W-w}, {H-h_})\n'.replace('\\\n','\n')); fr.append('{\n"duration": %.4f,\n"texture": SubResource("f_%d_%d")\n}'%((TM[n][i+1]-TM[n][i])*10,a,i))
        an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_side",\n"speed": 10.0\n}'%(', '.join(fr),'true' if n.replace('b_','') in LOOP else 'false',n))
    d=f'{GAME}/assets/characters/enemies/{id_}'; os.makedirs(d,exist_ok=True); im=Image.fromarray(big,'P'); pal=np.zeros((256,3),np.uint8); pal[:len(V.PAL)]=V.PAL; im.putpalette(pal.tobytes()); im.save(f'{d}/{id_}.png',transparency=0)
    open(f'{d}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n'%(len(subs)+2,id_,id_)+'\n'.join(subs)+'\n[resource]\nanimations = [%s]\n'%', '.join(an))
    json.dump(dict(id=id_,frame=[W,H],foot=[R.OX,R.OY],body=[84,150],hover=0,directions=['side'],pixel=2,fall=17,anchors={},times=TM,marks=MK),open(f'{d}/{id_}.json','w')); print(big.shape,len(cut),'pictures')
def verify(J):
    bad={}; last={}
    for n,k,p,b,_ in J:
        for m in R.check(p): bad.setdefault((n,m.rsplit(' ',1)[0] if m[-1].isdigit() else m),[]).append(k)
        r=R.solve(p)
        if k and last.get('n')==n:
            for q in('ea','eb','ka','kb'):
                d=np.hypot(*(np.array(r[q])-last[q])); h=np.hypot(*(np.array(r['h'+q[1]] if q[0]=='e' else r['f'+q[1]])-last['h'+q[1] if q[0]=='e' else 'f'+q[1]])); d>70+h*1.15 and bad.setdefault((n,q+' flips'),[]).append(k)
        last={**{q:np.array(r[q]) for q in('ea','eb','ka','kb','ha','hb','fa','fb')},'n':n}
    for (n,m),k in bad.items(): print('  !',n,m,k[:14])
    print(len(J),'pictures looked at,',len(bad),'things wrong')
if __name__=='__main__':
    J,TM,MK=jobs(); verify(J)
    if 'check' in sys.argv: sys.exit()
    with Pool(2) as pool: res={(n,k):o for n,k,o in pool.imap_unordered(one,J,8)}
    import pickle; pickle.dump((res,TM),open('/tmp/k4/king_pics.pkl','wb')); 'show' in sys.argv or pack(res,TM,MK)
