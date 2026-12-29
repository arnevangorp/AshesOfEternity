"""Every movement of Vorath (star_rig.py) for the game: python3 build_vorath.py [show|check]. A movement is a list of key poses in time with one smooth curve through them, 30 pictures a second.
vorath.json gets the start of every picture ("times") and the moments that matter ("marks"); scripts/actors/hollow/vorath.gd reads both. vorath_sky.png holds the same pictures in the colours of
his second half: the script changes the sheet, not the movements."""
import sys,os,json,math,numpy as np; from PIL import Image; from multiprocessing import Pool
WHAT=sys.argv[1:]; sys.argv=sys.argv[:1]
import star_rig as R, star_look as V; from scipy.interpolate import PchipInterpolator
GAME=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game'); W,H,Q=R.W,R.H,R.Q; TAU=2*math.pi; sn=lambda t:math.sin(t*TAU); ease=lambda t:max(0.,min(1.,t))**2*(3-2*max(0.,min(1.,t)))
class Track:
    def __init__(s,K):
        cur={**R.REST}; T=[]; v={k:[] for k in R.REST}
        for t,p in K: cur={**({**R.REST} if p.get('_new') else cur),**{k:x for k,x in p.items() if k!='_new'}}; T.append(t); [v[k].append(np.array(cur[k],float)) for k in v]
        s.f={k:PchipInterpolator(T,np.array(x),axis=0) for k,x in v.items()}; s.end=T[-1]
    def __call__(s,t): t=min(max(t,0.),s.end); return {k:(float(f(t)) if np.ndim(R.REST[k])==0 else tuple(float(q) for q in f(t))) for k,f in s.f.items()}
