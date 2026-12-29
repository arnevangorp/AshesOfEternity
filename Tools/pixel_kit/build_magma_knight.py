"""Every movement of the Magma Knight (magma_knight2.py) in the game: python3 build_magma_knight.py [show]. A movement is a list of poses in time; in fast parts there are 30 pictures
a second, in slow parts 14. magma_lord.json gets the start time of every picture ("times") and the moments that matter ("marks"), the script of the boss reads both.
b_ = second half, with wings. u_ = the same blow, but the sword goes round behind him: for a player who stands higher up."""
from magma_knight2 import *; import json; from multiprocessing import Pool
sn=lambda t:math.sin(t*2*math.pi)
STEP=1/60.
I_=dict(REST); NAMES=[k for k in REST]
def at(keys,t):
    """pose at a moment. key: (time, pose, how it gets there)"""
    if t<=keys[0][0]: return dict(keys[0][1])
    for (t0,a,_),(t1,b,e) in zip(keys,keys[1:]):
        if t<=t1:
            k=(t-t0)/max(1e-6,t1-t0); k={'s':k*k*(3-2*k),'in':k*k,'out':1-(1-k)**2,'l':k,'hard':1-(1-k)**3}[e]; return {n:a[n]+(b[n]-a[n])*k for n in a}
    return dict(keys[-1][1])
def full(**k): return {**REST,**k}
def keys_of(L,b=None):
    out=[]; cur=full()
    for t,ch,e in L: cur=full(**ch) if ch.get('_new',1) else {**cur,**{k:v for k,v in ch.items() if k!='_new'}}; out.append((t,cur,e))
    return out
n0=lambda **k:dict(k,_new=0)
W1=dict(rot=-9,x=-16,y=24,hx=-150,hy=46,az=-140,el=16,h2x=66,h2y=112,f1x=-26,f2x=14,sw=26); M1=dict(rot=0,x=0,y=30,hx=-52,hy=124,az=-15,el=-12,h2x=110,h2y=130,f1x=-26,f2x=20); C1=dict(rot=8,x=16,y=28,hx=62,hy=72,az=108,el=-2,h2x=134,h2y=150,f1x=-26,f2x=28,sw=-30)
C2=dict(rot=-8,x=-14,y=26,hx=-160,hy=70,az=-126,el=10,h2x=84,h2y=128,f1x=-30,f2x=26,sw=40); UP=dict(rot=0,y=-10,hx=8,hy=-112,az=8,el=104,two=1,f1x=-8,f2x=8,sw=6); SL=dict(rot=0,y=52,hx=0,hy=150,az=0,el=-30,two=1,f1x=-34,f2x=34,lift=70,head=6)
MOVES=dict(
 combo=(2.15,[(0,{},'l'),(.36,W1,'s'),(.47,n0(az=-150,hx=-154,x=-20),'l'),(.535,M1,'in'),(.60,C1,'l'),(.72,n0(az=132,el=8,hx=52,rot=10),'out'),(.84,n0(az=126),'l'),(.90,dict(M1,sw=-20),'in'),(.97,C2,'l'),(1.10,n0(az=-148,el=20,rot=-10),'out'),(1.34,UP,'s'),(1.46,n0(el=116,y=-14),'l'),(1.505,dict(UP,hx=26,hy=20,az=82,el=34,y=20,lift=20,rot=4),'in'),(1.545,SL,'l'),(1.62,n0(y=58),'out'),(1.84,n0(y=50),'s'),(2.15,{},'s')],[(.47,.76),(.84,1.12),(1.46,1.66)],dict(hit1=.55,hit2=.91,hit3=1.53)),
 thrust=(1.45,[(0,{},'l'),(.40,dict(rot=-9,x=-26,y=34,hx=-108,hy=92,az=88,el=2,h2x=126,h2y=66,f1x=-34,f2x=24,sw=20),'s'),(.56,n0(x=-32,hx=-116,hot=1),'l'),(.625,dict(rot=11,x=34,y=42,hx=76,hy=76,az=90,el=0,h2x=40,h2y=150,f1x=-62,f2x=58,sw=-90,lift=50,hot=1),'in'),(1.0,n0(sw=-120,lift=70),'out'),(1.12,n0(hot=0,sw=-20),'s'),(1.45,{},'s')],[(.56,.70)],dict(go=.60,stop=.98)),
 leap=(1.55,[(0,{},'l'),(.30,dict(y=66,rot=-4,two=1,hx=-66,hy=120,az=-70,el=-24,f1x=-16,f2x=16,lift=-20),'s'),(.38,n0(y=70),'l'),(.52,dict(UP,y=-20,el=108,f1y=-34,f2y=-46,lift=-70),'out'),(.76,n0(el=120,lift=-40),'l'),(.83,dict(UP,hx=26,hy=30,az=82,el=32,y=10,f1y=-10,f2y=-10,lift=40,rot=4),'in'),(.87,SL,'l'),(.95,n0(y=64),'out'),(1.22,n0(y=52),'s'),(1.55,{},'s')],[(.76,1.0)],dict(up=.40,land=.86)),
 plant=(3.0,[(0,{},'l'),(.34,dict(two=1,hx=0,hy=-26,az=0,el=-80,y=-8,sw=10),'s'),(.44,n0(y=-10),'l'),(.51,dict(two=1,hx=0,hy=112,az=0,el=-86,y=50,f1x=-26,f2x=26,lift=60,head=8),'in')]+[(.51+i*.12,n0(y=50+(i%2)*3,rot=(-1,1)[i%2],lift=30+10*(i%2)),'l') for i in range(1,17)]+[(2.62,n0(y=30,hy=90),'s'),(3.0,{},'s')],[(.44,.6)],dict(hit=.50,end=2.4)),
 greet=(1.7,[(0,{},'l'),(.36,dict(y=26,hx=-110,hy=130,az=-60,el=-60,rot=4,head=8),'s'),(.52,dict(y=-10,hx=-152,hy=-54,az=-70,el=66,rot=-5,head=-9,h2x=150,h2y=90,sw=60,lift=50,f1x=-18,f2x=18,open=1.1),'out')]+[(.52+i*.075,n0(rot=-5+(i%2)*2,head=-9+(i%2)*4,y=-10+(i%2)*2),'l') for i in range(1,10)]+[(1.7,{},'s')],[],dict(roar=.52)),
 hurt=(.4,[(0,dict(rot=-7,x=-10,y=16,head=-10),'l'),(.12,n0(rot=-9),'out'),(.4,{},'s')],[],{}))
