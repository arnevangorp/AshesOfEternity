"""All movements of Dray, both lives. Usage: python build_dray.py            sheets for the game
       python build_dray.py show combo right 1     frames of one move -> /tmp/wd/dm.png   (view, 1 = second life)"""
from dray_puppet import *; import json
from multiprocessing import Pool
GD=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','characters','enemies'))
k=lambda e='m',**p:(p,e)
def idle(v,sky):
    n=12; S=S0 if v=='right' else D0; o={}
    for i in range(n+1): a=math.sin(2*math.pi*i/n); b=math.cos(2*math.pi*i/n); q=dict(h=.7+.7*a,R=(S['R'][0],S['R'][1]+.8*b),L=(S['L'][0],S['L'][1]+.8*b),hd=(0,.4*b),th=S['th']+1.6*b); sky and q.update(fl=(-3.5,-3-1.5*a),fr=(3.5,-1-1.5*a),L=(S['L'][0]+3,S['L'][1]-6+b),glow=.8); o[i]=k('l',**q)
    return o,n,True
def walk(v,sky):
    n=12; o={}
    for i in range(n+1):
        t=2*math.pi*i/n; s,c=math.sin(t),math.cos(t)
        if sky: o[i]=k('l',lean=9 if v=='right' else 2*s,vx=3.4 if v=='right' else 0,vy=-1.4 if v!='right' else 0,h=1+s,fl=(-9 if v=='right' else -3,-4-s),fr=(-3 if v=='right' else 4,-2-s),R=((-7,17) if v=='right' else (-15,18)),L=((9,10+s) if v=='right' else (15,13+s)),th=(150+3*s if v=='right' else 158+2*s),glow=.8)
        elif v=='right': o[i]=k('l',lean=5,vx=2.2,h=1.1*abs(c),fl=(-11*c,-4*max(0,s)),fr=(11*c,-4*max(0,-s)),R=(-3-2*c,20),L=(4*c,20),th=146+3*s,hd=(1,0))
        else: o[i]=k('l',lean=1.6*s,h=1.*abs(c),fl=(-5,-4.5*max(0,s)),fr=(5,-4.5*max(0,-s)),R=(-14,20+s),L=(13,20-s),th=154+3*s,x=.8*s)
    return o,n,True
def combo(v,sky):
    if v=='right': return {0:k(),5:k('o',R=(-12,-4),L=(-2,8),th=-168,lean=-9,x=-3,h=2,hd=(1,0)),6:k(R=(-13,-4),L=(-2,8),th=-172,lean=-10,x=-4,h=2),8:k('i',R=(20,6),L=(-10,14),th=28,lean=14,x=8,h=3,fl=(-13,0),fr=(15,0),trail=1,vx=5),10:k('o',R=(16,16),L=(-10,14),th=62,lean=15,x=9,h=4,fl=(-13,0),fr=(15,0),vx=1),
        12:k(R=(-4,20),L=(0,14),th=118,lean=6,x=5,h=6,fl=(-10,0),fr=(13,0)),14:k('i',R=(16,-14),L=(-9,10),th=-62,lean=-5,x=10,h=-2,fl=(-14,0),fr=(12,-1),trail=1,vx=3),16:k('o',R=(8,-19),L=(-6,4),th=-104,lean=-8,x=8,h=-3,fl=(-12,0),fr=(11,0)),
        19:k('o',R=(-5,-19),two=1,th=-154,lean=-13,x=4,h=-4,fl=(-8,0),fr=(8,0)),21:k(R=(-7,-19),two=1,th=-162,lean=-15,x=3,h=-4,fl=(-8,0),fr=(8,0)),23:k('i',R=(20,17),two=1,th=34,lean=24,x=13,h=11,fl=(-15,0),fr=(19,0),trail=1,vx=6),25:k('o',R=(20,19),two=1,th=38,lean=25,x=13,h=12,fl=(-15,0),fr=(19,0)),28:k(R=(19,19),two=1,th=37,lean=23,x=12,h=11,fl=(-14,0),fr=(18,0)),31:k()},32,False
    return {0:k(),5:k('o',bd=1,R=(9,0),L=(13,14),th=-28,lean=7,x=4,h=1,hd=(-1,0)),6:k(bd=1,R=(10,0),L=(14,14),th=-32,lean=8,x=4,h=1),8:k('i',bd=1,R=(-15,12),L=(16,6),th=186,lean=-8,x=-5,h=4,fl=(-11,2),fr=(9,0),trail=1,vy=-2),10:k('o',bd=1,R=(-19,6),L=(16,8),th=214,lean=-9,x=-6,h=4,fl=(-11,2),fr=(9,0)),
        12:k(bd=1,R=(-18,3),L=(12,8),th=222,lean=-9,x=-5,h=2),14:k('i',bd=1,R=(13,10),L=(16,12),th=-8,lean=8,x=6,h=4,fl=(-9,0),fr=(12,2),trail=1),16:k('o',bd=1,R=(12,-4),L=(15,8),th=-50,lean=6,x=5,h=0),
        19:k('o',R=(-2,-20),two=1,th=-98,lean=-2,x=0,h=-4,back=1),21:k(R=(-3,-21),two=1,th=-104,lean=-3,h=-4,back=1),22:k('l',R=(-1,-14),two=1,th=-92,ln=.55,h=-1,back=1),23:k('l',R=(0,18),two=1,th=90,ln=1.05,h=11,hd=(0,2),fl=(-12,1),fr=(12,1),stab=.9),25:k(R=(0,20),two=1,th=90,ln=1.,h=13,hd=(0,3),fl=(-12,1),fr=(12,1)),28:k(R=(0,20),two=1,th=90,h=12,hd=(0,3),fl=(-12,1),fr=(12,1)),31:k()},32,False