D=lambda **k:dict(_new=1,**k)
STAND=D(); GUARD=D(A=Q(590,560),B=Q(870,520),sw=-58.,lean=4.,hip=24.,tw=.10)
UPL=D(B=Q(640,215),A=Q(560,430),sw=-158.,lean=-8.,hip=34.,tw=-.35,wind=-.4); DOWNR=D(B=Q(1010,620),A=Q(410,480),sw=34.,lean=14.,hip=70.,tw=.8,wind=.9); BACKL=D(B=Q(700,560),A=Q(520,520),sw=158.,lean=8.,hip=56.,tw=.1,wind=-.7); UPR=D(B=Q(990,190),A=Q(420,450),sw=-52.,lean=-5.,hip=14.,tw=.5,wind=.8); TOP=D(B=Q(800,130),A=Q(770,205),two=1.,sw=-104.,lean=-8.,hip=4.); SLAM=D(B=Q(970,700),A=Q(905,660),two=1.,sw=40.,lean=22.,hip=92.,wind=1.1,tw=.25)
OPEN=D(A=Q(260,170),B=Q(980,340),sw=84.,lean=-6.,head=-9.,hip=8.); REACH=D(A=Q(960,340),B=Q(790,600),sw=120.,lean=8.,tw=.7,hip=30.); SKY=D(A=Q(320,90),B=Q(900,90),sw=-90.,lean=-6.,head=-12.,hip=2.,wind=-.6)
DRAG=D(A=Q(560,600),B=Q(760,640),sw=158.,lean=9.,hip=28.,tw=-.32,wind=.35); TB=D(B=Q(660,500),A=Q(820,470),sw=0.,lean=-7.,hip=48.,tw=-.1,two=1.,wind=-.4,fl=Q(380,1190)); TF=D(B=Q(1050,440),A=Q(470,470),sw=2.,lean=17.,hip=78.,tw=.9,wind=1.4,fl=Q(330,1190),fr=Q(930,1165))
PLANT=D(B=Q(880,430),A=Q(830,400),two=1.,sw=90.,lean=12.,hip=66.,wind=.5); LOW=dict(GUARD,hip=92.,lean=18.,A=Q(560,640),B=Q(850,640),sw=-20.); AIR=D(B=Q(800,430),A=Q(770,370),two=1.,sw=91.,lean=6.,hip=0.,fl=Q(480,1110),fr=Q(770,1080),wind=-1.1); LAND=D(B=Q(800,600),A=Q(765,560),two=1.,sw=90.,lean=17.,hip=104.,wind=1.2); HANG=dict(SKY,fl=Q(470,1150),fr=Q(750,1130),wind=-.9)
KNEEL=D(B=Q(905,560),A=Q(850,520),two=1.,sw=56.,lean=15.,head=12.,hip=150.,knee=1.,fl=Q(300,1190),fr=Q(850,1165)); BACK=dict(KNEEL,fl=Q(250,1190),hip=58.,knee=0.,head=6.); TIRED=D(B=Q(870,520),A=Q(560,740),sw=50.,lean=15.,head=9.,hip=62.)
MOVES=dict(
 greet=([(0,STAND),(.8,dict(STAND,head=-9.,lean=-3.)),(1.25,dict(STAND,B=Q(960,230),sw=60.,lean=-4.,head=-9.)),(1.6,D(B=Q(1040,380),sw=0.,tw=.5,lean=5.,A=Q(430,480),hip=16.)),(2.6,D(B=Q(1044,376),sw=-2.,tw=.5,lean=6.,A=Q(430,484),hip=20.)),(3.2,GUARD)],dict(point=1.55)),
 cuts=([(0,GUARD),(.55,UPL),(.98,dict(UPL,hip=42.,lean=-10.)),(1.10,DOWNR),(1.36,dict(DOWNR,wind=.2)),(1.78,BACKL),(2.12,dict(BACKL,hip=64.)),(2.24,UPR),(2.52,dict(UPR,wind=.2)),(2.98,TOP),(3.44,dict(TOP,lean=-11.)),(3.56,SLAM),(4.2,dict(SLAM,wind=.1)),(4.9,GUARD)],dict(lock1=.72,hit1=1.05,lock2=1.90,hit2=2.19,lock3=3.14,hit3=3.52)),
 fast=([(0,GUARD),(.42,UPL),(.70,UPL),(.80,DOWNR),(1.02,BACKL),(1.12,UPR),(1.34,UPL),(1.44,DOWNR),(1.66,BACKL),(1.76,UPR),(2.05,dict(UPR,wind=.1)),(2.5,GUARD)],dict(hit1=.77,hit2=1.09,hit3=1.41,hit4=1.73)),
 fling=([(0,GUARD),(.55,BACKL),(.80,dict(BACKL,hip=66.)),(.90,UPR),(1.15,UPL),(1.35,UPL),(1.45,DOWNR),(1.70,BACKL),(1.90,BACKL),(2.00,UPR),(2.3,dict(UPR,wind=.1)),(2.8,GUARD)],dict(f1=.87,f2=1.42,f3=1.97)),
 thrust=([(0,GUARD),(.50,TB),(.98,dict(TB,hip=60.,lean=-10.)),(1.06,TF)],dict(lock=.70,go=1.02)),thrust_end=([(0,TF),(.35,dict(TF,wind=.1,hip=88.)),(.95,GUARD)],{}),
 smite=([(0,TOP),(.62,dict(TOP,lean=-11.)),(.74,SLAM),(1.35,dict(SLAM,wind=.1)),(1.95,GUARD)],dict(lock=.36,hit=.71)),
 plant=([(0,GUARD),(.55,TOP),(.98,dict(TOP,sw=-94.,lean=-10.)),(1.10,PLANT),(1.9,dict(PLANT,wind=0.)),(2.5,GUARD)],dict(hit=1.07)),
 to_reach=([(0,GUARD),(.52,OPEN),(.90,OPEN),(1.06,REACH)],dict(throw=1.0)),from_reach=([(0,REACH),(.6,GUARD)],{}),
 to_sky=([(0,GUARD),(.35,LOW),(.75,SKY)],dict(up=.6)),from_sky=([(0,SKY),(.55,GUARD)],{}),
 crouch=([(0,GUARD),(.42,LOW),(.56,dict(LOW,hip=104.)),(.66,AIR)],dict(up=.58)),land=([(0,AIR),(.07,LAND),(.55,dict(LAND,wind=0.)),(1.15,GUARD)],dict(hit=.05)),
 vanish=([(0,GUARD),(.40,dict(LOW,wind=-.6)),(.55,dict(LOW,hip=100.))],dict(gone=.38)),
 hurt=([(0,dict(GUARD,lean=-6.,head=-8.,hip=34.)),(.4,GUARD)],{}),
 burst=([(0,KNEEL),(.40,dict(KNEEL,hip=156.,head=16.)),(.56,dict(BACK,knee=1.)),(.60,BACK),(.76,dict(SKY,lean=-10.,head=-16.,wind=-1.4)),(1.9,dict(SKY,lean=-9.,head=-15.,wind=-1.)),(2.5,GUARD)],dict(open=.70)))