B_ONLY=dict(
 whirl=(2.35,None,[],dict(go=.42,stop=1.80)),
 gust=(1.25,[(0,{},'l'),(.40,dict(y=-14,open=1.15,flap=-30,rot=-3,hx=-150,hy=130,h2x=150,h2y=110,head=-6),'s'),(.52,n0(flap=-34),'l'),(.62,dict(y=26,open=1.0,flap=36,rot=3,hx=-110,hy=170,h2x=110,h2y=160,head=8,f1x=-20,f2x=20),'in'),(.80,n0(flap=26),'out'),(1.25,{},'s')],[],dict(throw=.57)),
 rise=(.45,[(0,{},'l'),(.20,dict(y=56,open=.9,flap=-30,f1x=-10,f2x=10),'s'),(.32,dict(y=-10,open=1.1,flap=34,f1y=-10,f2y=-24),'in'),(.45,dict(y=-6,open=1.05,flap=0,f1y=-14,f2y=-30,hx=-128,hy=120),'out')],[],{}),
 dive=(.6,[(0,dict(y=-6,open=1.05,flap=-10,f1y=-14,f2y=-30,hx=-128,hy=120),'l'),(.22,dict(UP,y=-18,el=112,open=1.15,flap=-34,f1y=-30,f2y=-44),'s'),(.42,n0(el=118),'l'),(.50,dict(two=1,hx=0,hy=70,az=0,el=-86,open=.45,flap=-40,f1y=-40,f2y=-52,y=0),'in'),(.6,n0(),'l')],[(.42,.55)],{}),
 land=(.8,[(0,dict(SL,open=1.0,flap=20),'l'),(.10,n0(y=66,flap=34),'out'),(.36,n0(y=52,flap=6),'s'),(.8,{},'s')],[(0,.1)],{}))
