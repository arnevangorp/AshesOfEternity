"""The Magma Knight in the game: every movement of both halves of the fight. Puppet: magma_boss.py, film poses: magma_fight.py. Second half = names with b_ in front.
He is seen from the front, like the owner's drawing, and is turned over when he looks the other way. The pictures are cut to size and packed close together, the
empty border around them is given to the engine as a margin, so the big sheet stays small."""
from magma_fight import *; import magma_fight as MF, json, azrael_kit as K
s_=lambda i,n:math.sin(i/n*2*math.pi)
def anims():
    A={}; st=full('stand')
    for b in(0,1):
        p='b_' if b else ''; W_=lambda o:dict(rage=1,wing=o) if b else {}
        A[p+'idle']=[full('stand',ph=i/6*6.28,sink=2+2*s_(i,6),cape=.05,**W_(.74+.08*s_(i,6))) for i in range(6)]
        A[p+'walk']=[full('walk1',ph=i/8*6.28,step=(max(0,s_(i,8))*52,max(0,-s_(i,8))*52),lean=9*s_(i,8),cape=.3,sink=6-6*abs(s_(i,8)),**W_(.80+.10*s_(i,8))) for i in range(8)]
        a,h,c=full('lift1'),full('high'),full('slam'); q=[mixp(st,a,.5),a,mixp(a,h,.55),h,full('high',ph=2.6,sink=6),full('high',ph=4,sink=2)]; A[p+'lift']=[dict(z,**W_(.8+.05*i)) for i,z in enumerate(q)]
        A[p+'slam']=[dict(z,**W_(1.)) for z in(full('slam',ang=-40,g=(60,40),sink=30,L=470,sq=1.),c,full('slam',ph=3.4,cape=.5),full('slam',ph=4.4,cape=.35),mixp(c,full('plant'),.6))]
        q,w=full('side'),full('sweep'); A[p+'side']=[dict(z,**W_(.8)) for z in(mixp(st,q,.6),q,dict(q,ph=1.4))]
        A[p+'sweep']=[dict(z,**W_(.95)) for z in(full('sweep',g=(-150,220),ang=150,lean=0,cape=.4),full('sweep',g=(-40,250),ang=84,lean=14,sq=.6),w,full('sweep',ph=3.2,cape=.4))]
        A[p+'plant']=[full('plant',ph=i*1.57,sink=20+2*s_(i,4),**W_(.8+.1*s_(i,4))) for i in range(4)]
        A[p+'pant']=[full('kneel',ph=i*1.05,sink=100+4*s_(i,6),nod=22+2*s_(i,6),**W_(.18+.05*s_(i,6))) for i in range(6)]
        A[p+'roar']=[full('roar',ph=i*1.57,nod=(-6,6,-6,6)[i],rage=b,wing=(1.,.94,1.,.94)[i] if b else None) for i in range(4)]
        A[p+'hurt']=[full('stand',sink=14,lean=-20,nod=-12,**W_(.6)),full('stand',sink=8,lean=-12,nod=-6,**W_(.7)),full('stand',**W_(.78))]
        kn=full('kneel'); A[p+'down']=[dict(mixp(st,kn,t),**(dict(rage=1 if t<.8 else 0,wing=.75*(1-t)) if b else {})) for t in(.15,.4,.65,.85,1.,1.)]+[full('kneel',nod=24+z,sink=104+2*z,ph=i,**(dict(rage=0,wing=0.) if b else {})) for i,z in enumerate((0,1,2,1))]
    A['b_fly']=[full('leap',wing=(1.05,.88,.62,.40,.62,.88)[i],ph=i*1.05,step=(30+5*i,58-5*i)) for i in range(6)]; A['b_dive']=[full('leap',g=(20,30),ang=70,wing=.45,ph=i*2.,step=(60,40)) for i in range(2)]; A['b_land']=[full('rslam'),full('rslam',ph=3.6,wing=.9),full('rslam',ph=5.,wing=.8)]
    A['kneel']=[full('kneel',ph=i*1.5,nod=26,sink=104+(0,2,3,1)[i]) for i in range(4)]; A['burn']=[full('kneel',ph=2+i*.9,nod=26-6*i,sink=104-3*i,rage=1 if i>1 else 0,cape=.05*i) for i in range(6)]
    A['fold']=[full('plant',ph=i*1.3,rage=1,sink=70-24*i,wide=38,wing=(0.,.10,.22)[i]) for i in range(3)]; D=seq(); A['open']=[D[f'o{i}'] for i in range(3)]; return A
