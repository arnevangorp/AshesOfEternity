"""Azrael as a fallen angel. Armour and robe are cut from the owner's own drawing (ConceptArt/Undead 23ff486c); the wings, the head, the halo, the arms and the
big Sword of Death are drawn here on a large canvas and then made small: S big pixels become one."""
import sys,os,math; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=['/tmp/hold',H_]; sys.argv=sys.argv[:1]
from build_ashfoes import *
import build_ashfoes as BF, build_secret_weapons as SWP
S=5; BF.S=S; W_,HH_=1750,1250; OX,OY=430,290; GROUND=835
A0=np.array(Image.open(f'{H_}/../../ConceptArt/Undead/23ff486c-aaf6-476f-8482-f160bc171c16.png').convert('RGB').crop((990,0,1774,887)))
BG=np.array((33,35,47)); DIF=np.abs(A0.astype(int)-BG).sum(2); FG=ndi.binary_closing(DIF>20,np.ones((3,3)))
C=lambda h:hx(h) if isinstance(h,str) else h
def P_(c,p,col): pg(c,[(x+OX,y+OY) for x,y in p],C(col))
def L_(c,a,b,w,col): ln(c,(a[0]+OX,a[1]+OY),(b[0]+OX,b[1]+OY),w,C(col))
def E_(c,x,y,rx,ry,col,a=0,b0=0,b1=360,w=-1): cv2.ellipse(c,(int(x+OX),int(y+OY)),(int(rx),int(ry)),a,b0,b1,(*(int(v) for v in C(col)),255),w)
def own(c,p,solid=(),tint=(1,1,1),off=(0,0)):
    """a piece of his own drawing"""
    m=np.zeros(FG.shape,np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],1); m=(m>0)&FG
    if len(solid): s=np.zeros(FG.shape,np.uint8); [cv2.fillPoly(s,[np.array(q,np.int32)],1) for q in solid]; m|=s>0
    y,x=np.where(m); c[y+OY+off[1],x+OX+off[0],:3]=np.clip(A0[y,x]*np.array(tint),0,255); c[y+OY+off[1],x+OX+off[0],3]=255
mix=lambda a,b,t:tuple(int(u+(v-u)*t) for u,v in zip(C(a),C(b)))
def ramp(cs,t): t=min(.999,max(0,t))*(len(cs)-1); i=int(t); return mix(cs[i],cs[i+1],t-i)
def feather(c,r,ang,L,w,cs,sd=1,rag=0.,rng=None,curl=0.):
    """ang: 0 = hangs straight down, + = outward. sd = side of the wing. curl bends the tip inward"""
    n=9; p=[np.array(r,float)]; a=ang
    for i in range(n): p.append(p[-1]+np.array([sd*math.sin(math.radians(a)),math.cos(math.radians(a))])*L/n); a-=curl/n
    wd=lambda t:w*(.55+.45*min(1,t*4))*(1-max(0,(t-.62)/.38)**2.2)
    N=[]
    for i in range(n+1): d=p[min(n,i+1)]-p[max(0,i-1)]; d/=np.hypot(*d)+1e-6; N.append(np.array([-d[1],d[0]]))
    up=[q+m*wd(i/n) for i,(q,m) in enumerate(zip(p,N))]; dn=[q-m*wd(i/n) for i,(q,m) in enumerate(zip(p,N))]
    out,inn=(dn,up) if sd<0 else (up,dn)                                    # which edge lies in the light
    for i in range(n):
        k=ramp(cs,(i+.5)/n); P_(c,[up[i],up[i+1],dn[i+1],dn[i]],k); f=.52
        P_(c,[inn[i],inn[i+1],p[i+1]+(inn[i+1]-p[i+1])*f,p[i]+(inn[i]-p[i])*f],mix(k,'15131f',.42)); P_(c,[out[i],out[i+1],p[i+1]+(out[i+1]-p[i+1])*.6,p[i]+(out[i]-p[i])*.6],mix(k,'e6ecff',.13))
    if rag and rng is not None:
        for _ in range(int(rag)): i=rng.randint(3,n); e=(up if rng.rand()<.5 else dn); q=e[i]; z=(q-p[i]); P_(c,[q+z*.3,q-z*.75+(0,-3),q+z*.3+(sd*4,-14)],'000001')