def whirl(t):
    a=full(); w=full(rot=-7,x=-10,y=32,hx=-150,hy=92,az=-150,el=2,h2x=90,h2y=110,f1x=-26,f2x=26,open=.5,flap=-6)
    if t<.36: return at([(0,a,'l'),(.36,w,'s')],t)
    k=min(1.,(t-.42)/1.38) if t>.42 else 0.
    if t<1.80:
        az=-150+360*4*max(0,(t-.36))/1.44; z=math.radians(az); return dict(w,az=az,hx=8+128*math.sin(z),hy=84+36*math.cos(z),rot=6*math.sin(z),x=8*math.sin(z),h2x=8-120*math.sin(z)*.9,h2y=96-20*math.cos(z),y=32+4*math.cos(z*2),open=.75,flap=8+8*math.sin(z*2),f1y=-6*max(0,math.sin(z)),f2y=-6*max(0,-math.sin(z)),hot=1)
    e=full(rot=9,x=14,y=46,hx=-96,hy=172,az=-60,el=-60,h2x=120,h2y=160,f1x=-30,f2x=30,open=.45,head=10); f={**w,'az':-150.,'hx':-150.}; return at([(1.80,f,'l'),(2.0,e,'out'),(2.35,a,'s')],t)
KN=dict(y=70,two=1,hx=0,hy=92,az=0,el=-88,head=10,f1x=-14,f2x=20,open=.18,lift=30)
def loops():
    L={}
    L['idle']=(1.4,10,lambda t:full(y=5+4*sn(t),hy=190+3*sn(t-.1),rot=.8*sn(t),head=-1.2*sn(t-.1),wave=2*math.pi*t,amp=9,open=.55+.05*sn(t),flap=3*sn(t-.2)))
    L['walk']=(.92,12,lambda t:full(y=8-7*abs(sn(t)),x=5*sn(t+.12),rot=2.6*sn(t+.05),head=-2*sn(t),f1y=-30*max(0,sn(t)),f1x=7*sn(t+.25),f2y=-30*max(0,-sn(t)),f2x=7*sn(t+.25),hx=-143+7*sn(t+.1),hy=184+5*sn(2*t),h2x=113+9*sn(t+.1),h2y=184-8*sn(t),az=-72,el=-54+3*sn(t),wave=2*math.pi*t,amp=15,sw=18,lift=14,open=.6+.06*sn(2*t),flap=6*sn(2*t),tilt=4*sn(t+.2)))
    L['pant']=(1.5,10,lambda t:full(**{**KN,'y':70+7*sn(t),'head':9+5*sn(t-.08),'rot':1.5*sn(t),'wave':2*math.pi*t,'amp':6,'open':.16+.05*sn(t)}))
    return L
FLY=lambda t:full(y=-6-9*sn(t+.1),open=1.02+.12*math.cos(2*math.pi*t),flap=30*sn(t),f1y=-14+5*sn(t+.2),f2y=-30+6*sn(t+.3),hx=-128+4*sn(t),hy=120+8*sn(t+.2),az=-66,el=-46+5*sn(t+.2),h2x=122,h2y=150+8*sn(t+.2),tilt=5*sn(t))
def sample(T_,fn,fast):
    """moments of the pictures: 30 a second in the fast parts, else 14"""
    t=0.; o=[]
    while t<T_-1e-4: o.append(round(t,4)); t+=1/30. if any(a-1e-3<=t<b for a,b in fast) else 1/14.
    return o
