"""Sylval, the fast knight behind the lavafall. A puppet like the other people of the volcano (build_ashfoes.py): built from parts of the owner's own
Magma Knight and Ashbound drawings, much thinner, with the molten greatsword of his picture. S big pixels become one."""
from build_ashfoes import *
import build_ashfoes as BF
KN_=src('magma_knight_74'); W2,H2,G2=1040,680,630
def sword_src():
    f=f'{H_}/ash_parts/molten_sword.npz'
    if not os.path.exists(f):
        a=np.array(Image.open('/mnt/user-data/uploads/e98657cc-image.png').convert('RGB'))[22:652,60:260]; bg=np.array((45,39,62)); d=np.abs(a.astype(int)-bg).sum(2); m=ndi.binary_opening(d>34,np.ones((3,3))); m=ndi.binary_closing(np.pad(m,20),np.ones((9,9)))[20:-20,20:-20]; m=ndi.binary_fill_holes(m); lb,n=ndi.label(m); m=lb==(np.bincount(lb.ravel())[1:].argmax()+1); ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; q=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; np.savez_compressed(f,a=a[q],m=m[q])
    z=np.load(f); return np.dstack([z['a'],np.where(z['m'],255,0).astype(np.uint8)])
SW=sword_src(); _h=(SW[...,0]>190)&(SW[...,0].astype(int)-SW[...,2]>70); SW[~_h,:3]=np.clip(SW[~_h,:3]*1.16+6,0,255).astype(np.uint8); GRIPY=.845                                      # where the hands hold it, 0 = point, 1 = pommel
c_=lambda p,piv,t=(1,1,1):cut(KN_,p,piv,t)
P2=dict(helm=c_([(310,60),(328,50),(374,50),(380,62),(376,118),(352,124),(330,114),(312,102)],(346,120),(1.08,1.02,1.02)),horn=c_([(264,8),(294,8),(294,40),(328,54),(328,80),(288,84),(264,50)],(320,68)),
 chest=c_([(304,120),(395,120),(428,140),(430,200),(412,252),(312,252),(294,200)],(364,130)),paul=c_([(196,112),(240,104),(300,122),(306,160),(196,162)],(286,142)),paul2=c_([(424,112),(454,100),(480,140),(478,168),(430,166),(418,140)],(432,140)),
 tass=c_([(272,262),(350,262),(352,300),(330,360),(262,408),(250,404),(272,330)],(326,266)),tass2=c_([(414,262),(438,270),(456,346),(458,388),(420,340)],(424,268)),loin=c_([(356,300),(414,300),(414,430),(392,476),(360,456)],(385,302)),knee=c_([(262,410),(304,384),(328,410),(318,440),(318,476),(272,480),(250,440)],(292,424)),
 cape=c_([(150,170),(262,178),(205,240),(176,300),(150,420),(95,440),(20,540),(0,470),(30,330),(100,290),(130,210)],(240,186)),cape2=c_([(176,372),(204,390),(224,450),(222,490),(186,540),(100,566),(80,510),(120,440)],(196,384)))
PT.update({'k_'+k:v for k,v in P2.items()}); PT.update({f'k_{k}_':cooled(P2[k]) for k in('helm','chest','paul','paul2')})
def sword(c,g,ang,L=372,sq=1.,hot=0.):
    """g = the hands, ang = where the point looks (0 right, -90 up)"""
    h,w=SW.shape[:2]; k=L/h; kx=k*1.14; a=math.radians(ang+90); ca,sa=math.cos(a),math.sin(a); M=np.array([[ca*kx,-sa*k,0],[sa*kx*sq,ca*k*sq,0]],float); M[:,2]=np.array(g,float)-M[:,:2]@np.array([w/2.,h*GRIPY]); p=SW
    if hot: p=SW.copy(); q=(p[...,0]>190)&(p[...,0].astype(int)-p[...,2]>90); q=ndi.binary_dilation(q,np.ones((3,3)),iterations=int(6*hot)); q&=p[...,3]>0; p[q,:3]=np.where((p[q,0]>190)[:,None],np.array((255,226,130)),np.array((255,150,56))).astype(np.uint8)
    q=cv2.warpAffine(np.ascontiguousarray(p),M,(c.shape[1],c.shape[0]),flags=cv2.INTER_NEAREST); m=q[...,3]>127; c[m]=q[m]; c[m,3]=255