def clear(c): m=(c[...,:3]==(0,0,1)).all(2); c[m]=0
def wing(c,sh,sd,cs,scale=1.,seed=1,lift=0,spread=1.,gone=(),rag=0,cov=None,n1=9,n2=9,bone=None,span=1.,low=1.):
    """sh = where it starts on the back. The knee of the wing goes up beside the head, the long feathers hang down from it"""
    r=np.random.RandomState(seed); cov=cov or cs; Q=lambda x,y:np.array(sh,float)+np.array([sd*x*span,y-lift*x/200.])*scale
    e,w,t=Q(96,36),Q(168,-168),Q(262,-96); F=[]
    at=lambda a,b,k:a+(b-a)*k
    for i in range(n1): k=i/(n1-1); F.append((at(t,w,k),(44-34*k)*spread,(500-60*k+r.randint(-26,26))*low,23,i))           # the long ones, outside first
    for i in range(n2): k=(i+1)/n2; F.append((at(w,e,k),(8-16*k)*spread,(430-210*k+r.randint(-22,22))*low,23,n1+i))
    for q,a,L,wd,i in F:
        if i in gone: continue
        feather(c,q,a,L*scale,wd*scale,cs,sd,rag and r.randint(0,rag+1),r,curl=14)
    for fr,wd,(a0,a1) in((.50,21,(.16,.62)),(.27,17,(.10,.44)),(.13,13,(.04,.28))):                                     # the short ones on top
        for q,a,L,_,i in F:
            if i in gone and r.rand()<.8: continue
            feather(c,q+(sd*r.randint(-3,4),0),a*.9,L*scale*fr*(1+r.rand()*.14),wd*scale,[ramp(cov,a0+(a1-a0)*z/3) for z in range(4)],sd,0,r,curl=8)
    bone=bone or (cs[0],cs[1]); S_=Q(0,60)
    for a,b,w0 in((S_,e,34),(e,w,30),(w,t,22)): L_(c,a,b,w0*scale,mix(bone[0],'15131f',.25)); 
    for a,b,w0 in((S_,e,20),(e,w,18),(w,t,12)): o=np.array((sd*-1,-5))*scale; L_(c,a+o,b+o,w0*scale,bone[1])
    E_(c,*w,18*scale,18*scale,bone[1]); r2=np.random.RandomState(seed+9)
    for a,b in((S_,e),(e,w),(w,t)):
        for k in np.arange(.06,1,.13): feather(c,at(a,b,k)+(0,-8*scale),r2.randint(4,30),40*scale,9*scale,[mix(bone[1],'e6ecff',.10),bone[1],bone[0]],sd,curl=0)
    return dict(e=e,w=w,t=t,Q=Q)
def bones(c,sh,sd,cs,scale=1.,seed=3,P=((0,60),(110,20),(214,120),(286,330))):
    """a wing that lost nearly everything: bone, skin and a few feathers"""
    r=np.random.RandomState(seed); Q=[np.array(sh,float)+np.array([sd*x,y])*scale for x,y in P]; at=lambda a,b,k:a+(b-a)*k; S_,e,w,t=Q
    fing=[(w,w+np.array((sd*150,150))*scale),(w,w+np.array((sd*92,236))*scale),(w,w+np.array((sd*16,250))*scale)]
    for i,(a,b) in enumerate(((e,w),(e,w),(e,w),(e,w),(w,t),(w,t),(w,fing[0][1]))):
        k=(.12,.36,.62,.9,.3,.72,.8)[i]; feather(c,at(a,b,k),(-6,-2,2,6,10,16,26)[i],(170,240,150,260,210,230,190)[i]*scale,19*scale,cs,sd,2,r,curl=10)
    for a,b in fing+[(w,t)]:
        m=at(a,b,.5)+np.array((sd*14,-12)); 
        for p,q,wd in((a,m,11),(m,b,7)): L_(c,p,q,wd*scale,'6f6a88'); L_(c,p+(-2,-2),q+(-2,-2),wd*.5*scale,'c2bed2')
        E_(c,*m,8*scale,8*scale,'c2bed2')
    for a,b,wd in((S_,e,24),(e,w,18)): L_(c,a,b,wd*scale,'6f6a88'); L_(c,a+(0,-4),b+(0,-4),wd*.55*scale,'cfcbdc')
    for q,z in((e,17),(w,15)): E_(c,*q,z*scale,z*scale,'6f6a88'); E_(c,q[0]-2,q[1]-3,z*.75*scale,z*.75*scale,'dedbe6')
    for k in(.2,.5,.8): feather(c,at(S_,e,k),8,70*scale,14*scale,cs[:3],sd)
    return Q