def shake(p,t,a=2.): return p
LOOPS=dict(
 idle=(1.8,18,lambda t:dict(GUARD,hip=26+5*sn(t),lean=4+1.2*sn(t-.06),head=-1.6*sn(t-.12),B=Q(870+3*sn(t-.1),520+8*sn(t-.1)),A=Q(590,560+8*sn(t-.06)),ph=TAU*t)),
 stand=(2.4,18,lambda t:dict(STAND,lean=1.*sn(t-.06),head=-1.6*sn(t-.12),hip=3+3*sn(t),A=Q(215+3*sn(t),300+9*sn(t-.1)),ph=TAU*t)),
 walk=(1.0,20,lambda t:dict(DRAG,hip=30-8*abs(sn(t)),lean=8+1.5*sn(t),A=Q(560-90*math.cos(TAU*t),600+20*abs(math.cos(TAU*t))),fl=Q(500+110*math.cos(TAU*t),1190-70*max(0.,sn(t))),fr=Q(760+110*math.cos(TAU*t+math.pi),1165-70*max(0.,sn(t+.5))),ph=TAU*t)),
 lunge=(.4,8,lambda t:dict(TF,ph=TAU*t*1.,hip=78+3*sn(t))),
 reach=(1.4,18,lambda t:dict(REACH,ph=TAU*t,A=Q(960+4*sn(t),340+7*sn(t*2)),hip=30+4*sn(t))),
 sky=(1.4,18,lambda t:dict(SKY,ph=TAU*t,hip=4+4*sn(t),A=Q(320,90+7*sn(t)),B=Q(900,90+7*sn(t-.2)))),
 hover=(1.6,20,lambda t:dict(HANG,ph=TAU*t,fl=Q(470,1150+14*sn(t)),fr=Q(750,1130+14*sn(t-.25)),A=Q(320,90+7*sn(t)))),
 fall=(.4,8,lambda t:dict(AIR,ph=TAU*t)),
 pant=(1.5,20,lambda t:dict(TIRED,hip=62+8*sn(t),lean=15+3*sn(t-.05),head=9+4*sn(t-.1),ph=TAU*t)),
 kneel=(2.2,20,lambda t:dict(KNEEL,hip=150+4*sn(t),head=12+3*sn(t-.1),ph=TAU*t)))
def jobs():
    J=[]; TM={}; MK={}
    def add(n,fn,T_,loop=0):
        ts=[round(T_*i/loop,4) for i in range(loop)] if loop else [round(i/30.,4) for i in range(int(math.ceil(T_*30-1e-6)))]
        for i,t in enumerate(ts):
            p=fn(t); tr=None
            if not loop:
                p['ph']=t*4.4; p['halo']=4*math.sin(t*2); L=[R.tip(fn(max(0.,t-.085*(1-j/11.)))) for j in range(12)]; l=sum(np.hypot(L[k+1][1][0]-L[k][1][0],L[k+1][1][1]-L[k][1][1]) for k in range(11)); tr=L if l>34 and L[-1][1][1]<R.OY+22 else None
            J.append((n,i,p,tr))
        TM[n]=[*ts,round(T_,4)]
    for n,(K,mk) in MOVES.items(): f=Track(K); add(n,f,f.end); MK[n]=mk
    for n,(T_,c,fn) in LOOPS.items(): add(n,(lambda t,fn=fn,T_=T_:fn(t/T_)),T_,c)
    f=Track([(0,dict(GUARD,lean=-8.,head=-9.,hip=34.)),(.42,dict(TIRED,fl=Q(330,1190))),(.60,BACK),(.66,dict(BACK,knee=1.)),(1.0,dict(KNEEL,hip=156.,head=18.))]); ts=[i/18. for i in range(18)]+[1.0+i*.275 for i in range(8)]; [J.append(('down',i,(f(t) if t<1 else dict(KNEEL,hip=152+4*sn((t-1)/2.2),head=16+2*sn((t-1)/2.2),ph=TAU*(t-1)/2.2)),None)) for i,t in enumerate(ts)]; TM['down']=[round(t,4) for t in ts]+[3.2]
    return J,TM,MK