def flame(c,at_,ang,L,w=20,ph=0.,n=9):
    """the plume of his helmet: one long flame, thin at the end"""
    a=math.radians(ang); d=np.array([math.cos(a),math.sin(a)]); nn=np.array([-d[1],d[0]]); P=[np.array(at_,float)+d*L*i/n+nn*math.sin(ph+i*.95)*(4+i*1.7) for i in range(n+1)]
    for col,q in(('7a2a30',1.),('c8402a',.76),('f0702e',.5),('ffb850',.26)):
        up=[p+nn*w*q*(1-(i/n)**1.3) for i,p in enumerate(P)]; dn=[p-nn*w*q*(1-(i/n)**1.3) for i,p in enumerate(P)]; k=int(n*(1-.16*(1-q)*3))+1; pg(c,up[:k]+dn[:k][::-1],hx(col))
class Sylval:
    def __init__(s,view='right'): s.v=view; s.c=np.zeros((H2,W2,4),np.uint8)
    def leg(s,hip,st,far,sc=1.):
        c=s.c; t,k=st; tn=FAR if far else None; kn=hip+D(t,98); put(c,'bone',hip,-t,1.05,98/46.,0,tn); put(c,'shin',kn,-k*.9,1.0,1.02,True,tn); put(c,'k_knee',kn+(0,-4),-(t+k)*.3-6,.52,.52,1,tn)
    def arm(s,sh,hand,far,bend=1.):
        c=s.c; sh=np.array(sh,float); hand=np.array(hand,float); v=hand-sh; L=max(1.,np.hypot(*v)); tn=FAR if far else None; b=math.sqrt(max(0,54**2-(min(L,107)/2)**2)); mid=sh+v/2+np.array([-v[1],v[0]])/L*b*bend; t1=math.degrees(math.atan2(*(mid-sh))); t2=math.degrees(math.atan2(*(hand-mid))); put(c,'bone',sh,-t1,.84,max(.5,np.hypot(*(mid-sh))/46),0,tn); put(c,'fore2' if far else 'fore',mid,-t2,.82,max(.5,np.hypot(*(hand-mid))/62),0,tn)
    def right(s,x=0,sink=0,lean=0,legs=((14,-6),(-12,-20)),g=(40,96),ang=150,cape=20,plume=170,ph=0.,hot=0.,near=None,far=None,bob=0,nod=0,sq=1.,front=False,sword_=True,lying=None):
        """seen from the side. g = the hands from the neck. cape 0 = hangs, 90 = straight back"""
        c=s.c; X=W2/2+x; hip=np.array([X-lean*.45,G2-196+sink+bob]); neck=np.array([X+lean*.75,G2-196-86+sink+bob+abs(lean)*.22]); tilt=math.degrees(math.atan2(neck[0]-hip[0],86)); g=neck+np.array(g,float); th=math.radians(ang); q=np.array([math.cos(th),math.sin(th)])
        lying and sword(c,(X+lying[0],G2-8+lying[1]),lying[2],372,.5)
        w=math.sin(ph)*6; flame(c,neck+(-10,-64+nod*.4),plume+w,118,17,ph)
        put(c,'k_cape',neck+(-6,16),cape-24+w,.62,.70,0,(.80,.74,.80)); 
        h1=g+q*20 if far is None else neck+np.array(far); h2=g-q*20 if near is None else neck+np.array(near)
        if not front: s.arm(neck+(20,24),h1,True,-1)
        s.leg(hip+(12,0),legs[0],True); s.leg(hip+(-8,0),legs[1],False)
        put(c,'k_tass2',hip+(12,-6),-tilt*.3-8+legs[0][0]*-.25,.62,.66); put(c,'k_loin',hip+(4,-4),cape*.32-legs[1][0]*.2+w*.5,.62,.52); put(c,'k_tass',hip+(-4,-10),-legs[1][0]*.35+cape*.10,.60,.62)
        put(c,'k_chest',neck+(2,6),tilt*.9,.60,.76)
        if sword_: sword(c,g,ang,372,sq,hot)
        if front: s.arm(neck+(20,24),h1,False,-1)
        s.arm(neck+(-20,22),h2,False,1); put(c,'k_cape',neck+(-2,8),cape-8+w,.46,.52); put(c,'k_paul',neck+(6,16),tilt*.6-6,.56,.72); s.head(neck,tilt*.35+nod); return c
    def front(s,x=0,sink=0,g=(-50,84),ang=122,ph=0.,hot=0.,bob=0,wide=22,both=False,sq=.92,cape=0,lift=(0,0),up=False,sword_=True,nod=0,plume=-52,lying=None):
        """seen from the front, or from behind (up). lift = how high the feet are, cape 0 hangs .. 150 flies up"""
        c=s.c; X=W2/2+x; b_='_' if up else ''; hip=np.array([X,G2-196+sink+bob]); neck=np.array([X,G2-196-86+sink+bob]); g=neck+np.array(g,float); th=math.radians(ang); q=np.array([math.cos(th),math.sin(th)*sq]); w=math.sin(ph)*5; m=-1 if up else 1
        far_=up or math.sin(th)<-.35
        if lying: sword(c,(X+lying[0],G2-8+lying[1]),lying[2],372,.5)
        if not up: flame(c,neck+(8,-70),plume+w,92,16,ph); put(c,'k_cape',neck+(-16,18),-22-cape+w,.60,.72,0,(.78,.72,.80)); put(c,'k_cape2',neck+(22,20),16+cape+w,.80,1.10,0,(.92,.88,.92))
        if sword_ and far_: sword(c,g,ang,372,sq,hot)
        for i,sd in enumerate((-1,1)):
            L=max(.34,(196-sink-lift[i])/196.); h=hip+(sd*(wide-6),0); put(c,'bone',h,-6*sd,1.05,L*98/46.,0); put(c,'shin2' if sd>0 else 'shin',h+(sd*(wide-14),96*L),0,.98,1.02*L); put(c,'k_knee',h+(sd*(wide-12),92*L),sd*-4,.54,.54*max(.6,L),sd>0)
        put(c,'k_tass',hip+(-10,-12),4,.60,.60); put(c,'k_tass',hip+(10,-12),-4,.60,.60,1); up or put(c,'k_loin',hip+(2,-6),w*.4,.66,.56); put(c,'k_chest'+b_,neck+(0,6),0,.72,.76)
        if sword_ and not far_: sword(c,g,ang,372,sq,hot)
        r_=np.array((neck[0]-54,neck[1]+96)); l_=np.array((neck[0]+54,neck[1]+96))
        A_,B_=(g-q*18,g+q*18) if both and sword_ else (g,l_) if sword_ else (r_,l_)
        if both and A_[0]>B_[0]: A_,B_=B_,A_
        s.arm(neck+(-34,22),A_,False,.5); s.arm(neck+(34,22),B_,True,-.5)
        if up: put(c,'k_cape',neck+(-20,14),-30-cape+w,.64,.74); put(c,'k_cape',neck+(20,14),30+cape+w,.64,.74,1,(.88,.84,.88)); put(c,'k_cape2',neck+(0,14),w,1.0,1.24+cape*.002)
        put(c,'k_paul'+b_,neck+(-16,18),4,.56,.70); put(c,'k_paul2'+b_,neck+(20,18),-4,.62,.70); hd=neck+(nod*.2,4+abs(nod)*.5)
        for sd in(-1,1): Q=lambda P:[hd+(sd*a,b) for a,b in P]; pg(c,Q([(22,-46),(12,-62),(34,-92),(62,-112),(46,-80)]),hx('3a2838')); pg(c,Q([(20,-52),(14,-62),(34,-92),(62,-112),(40,-82)]),hx('8a6680')); pg(c,Q([(48,-104),(44,-94),(62,-112)]),hx('f08a3e'))
        put(c,'k_helm'+b_,hd,nod*.4,.94,.98)
        if up: flame(c,hd+(0,-64),plume+w,96,17,ph)
        return c
    def head(s,neck,r,two=False):
        c=s.c; hd=neck+(8,4); put(c,'k_horn',hd+np.array(_rot((-10,-46),r)),r+26,.66,.60,0,(.9,.86,.92)) if 0 else None; pg(c,[hd+_rot(p,r) for p in((-22,-46),(-6,-62),(-44,-88),(-96,-98),(-62,-72))],hx('3a2838')); pg(c,[hd+_rot(p,r) for p in((-22,-50),(-8,-62),(-44,-88),(-96,-98),(-58,-80))],hx('8a6680')); pg(c,[hd+_rot(p,r) for p in((-74,-92),(-60,-90),(-96,-98))],hx('f08a3e')); put(c,'k_helm',hd,r,.94,.98)