def halo(c,x,y,R,parts,hot='c8f4f4',mid='8fd0d8',dk='4f8fa6',spikes=(-90,0,180),w=10,thorn=True,sq=1.):
    """parts = (from, to, dx, dy, turn). 0 = right, -90 = up"""
    for a0,a1,dx,dy,t in parts:
        for col,wd,o in((dk,w,0),(mid,w*.62,-1)):
            for a in np.arange(a0,a1,3): q=[np.array((x+dx,y+dy))+R*np.array([math.cos(math.radians(b+t)),sq*math.sin(math.radians(b+t))]) for b in(a,min(a1,a+3.6))]; L_(c,q[0],q[1],wd,col)
        for a in (np.arange(a0+12,a1-4,24) if thorn else ()): u=np.array([math.cos(math.radians(a+t)),sq*math.sin(math.radians(a+t))]); b=np.array((x+dx,y+dy))+u*R; L_(c,b,b+u*13,7,mid)
        for a in spikes:
            if a0<=a<=a1:
                u=np.array([math.cos(math.radians(a+t)),sq*math.sin(math.radians(a+t))]); n=np.array([-u[1],u[0]]); b=np.array((x+dx,y+dy))+u*R; P_(c,[b-u*34,b+n*10,b+u*44,b-n*10],mid); P_(c,[b-u*24,b+n*4,b+u*36,b-n*4],hot); P_(c,[b-n*26,b+u*6,b+n*26,b-u*6],mid)
def shard(c,x,y,a,s=1.,col=('4f8fa6','a9e2e6')):
    P_(c,[np.array((x,y))+_r(p,a)*s for p in((-16,-4),(0,-8),(15,-3),(12,5),(-10,6))],col[0]); P_(c,[np.array((x,y))+_r(p,a)*s for p in((-14,-3),(0,-7),(13,-3),(0,0))],col[1])
def _r(p,a): a=math.radians(a); return np.array((p[0]*math.cos(a)-p[1]*math.sin(a),p[0]*math.sin(a)+p[1]*math.cos(a)))
CORE=[[(404,214),(486,214),(486,300),(505,330),(530,480),(600,828),(240,828),(345,500),(372,420),(392,330),(398,300)]]
SKIRT=[(356,470),(300,520),(205,556),(145,640),(170,650),(60,690),(60,735),(118,735),(10,765),(10,815),(240,838),(480,838),(782,838),(782,700),(640,700),(668,640),(600,520),(560,470)]
def cloak(c,dark='201e30'):
    """what hangs behind him; it fills the places where the old arms were"""
    P_(c,[(372,206),(505,206),(552,262),(566,420),(604,560),(640,760),(240,790),(290,560),(318,420),(332,262)],dark)
    for a,b,w,col in(((352,270),(300,700),22,'2b2840'),((540,270),(590,700),22,'2b2840'),((372,280),(352,700),12,'34304c'),((520,280),(548,700),12,'34304c'),((338,330),(286,640),7,'423d5e'),((556,330),(608,650),7,'423d5e')): L_(c,a,b,w,col)
def body(c,tint=(1.04,1.04,1.06)):
    own(c,SKIRT,(),tint); own(c,[(404,206),(486,206),(488,300),(512,330),(545,500),(545,560),(340,560),(352,500),(360,400),(385,330),(398,300)],CORE,tint)