def job(a):
    n,i,c=a; BF.S=S3; o=shrink(c,PAL); BF.S=8; o=o[:,::-1].copy()                      # the sword to the right
    if n.endswith('down'): o=dim(o,min(.7,i/6*.7))
    return n,i,o
FPS_=dict(idle=6,b_idle=7,walk=10,b_walk=10,pant=7,b_pant=7,b_fly=11,plant=8,b_plant=8,roar=10,b_roar=10,hurt=10,b_hurt=10,down=8,b_down=8,kneel=5,burn=6)
def pack2(id_,F,foot,body):
    """shelf packing: big ones first"""
    rows=[(o.shape[0],n,i,o) for n,L in F.items() for i,o in enumerate(L)]; H0,W0=rows[0][3].shape[:2]; cut=[]
    for _,n,i,o in rows: a=o[...,3]>0; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; cut.append((n,i,xs[0],ys[0],o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]))
    cut.sort(key=lambda c:-c[4].shape[0]); SW_=2040; x=y=h=0; pos={}; big=np.zeros((9000,SW_,4),np.uint8)
    for n,i,mx,my,o in cut:
        if x+o.shape[1]+2>SW_: x=0; y+=h+2; h=0
        big[y:y+o.shape[0],x:x+o.shape[1]]=o; pos[n,i]=(x,y,o.shape[1],o.shape[0],mx,my); x+=o.shape[1]+2; h=max(h,o.shape[0])
    big=big[:y+h]; subs=[]; an=[]
    for k,(n,L) in enumerate(F.items()):
        fr=[]
        for i in range(len(L)): a,b,w,h_,mx,my=pos[n,i]; subs.append(f'[sub_resource type="AtlasTexture" id="f_{k}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({a}, {b}, {w}, {h_})\nmargin = Rect2({mx}, {my}, {W0-w}, {H0-h_})\n'); fr.append('{\n"duration": 1.0,\n"texture": SubResource("f_%d_%d")\n}'%(k,i))
        loop=n in('idle','walk','b_idle','b_walk','pant','b_pant','b_fly','plant','b_plant','kneel'); an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_side",\n"speed": %.1f\n}'%(', '.join(fr),'true' if loop else 'false',n,FPS_.get(n,12)))
    d=f'{GAME}/assets/characters/enemies/{id_}'; os.makedirs(d,exist_ok=True); Image.fromarray(big).save(f'{d}/{id_}.png'); json.dump(dict(id=id_,frame=[W0,H0],foot=foot,body=body,hover=0,directions=['side'],pixel=1,fall=6,anchors={}),open(f'{d}/{id_}.json','w'),separators=(',',':'))
    open(f'{d}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(subs)+2,id_,id_,'\n'.join(subs),', '.join(an))); print(id_,(W0,H0),big.shape,len(subs))
if __name__=='__main__':
    A=anims(); C={(n,i):boss(**v) for n,L in A.items() for i,v in enumerate(L)}; [K.clear(c) for c in C.values()]; PAL=pal_of([C['idle',0],C['lift',4],C['slam',1],C['b_roar',0],C['b_land',0],C['burn',4]],44,6,1.20,1.16)
    with Pool(2) as p: R=p.map(job,[(n,i,c) for (n,i),c in C.items()],chunksize=4)
    F={n:[None]*len(L) for n,L in A.items()}
    for n,i,o in R: F[n][i]=o
    pack2('magma_lord',F,[150,208],[70,150]); pickle.dump(F,open('/home/claude/v/magma_lord.pkl','wb'))