def _rot(p,a): a=math.radians(a); return np.array((p[0]*math.cos(a)-p[1]*math.sin(a),p[0]*math.sin(a)+p[1]*math.cos(a)))
def R(**k): return Sylval().right(**k)
def run(i,n=8):
    p=i/n; s_=2*math.pi*p; a=lambda q:(8+50*math.sin(2*math.pi*q),8+50*math.sin(2*math.pi*q)-(22+74*max(0,math.sin(2*math.pi*q+1.9)))); return R(lean=78,sink=22,bob=-abs(math.cos(s_))*16,legs=(a(p+.5),a(p)),g=(-26,92),ang=168+5*math.sin(s_*2),cape=74,plume=184,ph=s_*2)
POSES=dict(front=lambda:Sylval().front(),idle=lambda:R(),run1=lambda:run(1),run3=lambda:run(3),ready=lambda:R(lean=26,sink=34,legs=((44,8),(-34,-52)),g=(-30,70),ang=200,cape=36,plume=176),dash=lambda:R(lean=130,sink=62,legs=((64,30),(-66,-80)),g=(74,30),ang=2,cape=88,plume=182,ph=1.),
 cut=lambda:R(lean=70,sink=44,legs=((52,4),(-46,-60)),g=(66,66),ang=34,cape=70,plume=190,ph=2.),high=lambda:R(lean=-14,sink=10,legs=((26,4),(-22,-34)),g=(-2,-14),ang=-128,cape=14,plume=160,ph=1.,hot=1.),stream=lambda:R(lean=52,sink=40,legs=((48,6),(-40,-56)),g=(70,50),ang=4,cape=66,plume=186,ph=.5,hot=1.),knee=lambda:R(lean=16,sink=92,legs=((86,2),(-52,-92)),g=(54,46),ang=88,cape=14,plume=150,ph=.5,nod=16))