PAUL=[(286,232),(330,208),(350,198),(396,196),(400,258),(388,262),(388,336),(382,366),(376,336),(372,336),(372,276),(300,296)]
PAUR=[(562,232),(540,232),(520,208),(494,196),(476,200),(488,246),(498,262),(500,300),(508,350),(512,300),(520,276),(554,290)]
def pauldrons(c,tint=(1.10,1.10,1.10)): own(c,PAUL,(),tint); own(c,PAUR,(),tint)
def sleeve(c,sh,el,ha,cs=('231f38','3a3458','5a5086','7a6cab','8fa6cc'),trim='a9a4b8',drop=150,seed=1):
    """a wide sleeve that hangs down from the arm in folds. sh, el, ha = shoulder, elbow, hand"""
    r=np.random.RandomState(seed); sh,el,ha=(np.array(v,float) for v in(sh,el,ha)); d=ha-el; d/=np.hypot(*d); u=el-sh; u/=np.hypot(*u); m=np.array([-u[1],u[0]]); m=m if m[0]<0 else -m; sd=1 if ha[0]>el[0] else -1; o=el+(ha-el)*.68
    P_(c,[sh+m*24,sh-m*24,el-m*24+(0,6),el+(0,20),el+m*22],cs[1])
    for k,w,col in((-14,9,cs[0]),(-3,8,cs[2]),(9,11,cs[1]),(16,6,cs[2])): L_(c,sh+m*k*sd*-1,el+m*k*sd*-1,w,col)
    for k in(.96,.80,.62,.44,.28,.12,-.04): feather(c,el+(o-el)*k+(0,-6),-sd*(4+10*(1-k)),drop*(.72+.42*math.sin(math.pi*min(1,k+.35)))*(1+.12*r.rand()),19,[cs[2],cs[1],cs[2],cs[3] if k>.3 else cs[2]],sd,0,r,curl=8)
    P_(c,[el+(-sd*16,2),el+(-sd*10,-15),el+(sd*6,-22),o+(0,-19),o+(0,12),el+(0,20)],cs[2]); P_(c,[el+(-sd*8,-14),el+(sd*6,-21),o+(0,-18),o+(0,-6),el+(0,-4)],cs[3]); L_(c,el+(sd*4,8),o+(0,2),5,cs[1])
    P_(c,[o+(-sd*4,-22),o+(sd*6,-20),o+(sd*8,20),o+(sd*3,drop*.34),o+(-sd*6,drop*.60),o+(-sd*4,20)],trim); P_(c,[o+(sd*1,-18),o+(sd*6,-16),o+(sd*7,14),o+(sd*2,14)],'e2deea')
    P_(c,[o+(sd*5,-12),ha+(0,-11),ha+(0,12),o+(sd*5,13)],'37334c'); P_(c,[o+(sd*5,-12),ha+(0,-11),ha+(0,-3),o+(sd*5,-3)],'5b5574'); w_=ha-d*15; P_(c,[w_+(0,-15),w_+d*9+(0,-14),w_+d*9+(0,15),w_+(0,16)],'c5c0d0')
HAND=('.WWLM','WLLLM','.dddd','WLLMM','.dddd','WLLMM','.MMD.')
def fist(o,x,y,sd=1):
    """pale fingers around the handle, in small pixels"""
    X=int(round((x+OX)/S)); Y=int(round((y+OY)/S))-3; T=dict(W='f2f4fb',L='cdd3e6',M='a2a8c4',D='6d7092',d='8086a8')
    for j,l in enumerate(HAND):
        for i,ch in enumerate(l):
            if ch!='.': o[Y+j,X+(i-2)*sd]=(*C(T[ch]),255)
def great():
    """the greatsword: his Sword of Death, with a broad long blade, a big skull and a handle for two hands"""
    a,m=SWP.src('death_sword_skull','',(6,10,163,556),(45,47,70),36,40)[:2]; o=np.dstack([a,np.where(m,255,0).astype(np.uint8)]); h,w=o.shape[:2]; y=lambda k:int(h*k); near=cv2.INTER_NEAREST
    R=lambda p,sx,sy:cv2.resize(p,(int(p.shape[1]*sx),int(p.shape[0]*sy)),interpolation=near); o[y(.70):y(.86),:,:3]=np.clip(o[y(.70):y(.86),:,:3]*1.5+14,0,255).astype(np.uint8); bl,gu,gr,po=o[:y(.525)],o[y(.525):y(.70)],o[y(.70):y(.86)],o[y(.86):]
    L=[R(bl,2.45,2.45),R(gu,2.10,1.50),R(gr,1.45,1.42),R(po,1.60,1.05)]; ww=max(p.shape[1] for p in L)+4; out=[]
    cx=[]                                                                    # every piece in the middle of the handle
    mid=lambda p,q:np.where(p[...,3].any(0))[0]
    for p,c0 in zip(L,(.49,.49,.49,.49)): z=np.zeros((p.shape[0],ww,4),np.uint8); x=int(ww/2-p.shape[1]*c0); x=max(0,min(ww-p.shape[1],x)); z[:,x:x+p.shape[1]]=p; out.append(z)
    q=np.concatenate(out); grip=(sum(p.shape[0] for p in L[:2])+L[2].shape[0]*.5)/q.shape[0]; return q,grip