def thrust(v,sky):
    if v=='right': return {0:k(fade=.98,vx=6,lean=16,h=6,R=(-10,8),th=6),4:k('o',fade=0,vx=6,lean=8,h=7,R=(-13,6),L=(16,2),th=3,fl=(-12,0),fr=(12,0),x=-4),6:k('o',lean=2,h=8,R=(-15,5),L=(18,0),th=1,fl=(-13,0),fr=(12,0),x=-6),8:k('i',lean=20,h=9,R=(23,3),L=(-14,8),th=2,fl=(-21,0),fr=(20,0),x=12,stab=1.,vx=8),10:k(lean=21,h=9,R=(23,3),L=(-15,8),th=2,fl=(-21,0),fr=(20,0),x=13,stab=.6,vx=3),13:k(lean=18,h=8,R=(22,5),L=(-13,10),th=6,fl=(-19,0),fr=(18,0),x=11),17:k()},18,False
    return {0:k(fade=.98,h=6,R=(-13,2),th=70,ln=.6),4:k('o',fade=0,h=6,R=(-14,0),L=(8,4),th=76,ln=.55,lean=-5,vy=-2),6:k('o',h=7,R=(-15,-2),L=(10,2),th=78,ln=.5,lean=-7),8:k('i',h=9,R=(-3,16),L=(15,10),th=90,ln=1.15,lean=3,fl=(-13,-3),fr=(9,2),stab=1.,vy=-4,hd=(0,2)),10:k(h=9,R=(-3,17),L=(15,10),th=90,ln=1.12,lean=3,fl=(-13,-3),fr=(9,2),stab=.6,hd=(0,2)),13:k(h=8,R=(-4,17),L=(15,12),th=94,ln=1.05,fl=(-11,-2),fr=(8,1)),17:k()},18,False
def vanish(v,sky): return {0:k(),2:k('o',h=5,lean=6 if v=='right' else 0,R=(-6,12),L=(4,10),fade=.05),9:k('i',h=8,lean=14 if v=='right' else 0,R=(-6,8),L=(6,6),fade=1.05,vy=3)},10,False
def plunge(v,sky):
    x=(8 if v=='right' else 0); f=dict(fl=(-13,0),fr=(13,0)) if v=='right' else dict(fl=(-11,1),fr=(11,1))
    return {0:k(),5:k('o',R=(x*.6,-16),two=1,th=90,ln=.95,h=-4,lean=-6 if v=='right' else 0,back=0),8:k(R=(x*.5,-20),two=1,th=90,h=-6,lean=-9 if v=='right' else 0,vy=1.5,glow=2),10:k('i',R=(x+4 if x else 0,12),two=1,th=90,ln=.72,h=13,lean=15 if x else 0,hd=(0,3),vy=-5,**f),13:k(R=(x+4 if x else 0,13),two=1,th=90,ln=.70,h=14,lean=16 if x else 0,hd=(0,3),vy=2.6,glow=2,**f),18:k(R=(x+4 if x else 0,13),two=1,th=90,ln=.70,h=13,lean=14 if x else 0,hd=(0,3),vy=2.,**f),21:k()},22,False