LOOP=set(LOOPS)
def one(j): n,k,p,tr=j; return n,k,R.picture(p,False,tr)
def pack(Rs,TM,MK,id_='vorath'):
    cut=[]
    for (n,k),o in Rs.items(): ys=np.where(o.any(1))[0]; xs=np.where(o.any(0))[0]; cut.append((n,k,xs[0],ys[0],o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]))
    cut.sort(key=lambda c:-c[4].shape[0]); SW=4000; big=np.zeros((14000,SW),np.uint8); x=y=h=0; pos={}; seen={}
    for n,k,mx,my,o in cut:
        key=(o.shape,o.tobytes())
        if key in seen: pos[n,k]=(*seen[key],mx,my); continue
        if x+o.shape[1]+2>SW: x=0; y+=h+2; h=0
        big[y:y+o.shape[0],x:x+o.shape[1]]=o; seen[key]=(x,y,o.shape[1],o.shape[0]); pos[n,k]=(*seen[key],mx,my); x+=o.shape[1]+2; h=max(h,o.shape[0])
    big=big[:y+h]; subs=[]; an=[]
    for a,n in enumerate(TM):
        fr=[]
        for i in range(len(TM[n])-1): X,Y,w,h_,mx,my=pos[n,i]; subs.append(f'[sub_resource type="AtlasTexture" id="f_{a}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({X}, {Y}, {w}, {h_})\nmargin = Rect2({mx}, {my}, {W-w}, {H-h_})\n'); fr.append('{\n"duration": %.4f,\n"texture": SubResource("f_%d_%d")\n}'%((TM[n][i+1]-TM[n][i])*10,a,i))
        an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_side",\n"speed": 10.0\n}'%(', '.join(fr),'true' if n in LOOP else 'false',n))
    d=f'{GAME}/assets/characters/enemies/{id_}'; os.makedirs(d,exist_ok=True)
    for f,P in((id_,V.PAL1),(id_+'_sky',V.PAL2)): im=Image.fromarray(big,'P'); pal=np.zeros((256,3),np.uint8); pal[:len(P)]=P; im.putpalette(pal.tobytes()); im.save(f'{d}/{f}.png',transparency=0)
    open(f'{d}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n'%(len(subs)+2,id_,id_)+'\n'.join(subs)+'\n[resource]\nanimations = [%s]\n'%', '.join(an))
    tips={n:[[round(v,1) for v in(t[0]-R.OX,t[1]-R.OY)] for t in(R.tip(j[2])[1] for j in J if j[0]==n)] for n in('thrust','lunge','fling','cuts','to_sky','sky','reach')}
    json.dump(dict(id=id_,frame=[W,H],foot=[R.OX,R.OY],body=[92,190],hover=0,directions=['side'],pixel=2,fall=18,anchors={},times=TM,marks=MK,tips=tips),open(f'{d}/{id_}.json','w')); print(big.shape,len(cut),'pictures')
def verify(J):
    bad={}; last={}
    for n,k,p,_ in J:
        for m in R.check(p): bad.setdefault((n,m.rsplit(' ',1)[0] if m[-1].isdigit() else m),[]).append((k,m.rsplit(' ',1)[1]))
        r=R.solve(p)
        if k and last.get('n')==n:
            for q in('el','er','kl','kr'):
                d=np.hypot(*(np.array(r[q])-last[q])); e=q[1]; h=np.hypot(*(np.array(r['h'+e] if q[0]=='e' else r['f'+e])-last['h'+e if q[0]=='e' else 'f'+e])); d>52+h*1.2 and bad.setdefault((n,q+' flips'),[]).append(k)
        last={**{q:np.array(r[q]) for q in('el','er','kl','kr','hl','hr','fl','fr')},'n':n}
    for (n,m),k in bad.items(): print('  !',n,m,k[:14])
    print(len(J),'pictures looked at,',len(bad),'things wrong')
def sheet(names,out,Js,step=1,z=2,cols=8):
    L=[j for j in Js if j[0] in names][::step]; im=[Image.fromarray(V.rgba(one(j)[2])).crop((30,10,320,215)) for j in L]; r=-(-len(im)//cols); o=Image.new('RGB',(290*z//2*cols,205*z//2*r),(52,54,84))
    for i,m in enumerate(im): m=m.resize((290*z//2,205*z//2),0); o.paste(m,(i%cols*290*z//2,i//cols*205*z//2),m)
    o.save(out)
J=[]
if __name__=='__main__':
    J,TM,MK=jobs(); verify(J)
    if 'check' in WHAT: sys.exit()
    if 'show' in WHAT: sheet(WHAT[1].split(','),'/tmp/k4/vs.png',J,int(WHAT[2]) if len(WHAT)>2 else 1,2,7); sys.exit()
    with Pool(2) as pool: res={(n,k):o for n,k,o in pool.imap_unordered(one,J,8)}
    import pickle; pickle.dump((res,TM),open('/tmp/k4/vorath_pics.pkl','wb')); pack(res,TM,MK)