GS,GRIP=great()
def blade(c,g,ang,L,sq=1.):
    """g = the middle of the handle, ang = where the point looks (90 = down)"""
    h,w=GS.shape[:2]; k=L/h; a=math.radians(ang+90); ca,sa=math.cos(a),math.sin(a); M=np.array([[ca*k,-sa*k,0],[sa*k,ca*k,0]],float); M[:,2]=np.array((g[0]+OX,g[1]+OY),float)-M[:,:2]@np.array([w/2.,h*GRIP]); q=cv2.warpAffine(np.ascontiguousarray(GS),M,(c.shape[1],c.shape[0]),flags=cv2.INTER_NEAREST); m=q[...,3]>127; c[m]=q[m]; c[m,3]=255
def new(): return np.zeros((HH_,W_,4),np.uint8)
def finish(c,k=44,lift=4,con=1.18,sat=1.10): clear(c); P=pal_of([c],k,lift,con,sat); return shrink(c,P)
FACE=(".LLLLLLLMM.","LWWLLLLLLMD","LWWLLLLLLMD","LkkkLLkkkMD","LKeeLWKeeMD","LMLLLWDLMMD","LWLLLWDLMMD","MWLLLWDLMMD",".LLLLDDLMD.",".MLLLLLLMD.",".MLKKKKMMD.","..LLLDMMD..","...LLMMD...","...ddddd...","..MdddddM..","..LMddddD..",".LLLMdddMD.")
def face(o,x,y,eye,skin=('5f617f','8f94b4','c3c9de','edf0f8'),shut=False,tear=0,crack=None,cloth=None):
    """in small pixels. x,y = between the eyes on the big canvas"""
    X=int(round((x+OX)/S))-5; Y=int(round((y+OY)/S))-4; T=dict(D=skin[0],M=skin[1],L=skin[2],W=skin[3],d='45465f',k='6d7092',K='27243a',e=('27243a' if shut else eye)); q=lambda a,b,c:o.__setitem__((Y+b,X+a),(*C(c),255))
    for j,l in enumerate(FACE):
        for i,ch in enumerate(l): ch!='.' and q(i,j,T[ch])
    if shut:
        for i in(1,2,3,6,7,8): q(i,3,skin[2] if i<6 else skin[1]); q(i,4,'27243a')
    for i in range(tear):
        for a in(2,7): q(a,5+i,mix(eye,'ffffff',(.55,.1)[i%2]))
    for a,b in crack or (): q(a,b,eye)
    if cloth:
        for i in range(11):
            for b,k in((2,2),(3,1),(4,1),(5,0)): q(i,b,cloth[k] if i<8 else cloth[max(0,k-1)])