def wave(v,sky):
    if v=='right': return {0:k(),5:k('o',R=(-13,17),L=(8,8),th=158,lean=9,h=9,x=2,fl=(-12,0),fr=(12,0)),6:k(R=(-14,17),L=(8,8),th=160,lean=10,h=10,x=2,fl=(-12,0),fr=(12,0)),8:k('i',R=(15,-15),L=(-12,12),th=-58,lean=-7,h=-4,x=-3,fl=(-9,0),fr=(12,-2),trail=1,vx=-4),10:k('o',R=(11,-19),L=(-14,12),th=-84,lean=-12,h=-5,x=-7,fl=(-9,0),fr=(10,-2),vx=-3),13:k(R=(9,-17),L=(-12,14),th=-84,lean=-9,h=-2,x=-6),16:k()},17,False
    return {0:k(),5:k('o',bd=1,R=(-17,12),L=(10,8),th=172,lean=-8,h=8),6:k(bd=1,R=(-18,12),L=(10,8),th=176,lean=-9,h=9),8:k('i',bd=1,R=(12,-14),L=(15,14),th=-46,lean=8,h=-3,trail=1,vy=2),10:k('o',bd=1,R=(9,-18),L=(16,14),th=-70,lean=9,h=-4,vy=2,back=1),13:k(bd=1,R=(6,-16),L=(15,16),th=-74,lean=6,h=-2,back=1),16:k()},17,False
def spin(v,sky): return {i:k('l') for i in range(12)},12,True
def rise(v,sky):
    x=1 if v=='right' else 0; return {0:k(),4:k('o',h=16,R=(-9 if x else -15,16),L=(4 if x else 14,18),th=160,lean=14*x,fl=(-9,0),fr=(9,0)),6:k('i',h=-5,R=(2*x,-19),two=1,th=-92 if not x else -110,back=1-x,fl=(-3,-1),fr=(4,-3),vy=-7),11:k(h=-3,R=(2*x-1,-20),two=1,th=-96 if not x else -128,back=1-x,fl=(-5,-6),fr=(3,-8),vy=-1.5,glow=2)},12,False
def dive(v,sky):
    x=1 if v=='right' else 0; f=lambda q:k('l',h=-2,R=(7 if x else 0,14+q),two=1,th=72 if x else 90,ln=1.1,lean=24*x,fl=(-9 if x else -4,-9),fr=(-3 if x else 4,-13),vy=9+q,hd=(0,1),stab=.35+.15*q); return {0:f(0),1:f(1),2:f(0),3:f(1),4:f(0)},4,True
def land(v,sky):
    x=1 if v=='right' else 0; p=dict(h=19,R=(12 if x else 0,6),two=1,th=90,ln=.60,lean=20*x,hd=(0,4),fl=(-13,0) if x else (-12,1),fr=(12,0) if x else (11,1)); return {0:k('l',vy=7,**p),2:k('l',vy=-4,**p),7:k(vy=.4,**dict(p,h=18)),11:k()},12,False
def cast(v,sky):
    x=1 if v=='right' else 0; return {0:k(),4:k('o',bd=1,L=(3 if x else 5,14),R=(-9 if x else -16,18),th=156,lean=-6*x,h=4,glow=.6,hd=(0,2)),8:k('o',bd=1,L=(21,-12) if x else (15,-16),R=(-10 if x else -18,17),th=152,lean=5*x,h=-2,glow=1.,vy=2.4,vx=-2*x),17:k(bd=1,L=(22,-13) if x else (16,-18),R=(-11 if x else -18,16),th=152,lean=6*x,h=-3,glow=1.,vy=2.8,vx=-2*x,fl=(-6,-1),fr=(7,-2)),21:k()},22,False
def sky_(v,sky):
    x=1 if v=='right' else 0; q=dict(R=(3,-21) if x else (-6,-21),th=-90,L=(-10,-2) if x else (17,-2),back=1-x); return {0:k(),4:k('o',h=8,R=(-4 if x else -14,12),th=150 if not x else 130),7:k('i',h=-5,vy=-5,**q),9:k(h=-4,vy=3,glow=1,**q),20:k(h=-5,vy=3.2,glow=1,hd=(0,-1),**q),24:k()},25,False
def rings(v,sky):
    x=1 if v=='right' else 0; p=dict(R=(9 if x else 0,9),two=1,th=90,ln=.80,h=3); o={0:k(),4:k('o',R=(8*x,-10),two=1,th=90,h=-3),6:k('i',vy=-4,**dict(p,h=8))}
    for i in range(7,31): b=((i-7)%8)/8.; o[i]=k('l',vy=3.4*(1-b),glow=2,hd=(0,2-3*(1-b)),**dict(p,h=3+3*(1-b)**2))
    o[34]=k(); return o,35,False