def jobs():
    J=[]; TM={}; MK={}
    def add(n,times,fn,T_,b,fast=(),up=False,sim=True):
        v=0.; sw=fn(0)['sw']; q=0.; li=fn(0)['lift']; vl=0.; ph=0.; S_={}; P0=fn(0); N=int(round(T_/STEP))+1
        for i in range(N):                                               # the cape follows a little later than the body
            p=fn(min(T_,i*STEP)); mv=(p['hx']-P0['hx'])*.10+(p['x']-P0['x'])*1.6; tg=p['sw']-mv/STEP*.09; v+=((tg-sw)*150-v*13)*STEP; sw+=v*STEP; vl+=((p['lift']-(p['y']-P0['y'])/STEP*.10-li)*150-vl*14)*STEP; li+=vl*STEP; ph+=STEP*(5.+abs(v)*.02); S_[i]=(float(np.clip(sw,-190,190)),float(np.clip(li,-110,120)),ph); P0=p
        for k,t in enumerate(times):
            p=fn(t); 
            if sim: p['sw'],p['lift'],p['wave']=S_[min(N-1,int(round(t/STEP)))]
            if b: p['rage']=1.
            tr=[]
            if any(a-1e-3<=t<=e for a,e in fast): tr=[fn(max(0,t-.055*(1-j/7))) for j in range(8)]
            if up:
                for z in [p]+tr: z['az']=180-z['az']; z['hy']-=26*math.cos(math.radians(z['az']))*-1*.8
            J.append((n,k,p,tr))
        TM[n]=[*times,round(T_,4)]
    for b in(0,1):
        pre='b_' if b else ''; ex=lambda p,b=b:p
        for n,(T_,L,fast,mk) in MOVES.items():
            ks=[(t,dict(p,open=max(p['open'],.92) if b and 0<i<len(L)-1 and n!='plant' else p['open']),e) for i,(t,p,e) in enumerate(keys_of(L))]; fn=lambda t,ks=ks:at(ks,t); tm=sample(T_,fn,fast)
            add(pre+n,tm,fn,T_,b,fast); MK[n]=mk
            if n in('combo','leap'): add(pre+'u_'+n,tm,fn,T_,b,fast,True)
        for n,(T_,c,fn) in loops().items(): add(pre+n,[round(T_*i/c,4) for i in range(c)],lambda t,fn=fn,T_=T_:fn(t/T_),T_,b,(),False,False)
        d=[(0,full(rot=-6,y=14,head=-8),'l'),(.25,full(y=40,rot=5,hx=-90,hy=150,head=10),'s'),(.62,full(**KN),'s'),(.75,full(**{**KN,'y':80,'head':18}),'out'),(1.0,full(**{**KN,'y':76,'head':16}),'s')]
        if b: d=[(t,dict(p,open=(.55,.45,.2,.08,.04)[i]),e) for i,(t,p,e) in enumerate(d)]
        fn=lambda t,d=d:at(d,t) if t<1.0 else full(**{**KN,'y':76+3*sn((t-1)/2),'head':16+2*sn((t-1)/2-.1),'open':.04}); add(pre+'down',[i*.09 for i in range(11)]+[1.0+i*.5 for i in range(4)],fn,3.0,b)
    for n,(T_,L,fast,mk) in B_ONLY.items():
        if n=='whirl': add('b_whirl',[i/20. for i in range(8)]+[round(.40+i/30.,4) for i in range(42)]+[1.8+i/14. for i in range(8)],whirl,T_,1,[(.40,1.80)])
        else: ks=keys_of(L); add('b_'+n,sample(T_,None,fast),lambda t,ks=ks:at(ks,t),T_,1,fast)
        MK[n]=mk
    add('b_fly',[i*.07 for i in range(10)],lambda t:FLY(t/.7),.7,1,(),False,False)
    add('kneel',[0,.2,.4,.6],lambda t:full(**{**KN,'y':72+3*sn(t/.8),'head':16,'wave':t*7.85}),.8,0,(),False,False)
    def burn(t): k=min(1,t/1.0); return full(**{**KN,'y':72-22*k+(int(t*16)%2)*3,'head':16-26*k,'rage':1. if t>.45 else 0.,'wave':t*9,'amp':12+14*k,'lift':30+50*k,'burn':max(0.,(k-.3)/.7)})
    add('burn',[i*.11 for i in range(10)],burn,1.1,0,(),False,False); J[:]=[j if j[0]!='burn' else (*j[:2],dict(j[2],open=-1.),j[3]) for j in J]
    add('fold',[i*.07 for i in range(6)],lambda t:full(**{**KN,'y':66-20*t/.42,'open':.02+.25*t/.42,'head':-4}),.42,1)
    ok=[(0,full(**{**KN,'y':60,'open':.2,'head':6}),'l'),(.16,full(y=-14,open=1.2,flap=-10,hx=-154,hy=-40,az=-74,el=60,h2x=152,h2y=100,head=-10,f1x=-18,f2x=18),'out'),(.30,full(y=-6,open=1.12,flap=6,hx=-152,hy=-34,az=-74,el=62,h2x=150,h2y=104,head=-8,f1x=-18,f2x=18),'s')]; add('open',[i*.034 for i in range(9)],lambda t:at(ok,t),.31,1,[(0,.12)])
    return J,TM,MK