def hair_back(c,x,y,cs,L=250,seed=1,sway=0,n=17,wide=46):
    r=np.random.RandomState(seed)
    for i in sorted(range(n),key=lambda i:-abs(i-n//2)): k=(i-n//2)/(n//2); feather(c,(x+k*wide*.72,y-30+abs(k)*26),k*13+sway,L*(.74+.26*r.rand())*(1-.12*abs(k)),16,[cs[1],cs[2] if i%2 else cs[1],cs[1],cs[2],cs[0]],1 if k>=0 else 1,0,r,curl=k*12)
def hair_top(c,x,y,cs,L=170,seed=4,part=-6,front=(1,1),out=0):
    """the hair around the face: parted, it falls beside the cheeks and over the shoulders"""
    r=np.random.RandomState(seed); P=lambda q,col:P_(c,[(x+a,y+b) for a,b in q],col)
    P([(-28,-8),(-40,24),(-44,-4),(-38,-32),(-22,-52),(0,-59),(22,-52),(38,-32),(44,-4),(40,24),(28,-8),(24,-20),(part+4,-32),(-24,-18)],cs[1]); P([(-30,-6),(-40,4),(-35,-30),(-20,-49),(part,-56),(part,-32),(-24,-20)],cs[2]); P([(part+3,-55),(18,-50),(33,-32),(37,-8),(27,-18),(part+8,-34)],cs[2]); P([(-33,-22),(-20,-43),(part-2,-52),(-10,-40),(-24,-26)],cs[3]); P([(part+6,-51),(18,-45),(27,-32),(14,-38)],cs[3]); L_(c,(x+part,y-54),(x+part+1,y-34),4,cs[0])
    for sd in(-1,1):
        if not front[(sd+1)//2]: continue
        for i in range(5): feather(c,(x+sd*(40-i*2.2),y-16+i*7),(16,11,7,3,0)[i]+out,L*(.78+.05*i)*(.92+r.rand()*.16),(13,12,11,10,8)[i],[cs[1],cs[2],cs[3] if i%2 else cs[2],cs[2],cs[1]],sd,0,r,curl=(16,10,6,2,-3)[i])
def ribbon(c,x,y,cs):
    for q in(([(28,-10),(74,-24),(120,-8),(166,-28),(124,8),(74,-6),(28,6)]),([(28,-2),(66,8),(100,34),(124,76),(86,50),(56,24),(28,8)])): P_(c,[(x+a,y+b) for a,b in q],cs[1]); L_(c,(x+q[0][0],y+q[0][1]+4),(x+q[1][0],y+q[1][1]+5),5,cs[2]); L_(c,(x+q[1][0],y+q[1][1]+5),(x+q[2][0]-6,y+q[2][1]+5),5,cs[2])
SILV=('3b3a55','7d82a4','aab1cc','e2e7f3','d5daea'); INKH=('0d0c16','1a1827','2d2944','4d4770','3a3656'); ASHH=('5a5670','8f8ca8','bdbbd0','ececf4','d8d8e4')
BLUE=('1d1a2c','2f2a48','4a4270','5f6fa0','86c2d2'); X,Y=446,150; HILT=.867
def mourner():
    """1: the wings of the owner's drawing in feathers, silver hair, tears of light, both hands on the sword"""
    c=new(); wing(c,(392,250),-1,BLUE,1.10,2,rag=1,gone=(3,)); wing(c,(500,250),1,BLUE,1.10,5,rag=1,gone=(6,12)); halo(c,X,Y-6,100,((-205,-62,0,0,0),(-34,24,14,-8,4))); shard(c,X+64,Y-114,40); shard(c,X+88,Y-84,-20,.7)
    hair_back(c,X,Y,SILV,250); cloak(c); body(c); pauldrons(c); hair_top(c,X,Y,SILV,180); blade(c,(462,336),90,596)
    sleeve(c,(340,264),(306,362),(444,330)); sleeve(c,(534,264),(596,368),(482,362),seed=2); o=finish(c); fist(o,460,328,1); fist(o,464,366,-1); face(o,X,Y,'9df4f4',shut=True,tear=6); return o
def broken():
    """2: one wing is torn to the bone, half a halo, black hair, one hand drags the sword"""
    cs=('0f0e18','1d1a2b','2f2a42','464060','6a6488'); c=new(); wing(c,(392,250),-1,cs,1.16,7,rag=2,gone=(2,9),spread=1.1); bones(c,(506,256),1,cs,1.12)
    halo(c,X-10,Y-10,100,((-196,-72,0,0,-14),),hot='e6d8ff',mid='a88fdc',dk='5c4c88')
    for a,b,t,k in((70,-100,30,1.1),(108,-44,-50,.9),(134,22,10,.8)): shard(c,X+a,Y+b,t,k,('5c4c88','cbb2ff'))
    hair_back(c,X,Y,INKH,290,sway=-4); cloak(c,'1a1826'); body(c,(.92,.90,.98)); pauldrons(c,(1.06,1.02,1.12)); T=(1.,.98,1.06)
    own(c,[(505,290),(560,300),(640,400),(640,460),(600,470),(560,460),(556,560),(530,560),(524,340)],(),T); own(c,[(345,290),(372,300),(360,560),(325,640),(300,640),(318,440),(300,400),(262,420),(270,360),(306,300)],(),T)
    hair_top(c,X,Y,INKH,190,part=8,seed=6); blade(c,(258,424),126,640); own(c,[(268,372),(286,350),(318,360),(316,395),(290,414),(272,410)],(),T); o=finish(c); fist(o,256,424,-1); face(o,X,Y,'dcbcff',('4f4f70','858aad','bcc1d8','e6e9f4'),crack=((7,0),(8,1),(7,2),(8,5),(9,6),(8,7),(9,8),(8,9))); return o
def seraph():
    """3: four pale wings with burnt ends, blindfold, a pale gold halo that broke"""
    cs=('8f8aa6','b9b4cc','c9c4d8','8a7f98','2a2434'); lo=('6d6886','8f8aa6','a09ab4','6a6080','1f1a2a'); c=new()
    for sd,sh in((-1,(396,300)),(1,(498,300))): wing(c,sh,sd,lo,.92,11+sd,span=1.28,spread=1.75,low=.86,rag=1,lift=-150,gone=(4,))
    for sd,sh in((-1,(392,240)),(1,(500,240))): wing(c,sh,sd,cs,1.12,17+sd,spread=1.45,low=.78,rag=1,lift=16,gone=(5,) if sd<0 else (3,11))
    halo(c,X,Y-10,98,((-220,-104,0,0,0),(-92,-40,10,-14,6),(-22,34,16,2,8)),hot='fff6da',mid='e6cf9c',dk='a08660'); shard(c,X+104,Y-78,-50,.8,('a08660','fff0c8'))
    hair_back(c,X,Y,ASHH,215); cloak(c); body(c,(1.0,.98,1.0)); pauldrons(c,(1.16,1.14,1.12)); ribbon(c,X,Y,('151320','2b2740','4f486e')); hair_top(c,X,Y,ASHH,150)
    blade(c,(492,372),118,616); sleeve(c,(340,264),(312,384),(466,414)); sleeve(c,(534,264),(612,330),(512,338),seed=2); o=finish(c,48); fist(o,474,404,1); fist(o,506,344,-1); face(o,X,Y,'151320',cloth=('151320','2b2740','4f486e')); return o
def mix4():
    """4: the torn wing, silver hair and the blindfold with light that runs out from under it, a golden halo. Chosen by the owner, 2026-12-28"""
    c=new(); wing(c,(392,250),-1,BLUE,1.16,7,rag=2,gone=(2,9),spread=1.1); bones(c,(506,256),1,BLUE,1.12); halo(c,X-10,Y-10,100,((-196,-72,0,0,-14),),hot='fff6da',mid='e6cf9c',dk='a08660'); [shard(c,X+a,Y+b,t,k,('a08660','fff0c8')) for a,b,t,k in((70,-100,30,1.1),(108,-44,-50,.9),(134,22,10,.8))]
    hair_back(c,X,Y,SILV,270,sway=-4); cloak(c); body(c); pauldrons(c); T=(1.03,1.03,1.05); own(c,[(505,290),(560,300),(640,400),(640,460),(600,470),(560,460),(556,560),(530,560),(524,340)],(),T); own(c,[(345,290),(372,300),(360,560),(325,640),(300,640),(318,440),(300,400),(262,420),(270,360),(306,300)],(),T)
    ribbon(c,X,Y,('151320','2b2740','4f486e')); hair_top(c,X,Y,SILV,185,part=8,seed=6); blade(c,(258,424),126,640); own(c,[(268,372),(286,350),(318,360),(316,395),(290,414),(272,410)],(),T); o=finish(c,48); fist(o,256,424,-1); face(o,X,Y,'9df4f4',tear=6,cloth=('151320','2b2740','4f486e')); return o
ALL=dict(mourner=mourner,broken=broken,seraph=seraph,mix4=mix4)