def crown(v,sky):
    x=1 if v=='right' else 0; q=dict(R=(-17,-9) if x else (-23,-9),L=(19,-10) if x else (23,-9),th=-150,glow=2,bd=1,fl=(-5,-5),fr=(3,-7)); return {0:k(),4:k('o',R=(-2 if x else -8,10),L=(4 if x else 8,10),th=150,h=8,hd=(0,3)),8:k('o',h=-4,lean=-5*x,vy=4,hd=(0,-1),**q),24:k(h=-3,lean=-4*x,vy=3,hd=(0,-1),**q),28:k()},29,False
def dash(v,sky):
    if v=='right': return {0:k(),4:k('o',R=(-15,12),L=(10,10),th=176,lean=16,h=12,x=-3,fl=(-14,0),fr=(12,0)),6:k(R=(-16,12),L=(10,10),th=180,lean=18,h=13,x=-4,fl=(-14,0),fr=(12,0)),8:k('i',R=(21,8),L=(-14,6),th=-12,lean=24,h=10,x=12,fl=(-22,0),fr=(20,0),trail=1,vx=9),11:k('o',R=(18,-2),L=(-15,8),th=-40,lean=16,h=9,x=12,fl=(-20,0),fr=(18,0),vx=4),15:k()},16,False
    return {0:k(),4:k('o',bd=1,R=(-18,10),L=(9,8),th=196,h=11,lean=-6,fl=(-11,0),fr=(10,0)),6:k(bd=1,R=(-18,9),L=(9,8),th=200,h=12,lean=-7,fl=(-11,0),fr=(10,0)),8:k('i',bd=1,R=(15,12),L=(16,8),th=-6,h=11,lean=8,fl=(-13,0),fr=(13,2),trail=1,vy=-6),11:k('o',bd=1,R=(15,2),L=(16,10),th=-36,h=9,lean=8,fl=(-12,0),fr=(12,1),vy=-2),15:k()},16,False
def hurt(v,sky): x=1 if v=='right' else 0; return {0:k(lean=-12 if x else 7,h=3,hd=(-2,1),R=(8,10) if x else (-17,10),L=(-9,8) if x else (17,8),x=-3,vx=-3*x),3:k(lean=-5 if x else 3,h=2)},3,False
def down(v,sky):
    x=1 if v=='right' else 0; p=dict(h=21,R=(13 if x else -9,-3),th=92,ln=.92,L=(3 if x else 9,20),lean=14*x,hd=(1*x,5),fl=(-13,0) if x else (-10,1),fr=(10,0) if x else (9,1),back=0); o={0:k(lean=-9*x,h=2,R=(6,8) if x else (-15,12),th=60 if x else 120),4:k(h=9,R=(12 if x else -10,0),th=88,lean=6*x),10:k('i',**p)}
    for i in range(11,27): b=math.sin((i-10)/16*2*math.pi); o[i]=k('l',**dict(p,h=21-.9*b,hd=(1*x,5-.7*b)))
    return o,26,False