def one(j):
    n,k,p,tr=j; o=picture(p,trail_of(tr) if tr else None)
    if n.endswith('down'):
        d=min(3,k//2); o=np.where((o>=F0),np.maximum(o.astype(int)-d,R0+3),o).astype(np.uint8)
    return n,k,o
LOOP={'idle','walk','pant','fly','kneel'}
def pack(R,TM,MK,id_='magma_lord'):
    cut=[]
    for (n,k),o in R.items(): ys=np.where(o.any(1))[0]; xs=np.where(o.any(0))[0]; cut.append((n,k,xs[0],ys[0],o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]))
    cut.sort(key=lambda c:-c[4].shape[0]); SW_=3000; big=np.zeros((9000,SW_),np.uint8); x=y=h=0; pos={}; seen={}
    for n,k,mx,my,o in cut:
        key=(o.shape,o.tobytes())
        if key in seen: pos[n,k]=(*seen[key],mx,my); continue
        if x+o.shape[1]+2>SW_: x=0; y+=h+2; h=0
        big[y:y+o.shape[0],x:x+o.shape[1]]=o; seen[key]=(x,y,o.shape[1],o.shape[0]); pos[n,k]=(*seen[key],mx,my); x+=o.shape[1]+2; h=max(h,o.shape[0])
    big=big[:y+h]; subs=[]; an=[]
    for a,n in enumerate(TM):
        c=len(TM[n])-1; fr=[]
        for i in range(c): X,Y,w,h_,mx,my=pos[n,i]; subs.append(f'[sub_resource type="AtlasTexture" id="f_{a}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({X}, {Y}, {w}, {h_})\nmargin = Rect2({mx}, {my}, {W-w}, {H-h_})\n'); fr.append('{\n"duration": %.4f,\n"texture": SubResource("f_%d_%d")\n}'%((TM[n][i+1]-TM[n][i])*10,a,i))
        an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_side",\n"speed": 10.0\n}'%(', '.join(fr),'true' if n.replace('b_','') in LOOP else 'false',n))
    d=f'{GAME}/assets/characters/enemies/{id_}'; Image.fromarray(rgba(big)).save(f'{d}/{id_}.png'); json.dump(dict(id=id_,frame=[W,H],foot=[OX,OY],body=[84,142],hover=0,directions=['side'],pixel=2,fall=11,anchors={},times=TM,marks=MK),open(f'{d}/{id_}.json','w'),separators=(',',':'))
    open(f'{d}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(subs)+2,id_,id_,'\n'.join(subs),', '.join(an))); print(big.shape,len(subs),'pictures')
if __name__=='__main__':
    J,TM,MK=jobs()
    with Pool(2) as p: R={(n,k):o for n,k,o in p.imap_unordered(one,J,chunksize=8)}
    pack(R,TM,MK); BGc=(122,100,110)
    def strip(n,cols=10,c=(50,16,220,158)):
        k=len(TM[n])-1; w,h=c[2]-c[0],c[3]-c[1]; im=Image.new('RGB',(cols*w,-(-k//cols)*h),BGc)
        for i in range(k): o=Image.fromarray(rgba(R[n,i][c[1]:c[3],c[0]:c[2]])); im.paste(o,(i%cols*w,i//cols*h),o)
        return im
    for n in sys.argv[1:]: strip(n).save(f'/tmp/v3/s_{n}.png')