S1=((44,8),(-34,-52)); LU=((64,30),(-66,-80)); KN_L=((86,2),(-52,-92))
CUT_R=[dict(g=(-30,70),ang=205,lean=22,sink=34,legs=S1,cape=36),dict(g=(6,-6),ang=-112,lean=40,sink=30,legs=S1,cape=44),dict(g=(66,66),ang=30,lean=72,sink=44,legs=((52,4),(-46,-60)),cape=70),dict(g=(66,68),ang=46,lean=70,sink=46,legs=((52,4),(-46,-60)),cape=66),
 dict(g=(72,54),ang=16,lean=62,sink=42,legs=((52,4),(-46,-60)),cape=60),dict(g=(44,-8),ang=-62,lean=54,sink=30,legs=((40,4),(-36,-46)),cape=50),dict(g=(8,-18),ang=-118,lean=26,sink=24,legs=((30,4),(-26,-36)),cape=34),dict(g=(-36,58),ang=194,lean=6,sink=50,legs=S1,cape=26),
 dict(g=(80,40),ang=8,lean=100,sink=56,legs=((60,20),(-60,-74)),cape=84),dict(g=(76,48),ang=24,lean=96,sink=56,legs=((60,20),(-60,-74)),cape=78),dict(g=(44,82),ang=70,lean=42,sink=30,legs=S1,cape=44)]