MOVES=dict(idle=(idle,8),walk=(walk,12),combo=(combo,15),thrust=(thrust,15),vanish=(vanish,16),plunge=(plunge,14),wave=(wave,15),dash=(dash,15),spin=(spin,18),rise=(rise,14),dive=(dive,14),land=(land,14),cast=(cast,12),sky=(sky_,12),rings=(rings,12),crown=(crown,12),hurt=(hurt,12),down=(down,11))
ONLY={'dray':('cast','sky','rings','crown'),'dray_sky':()}
def spinframes(cos):
    """round and round: he is seen from all four sides while he turns"""
    out=[]
    for i in range(12):
        v,fl=(('down',0),('right',0),('up',0),('right',1))[i//3]; t=(i%3)/3.
        th={'down':150-90*t,'right':(60-90*t) if not fl else (-60+90*t),'up':150-90*t}[v]; b=dict(S0 if v=='right' else D0,R=(15,4) if v=='right' else (-15,5),L=(-12,2) if v=='right' else (15,4),th=th,h=5,lean=6 if v=='right' else 0,vx=4 if v=='right' else 0,fl=(-9,0),fr=(9,0),x=0); r=Rig(v); [r.cloth(r.joints(b),dict(b,vx=2.2*(1 if v=='right' else 0),vy=-.6),q==0) for q in range(9)]; r.t=i; r.cape.p[:,1:,0]=FX*0+(r.cape.p[:,1:,0]-r.cape.p[:,:1,0])*(1.4 if v!='right' else 1.1)+r.cape.p[:,:1,0]
        o,_=r.frame(b,[],cos); o=o if not fl else np.roll(o[:,::-1],1,1); f=cv(W0,H0); Y,X=grid(f); an=(np.degrees(np.arctan2((Y-(FY-34))/.42,X-FX))+720)%360; d=np.hypot(X-FX,(Y-(FY-34))/.42); hd=(150-i*30+720)%360
        for bk in(1,0):
            for w,c in((26,AUR[0]),(17,AUR[1]),(9,AUR[2]),(4,AUR[4])): ag=(an-hd)%360; q=(d<92)&(d>92-w*(1-ag/250.))&(ag<250)&((Y<FY-34) if bk else (Y>=FY-34))&(bayer(H0,W0)<(1.05-ag/330.)); (ink(f,q,c))
            if bk: z=f.copy(); over(z,o); f=z
        out.append(f)
    return out
def make(a):
    name,v,cos=a
    if name=='spin': return a,(spinframes(bool(cos)) if v=='down' else [])
    ks,n,loop=MOVES[name][0](v,bool(cos)); return a,play(v,ks,n,bool(cos),loop)[0]
def pack(body,F):
    """every picture is cut to what is on it; the sheet stays small"""
    items=[]; 
    for key,fr in F.items():
        for i,o in enumerate(fr):
            a=o[...,3]>0; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; b=(0,0,1,1) if not len(ys) else (int(xs[0]),int(ys[0]),int(xs[-1]-xs[0]+1),int(ys[-1]-ys[0]+1)); items.append([key,i,b,o])
    uniq={}; 
    for it in items: x,y,w,h=it[2]; it.append(it[3][y:y+h,x:x+w].tobytes()+bytes([w%256,h%256])); uniq.setdefault(it[4],None)
    first={}; [first.setdefault(it[4],it) for it in items]; order=sorted(first.values(),key=lambda it:-it[2][3]); SW=2048; x=y=rh=0; pos={}
    for it in order:
        w,h=it[2][2],it[2][3]
        if x+w+1>SW: x=0; y+=rh+1; rh=0
        pos[it[4]]=(x,y); x+=w+1; rh=max(rh,h)
    sh=np.zeros((y+rh,SW,4),np.uint8)
    for it in order: X,Y=pos[it[4]]; bx,by,w,h=it[2]; sh[Y:Y+h,X:X+w]=it[3][by:by+h,bx:bx+w]
    subs=[]; ids={}; an={}
    for it in items:
        X,Y=pos[it[4]]; bx,by,w,h=it[2]; q=(X,Y,w,h,bx,by)
        if q not in ids: ids[q]=len(subs); subs.append(f'[sub_resource type="AtlasTexture" id="f{len(subs)}"]\natlas = ExtResource("1")\nregion = Rect2({X}, {Y}, {w}, {h})\nmargin = Rect2({bx}, {by}, {W0-w}, {H0-h})\n')
        an.setdefault(it[0],[]).append(ids[q])
    out=f'{GD}/{body}'; os.makedirs(out,exist_ok=True); Image.fromarray(sh).save(f'{out}/{body}.png'); L=[]
    for (name,v),fr in an.items(): L.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_%s",\n"speed": %.1f\n}'%(', '.join('{\n"duration": 1.0,\n"texture": SubResource("f%d")\n}'%i for i in fr),'true' if name in('idle','walk','spin','dive') else 'false',name,v,MOVES[name][1]))
    open(f'{out}/{body}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(subs)+2,body,body,'\n'.join(subs),', '.join(L)))
    json.dump(dict(id=body,pixel=2,frame=[W0,H0],foot=[FX,FY],body=[60,148],hover=0,fall=11,directions=['down','right','up'],anchors={}),open(f'{out}/{body}.json','w')); print(body,sh.shape,len(items),'pictures')
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='show':
        n,v,c=sys.argv[2],sys.argv[3],int(sys.argv[4]) if len(sys.argv)>4 else 0; fr=make((n,v,c))[1]; st=int(sys.argv[5]) if len(sys.argv)>5 else 1; fr=fr[::st]; cols=min(8,len(fr)); rows=-(-len(fr)//cols); W=cv(190*cols,150*rows); W[:]=(98,86,150,255)
        for i,o in enumerate(fr): over(W,o[42:192,55:245],i%cols*190,i//cols*150)
        Image.fromarray(big(W,1 if cols>5 else 2)[...,:3]).save('/tmp/wd/dm.png'); sys.exit()
    jobs=[(n,v,c) for c in(0,1) for n in MOVES for v in('down','right','up') if n not in ONLY[('dray','dray_sky')[c]]]
    with Pool(2) as p: R=p.map(make,jobs,chunksize=1)
    for c,b in enumerate(('dray','dray_sky')):
        F={(n,v):fr for (n,v,q),fr in R if q==c}
        for v in('right','up'): F[('spin',v)]=F[('spin','down')]
        pack(b,F)