CUT_D=[(-40,10,-140),(0,-16,-92),(0,100,80),(6,102,70),(42,80,40),(52,30,-32),(40,4,-66),(60,60,12),(4,100,100),(-58,82,166),(-50,84,130)]
def anims():
    A={}
    for v in('down','right','up'):
        up=v=='up'; r=v=='right'; F=lambda **k:Sylval().front(up=up,**k); s6=[math.sin(i/6*2*math.pi) for i in range(6)]
        A['idle_'+v]=[R(ph=i/6*6.28,bob=-2-2*s6[i]) if r else F(ph=i/6*6.28,bob=-2-2*s6[i]) for i in range(6)]
        if r: A['walk_'+v]=[run(i) for i in range(8)]
        else: A['walk_'+v]=[F(ph=i/8*12.57,sink=20,bob=-abs(math.cos(i/8*6.28))*16,lift=(max(0,math.sin(i/8*6.28))*76,max(0,-math.sin(i/8*6.28))*76),g=(-52,70),ang=-158 if not up else 150,cape=36,plume=-70 if not up else -100,x=math.sin(i/8*6.28)*8) for i in range(8)]
        A['ready_'+v]=[R(lean=26+i*4,sink=34+i*5,legs=S1,g=(-30,70),ang=200,cape=36,plume=176,ph=i) if r else F(sink=40+i*5,wide=34,g=(-54,60),ang=-160 if not up else 155,cape=20,ph=i) for i in range(3)]
        A['dash_'+v]=[R(lean=130,sink=62,legs=LU,g=(74,30),ang=2,cape=88+2*i,plume=182,ph=1.+i*2) if r else F(sink=66,wide=30,lift=(0,40),g=(2,96),ang=90,sq=.62,both=True,cape=10+4*i,plume=-90,ph=i*2.) if not up else F(sink=66,wide=30,lift=(40,0),g=(2,20),ang=-90,sq=.62,both=True,cape=-8,plume=70,ph=i*2.) for i in range(3)]
        if r: A['cut_'+v]=[R(ph=i*.7,plume=182,**k) for i,k in enumerate(CUT_R)]
        else: A['cut_'+v]=[F(ph=i*.7,sink=34+(16 if i in(2,3,8,9) else 0),wide=32,both=True,cape=(24 if i in(2,5,8) else 10),**(dict(g=(x,y),ang=a) if not up else dict(g=(x,34+(60-y)*.5),ang=-a))) for i,(x,y,a) in enumerate(CUT_D)]
        A['high_'+v]=[R(lean=-14,sink=10+2*(i%2),legs=((26,4),(-22,-34)),g=(-2,-14),ang=-128+i*4,cape=14,plume=160,ph=1.+i,hot=(.3,.6,1.,.8)[i]) if r else F(sink=12+2*(i%2),wide=28,both=True,g=(0,-24),ang=-96+i*4,ph=i,hot=(.3,.6,1.,.8)[i]) for i in range(4)]
        A['stream_'+v]=[R(lean=52+3*i,sink=40+2*i,legs=((48,6),(-40,-56)),g=(70,50),ang=6,cape=66+6*i,plume=186,ph=.5+i*2,hot=1.-.12*i) if r else F(sink=48+3*i,wide=34,both=True,g=(0,92) if not up else (0,26),ang=88 if not up else -88,sq=.7,cape=24+5*i if not up else -4,ph=i*2.,hot=1.-.12*i) for i in range(4)]
        A['pant_'+v]=[R(lean=16,sink=92+3*b,legs=KN_L,g=(54,46-3*b),ang=88,cape=14,plume=150,ph=i,nod=16+2*b) if r else F(sink=92+3*b,wide=34,both=True,g=(0,70-3*b),ang=90,sq=.8,nod=14,ph=i) for i,b in enumerate((0,.5,1,1,.5,0))]
        A['hurt_'+v]=[R(lean=-34,sink=14,legs=((26,4),(-22,-34)),g=(20,80),ang=140,nod=-14),R(lean=-20,sink=8,g=(30,90),ang=146,nod=-8),R(lean=-8)] if r else [F(sink=14,x=6,nod=10),F(sink=8,x=3,nod=6),F()]
        K=(.15,.4,.7,.9,1.,1.); lie=(110,2,-8) if r else (70,2,-6)
        dn=[R(lean=-10+26*k,sink=96*k,legs=S1 if k<.6 else KN_L,g=(54*k+20,60),ang=130-40*k,cape=14,plume=150,nod=16*k) if r else F(sink=96*k,wide=22+12*k,nod=14*k,g=(-50+50*k,84),ang=122-30*k) for k in K]
        low=lambda b,sw:R(lean=20,sink=98+2*b,legs=KN_L,near=(-14,96),far=(56,90),cape=10,plume=140,nod=22+b,sword_=False) if r else F(sink=98+2*b,wide=34,sword_=False,nod=16+b)
        A['down_'+v]=dn+[R(lean=16,sink=94+2*b,legs=KN_L,g=(54,46),ang=88,cape=12,plume=145,nod=20+b) if r else F(sink=94+2*b,wide=34,both=True,g=(0,70),ang=90,sq=.8,nod=16) for b in(0,1,2,2,1,0)]
        A['bare_'+v]=[low(b,False) for b in(0,1,2,2,1,0)]
    return A
if __name__=='__main__':
    A=anims(); P=pal_of([A['idle_right'][0],A['idle_down'][0],A['walk_right'][1],A['cut_right'][2],A['high_right'][2],A['stream_right'][1],A['idle_up'][0]],26,9,1.24); B={n:[shrink(o,P) for o in L] for n,L in A.items()}
    for n in B:
        if n.startswith('down'): B[n]=[dim(o,min(.62,i/6*.62)) for i,o in enumerate(B[n])]
        if n.startswith('bare'): B[n]=[dim(o,.62) for o in B[n]]
    BF.FPS.update(idle=6,walk=15); sh,w,h=pack('sylval',B,[44,96],G2//S,6,None)
    im=Image.new('RGBA',(sh.shape[1],sh.shape[0]),(92,78,112,255)); im.alpha_composite(Image.fromarray(sh)); im=im.convert('RGB'); n=len(B); r=im.height//3; [im.crop((0,i*r,im.width,(i+1)*r)).save(f'/tmp/wd/sy{i}.png') for i in range(3)]; print(im.size)
