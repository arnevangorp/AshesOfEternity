"""The three films of the last ogre level: the King stands up, the King breaks, the boat, the volcano breaks out. Pictures are painted by code (film_kit.py).
SHOTS below is the only place where timing, text and movement are written: running this file writes the pictures AND Game/scripts/ui/films.gd.
Usage: python build_films.py            everything
       python build_films.py show 5 2.0 3.5    stills of shot 5 at these seconds -> /tmp/wd/film.png"""
import sys,os,json
from film_kit import *
import build_opening as BO
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','..','Game','assets','films'); LAY={}
def save(n,o,fr=1): LAY[n]=(o,fr)
frames=BO.frames; C=lambda *h:[H(x) for x in h]
GRN=C('10181a','1b2c2b','2c463b','466345','6c8756','a3b07c'); DGR=C('10161a','1c2c30','2c4644','44645a','6a8a6a','9ab088'); IRO=C('0f0c1a','1f1a30','352d4c','544a70','7c7098','b0a6c4','e6def0'); GLD=C('5a3022','9a5c2c','d8993c','ffce62','fff0b4'); RDD=C('1e0c1c','3e1428','6a1f36','983448','c65a5a'); GRY=C('1e1a2c','3a3448','5e566c','8a8296','bab2c0','e6e0e4'); BON=C('6a5a68','a8968e','dcccb0','fff4dc'); FIR=C('7a2018','c8481e','ff8a2c','ffce58','fff8d8'); NIT=C('0b0914','14102a','201a40','312858','4a3e7a','6e62a0'); STO=C('0e0b1a','1c1630','2c2448','42386a','60558c','8a80b0')
def grid(o): h,w=o.shape[:2]; return np.mgrid[0:h,0:w]
def form(o,m,cols,R=12,l=(-.6,-.8),k=1.6,base=.5,tex=.12,seed=1,d=.8):
    """round body: light comes from l"""
    if cols is IRO: base-=.13
    h,w=m.shape; q=np.clip(cv2.distanceTransform(np.pad(m,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]/R,0,1); q=np.sqrt(1-(1-q)**2)*R; q=cv2.GaussianBlur(q.astype(np.float32),(0,0),1.6); gy,gx=np.gradient(q); v=base-k*np.tanh(gx*l[0]+gy*l[1])*.36+(fbm(h,w,10,seed)-.5)*tex; o[m,:3]=ramp_at(cols,v,bayer(h,w),d)[m]; o[m,3]=255
def light(w,h,x,y,r,cols,ry=None,p=1.4,steps=6):
    """light alone, to be added on top"""
    o=cv(w,h); Y,X=grid(o); v=np.clip(1-np.hypot((X-x)/r,(Y-y)/(ry or r)),0,1)**p; v=np.floor(v*steps+bayer(h,w))/steps; o[...,:3]=np.clip(np.array(cols)*v[...,None],0,255); o[...,3]=np.where(v>0,255,0); return o
# ------------------------------------------------------------------ the King, close
class K_:
    def __init__(s,w,h,cx,cy,sc): s.o=cv(w,h); s.w,s.h,s.cx,s.cy,s.s=w,h,cx,cy,sc
    def P(s,p): return [(s.cx+x*s.s,s.cy+y*s.s) for x,y in p]
    def m(s,p,sm=True): return pm(s.w,s.h,s.P(p),sm)
    def two(s,p,sm=True): return s.m(p,sm)|s.m([(-x,y) for x,y in p],sm)
    def ln(s,p,a,b=None,sm=True): return lm(s.w,s.h,s.P(p),a*s.s,(a if b is None else b)*s.s,sm)
    def e(s,x,y,a,b): return em(s.w,s.h,s.cx+x*s.s,s.cy+y*s.s,a*s.s,b*s.s)
def kbody(k,burn=False,lit=(-.5,-.85)):
    """chest and shoulders below the head"""
    o,S=k.o,k.s; form(o,k.m([(-64,34),(-86,130),(-92,240),(92,240),(86,130),(64,34),(0,30)]),RDD,30*S,lit,1.0,.42,.2,3) if not burn else None
    if burn:
        form(o,k.m([(-58,46),(-70,80),(-58,150),(-50,240),(50,240),(58,150),(70,80),(58,46),(20,36),(-20,36)]),DGR,40*S,lit,1.5,.46,.2,3); m=k.two([(4,62),(40,58),(52,74),(46,98),(20,106),(4,98)]); form(o,m,DGR,14*S,lit,1.5,.56,.2,5)
        for y in(118,136,154): form(o,k.two([(3,y-8),(24,y-9),(26,y+6),(3,y+7)]),DGR,8*S,lit,1.3,.52,.1,int(y))
        for sg in(-1,1): f=lambda p:[(sg*x,y) for x,y in p]; form(o,k.m(f([(52,44),(84,46),(104,72),(100,104),(76,112),(58,86)])),DGR,24*S,lit,1.5,.52,.2,8); form(o,k.m(f([(80,100),(104,96),(112,150),(100,200),(78,196),(76,140)])),DGR,18*S,lit,1.4,.46,.2,9)
        return
    form(o,k.m([(-52,48),(-60,110),(-44,176),(-50,240),(50,240),(44,176),(60,110),(52,48),(0,40)]),IRO,40*S,lit,1.4,.44,.14,4)
    form(o,k.m([(-40,60),(0,82),(40,60),(46,96),(0,124),(-46,96)]),IRO,16*S,lit,1.5,.56,.1,5); [ink(o,k.ln(p,1.6),IRO[0]) for p in([(-46,98),(0,126),(46,98)],[(-44,128),(0,150),(44,128)],[(-42,156),(0,174),(42,156)])]; [ink(o,k.ln([(x,y+2) for x,y in p],1.0),IRO[4]) for p in([(-46,98),(0,126),(46,98)],[(-44,128),(0,150),(44,128)])]
    form(o,k.e(0,98,9,11),GLD,7*S,lit,1.4,.55,.1,6); ink(o,k.e(-3,97,2,2.4)|k.e(3,97,2,2.4),IRO[0]); [ink(o,k.ln([(sg*7,92),(sg*15,88),(sg*17,78)],3.4,1),GLD[3]) for sg in(-1,1)]
    for sg in(-1,1):                                                         # shoulder plates, one over the other
        f=lambda p:[(sg*x,y) for x,y in p]
        for i,(a,b) in enumerate(((104,150),(100,116),(92,82),(80,52))):
            form(o,k.m(f([(44-i*2,b-6),(66,b-26),(a,b-18),(a+14,b+10),(a+10,b+30),(a-20,b+22),(52,b+20)])),IRO,20*S,lit,1.7,.50+i*.04,.12,20+i); ink(o,k.ln(f([(a+12,b+28),(a-20,b+21),(50,b+19)]),2.2),GLD[2]); ink(o,k.ln(f([(a+12,b+27),(a-20,b+20),(50,b+18)]),.9),GLD[4])
        form(o,k.m(f([(70,34),(78,8),(92,-14),(90,14),(90,36)])),BON,8*S,lit,1.4,.6,.1,31); form(o,k.m(f([(92,46),(104,24),(120,10),(112,34),(108,54)])),BON,8*S,lit,1.4,.55,.1,32)
def khead(k,eyes=1.,mouth=0.,burn=False,lit=(-.5,-.85),crown=True):
    """an old king: iron around his face, heavy brow, small eyes far back, tusks, a grey beard with gold rings"""
    o,S=k.o,k.s; G=DGR if burn else GRN; Y,X=grid(o); d=mouth*10
    helm=k.m([(-33,-28),(-41,-4),(-41,30),(-34,58),(-18,72),(18,72),(34,58),(41,30),(41,-4),(33,-28)])
    if burn: form(o,k.m([(-28,-26),(-34,0),(-34,40),(-40,70),(40,70),(34,40),(34,0),(28,-26)]),G,16*S,lit,1.2,.28,.15,2)
    else:
        form(o,helm,IRO,16*S,lit,1.3,.52,.12,2)
        for x in(-37,37):
            for y in range(-14,52,11): ink(o,k.e(x,y,1.7,1.7),GLD[3]); ink(o,k.e(x+.5,y+.6,1.,1.),GLD[1])
    form(o,k.m([(-27,-24),(-31,-6),(-31,14),(-29,30),(-20,44+d),(0,50+d),(20,44+d),(29,30),(31,14),(31,-6),(27,-24),(0,-30)]),G,24*S,lit,1.8,.47,.16,4)
    form(o,k.two([(13,10),(27,5),(30,18),(20,26)]),G,9*S,lit,1.6,.58,.1,5)                     # cheeks
    for p in([(8,11),(17,15),(27,10)],[(10,15),(19,20),(28,15)],[(12,25),(18,32),(17,40)]): ink(o,k.ln(p,1.1)|k.ln([(-x,y) for x,y in p],1.1),G[1])
    if not burn:                                                             # beard, in strands
        q=k.m([(-26,30),(-31,46),(-27,70+d),(-15,96+d),(0,112+d),(15,96+d),(27,70+d),(31,46),(26,30),(12,38+d),(-12,38+d)]); form(o,q,GRY,13*S,lit,1.4,.46,.2,12); [ink(o,k.ln([(x,38+d),(x*1.12,62+d),(x*.62,94+d)],1.2)&q,GRY[1]) for x in(-24,-16,-8,0,8,16,24)]; [ink(o,k.ln([(x,40+d),(x*1.1,60+d),(x*.7,88+d)],.8)&q,GRY[4]) for x in(-20,-12,-4,4,12,20)]; form(o,k.m([(-9,88+d),(9,88+d),(8,96+d),(-8,96+d)],False),GLD,4*S,lit,1.4,.6)
    if mouth>0:
        q=k.m([(-17,30),(0,27),(17,30),(14,40+d*1.3),(0,45+d*1.6),(-14,40+d*1.3)]); ink(o,q,C('12060c')[0]); q2=q&k.e(0,44+d*1.4,11,7); form(o,q2,RDD if not burn else FIR,6*S,lit,1,.55); [ink(o,k.m([(x,29),(x+5,29),(x+2.5,35)],False)&q,BON[2]) for x in(-12,-6,1,7)]; [ink(o,k.m([(x,45+d*1.35),(x+4,45+d*1.35),(x+2,39+d*1.3)],False)&q,BON[1]) for x in(-7,-2,3)]; burn and form(o,q&k.e(0,38+d*1.1,11,3+d*.9),FIR,7*S,(0,.8),1.2,.66,.3,7)
    else: ink(o,k.ln([(-18,34),(-9,29),(0,31),(9,29),(18,34)],2.2),G[0]); ink(o,k.ln([(-12,38),(0,39.5),(12,38)],1.2),G[3])
    form(o,k.two([(12,42+d),(15,24+d*.5),(22,6+d*.2),(25,1+d*.2),(24,22+d*.5),(22,42+d)]),BON,4.5*S,lit,1.6,.58,.08,8); [form(o,k.m([(sg*12.5,34+d*.8),(sg*23,34+d*.8),(sg*22.5,39+d*.8),(sg*12,39+d*.8)],False),GLD,3*S,lit,1.4,.55) for sg in(-1,1)]
    form(o,k.m([(-5,-2),(-9,8),(-12,17),(-7,21),(0,18),(7,21),(12,17),(9,8),(5,-2)]),G,7*S,lit,1.8,.55,.1,9); ink(o,k.e(-5.4,18.5,2.6,1.6)|k.e(5.4,18.5,2.6,1.6),G[0]); ink(o,k.ln([(-9,9),(0,6),(9,9)],1),G[1])
    for sg in(-1,1):
        x=sg*14.5; ink(o,k.m([(sg*4,3),(sg*12,-2),(sg*24,-5),(sg*25,3),(sg*16,9),(sg*8,8)]),G[0])
        if eyes>0:
            q=k.m([(sg*7,4.6),(sg*13,4.6-4.4*eyes),(sg*20,3-3.4*eyes),(sg*21,3.2),(sg*14,6.2)]); ink(o,q,FIR[2] if burn else GLD[2]); ink(o,q&k.e(sg*14,3.4,4.4,2.6),FIR[4] if burn else GLD[4]); (not burn and eyes>.6) and ink(o,k.e(sg*13.6,3.2,1.3,2.2)&q,IRO[0])
        else: ink(o,k.ln([(sg*7,5),(sg*14,7),(sg*21,4)],1.3),G[3])
    form(o,k.m([(-30,-15),(-18,-15),(-5,-3),(0,-1),(5,-3),(18,-15),(30,-15),(29,-6),(16,-5),(6,5),(0,3),(-6,5),(-16,-5),(-29,-6)]),G,6*S,lit,1.9,.52,.1,10); [ink(o,k.ln([(a,-22),(a*.6,-13)],1.1),G[1]) for a in(-5,5)]; ink(o,k.ln([(19,-22),(25,-2),(20,24)],1.6),G[1]); ink(o,k.ln([(20.4,-22),(26.4,-2),(21.4,24)],.8),G[4])
    if crown:
        CC=FIR if burn else GLD; top=[(-36,-22),(-40,-48),(-29,-35),(-24,-56),(-13,-38),(0,-68),(13,-38),(24,-56),(29,-35),(40,-48),(36,-22),(0,-28)]; m=k.m(top,False)
        form(o,m,CC,7*S,lit,1.5,.50 if not burn else .75,.25,11); ink(o,k.ln([(-36,-23),(0,-29),(36,-23)],4.4),CC[1]); ink(o,k.ln([(-36,-25.5),(0,-31.5),(36,-25.5)],1.4),CC[4])
        q=k.m([(-8,-43),(0,-46),(8,-43),(8,-34),(4,-30),(3,-25),(-3,-25),(-4,-30),(-8,-34)]); form(o,q,BON if not burn else FIR,5*S,lit,1.4,.6); [ink(o,k.m([(sg*1.4,-36),(sg*6,-39),(sg*6,-34),(sg*2.6,-33)],False),IRO[0]) for sg in(-1,1)]; [ink(o,k.ln([(sg*7,-41),(sg*13,-43),(sg*15,-51)],2.6,.8),BON[2] if not burn else FIR[3]) for sg in(-1,1)]; [ink(o,k.m([(sg*24,-37),(sg*28,-32),(sg*24,-27),(sg*20,-32)],False),RDD[4]) for sg in(-1,1)]
        if not burn: ink(o,k.ln([(-34,-19.5),(0,-25),(34,-19.5)],2.4),IRO[0])
def bolts(k,seed,n=9,L=70,c0=(0,84),only=None,col=FIR,w=2.2):
    """cracks full of light that run away from the heart"""
    r=rnd(seed); o=k.o; a_=o[...,3]>0
    for i in range(n):
        an=6.283*i/n+r.uniform(-.3,.3); x,y=c0; P=[(x,y)]; l=L*r.uniform(.6,1.1)
        for j in range(9): an+=r.uniform(-.6,.6); x+=math.cos(an)*l/9; y+=math.sin(an)*l/9; P.append((x,y))
        for ww,c in((w*2.2,col[1]),(w*1.3,col[2]),(w*.6,col[4])): m=k.ln(P,ww,ww*.25,False)&a_; (only is None) or m.__iand__(only); ink(o,m,c)
def column(h=190,w=44,lit=1,C_=STO,gold=True):
    """round pillar of the throne hall; lit = side the light comes from"""
    o=cv(w,h); Y,X=grid(o); m=(X>5)&(X<w-5); v=.52+lit*(X-w/2)/w*.9-np.where((X-6)%6<1,.12,0)-np.abs(Y-h*.5)/h*.25; o[m,:3]=ramp_at(C_,v,bayer(h,w),.8)[m]; o[m,3]=255
    for y0,y1 in((0,14),(h-16,h)): m=(Y>=y0)&(Y<y1); o[m,:3]=ramp_at(C_,.62+lit*(X-w/2)/w*.8-np.where(Y>=y1-3,.3,0)+np.where(Y<=y0+1,.25,0),bayer(h,w),.6)[m]; o[m,3]=255
    if gold: [o.__setitem__((slice(y,y+3),slice(5,w-5)),(*c.astype(int),255)) for y,c in((15,GLD[1]),(h-20,GLD[1]))]; [o.__setitem__((slice(y,y+1),slice(5,w-5)),(*GLD[3].astype(int),255)) for y in(15,h-20)]
    return o
def bowlfire(k,s=1.):
    """fire in a bowl on a foot, frame k"""
    w,h=int(44*s),int(74*s); o=cv(w,h); P=lambda p:[(x*s,y*s) for x,y in p]; r=rnd(k+3); a=k*1.571
    for i,c in enumerate(FIR[1:]):
        q=1-i*.24; m=pm(w,h,P([(22-11*q,40),(22-13*q+math.sin(a)*1.5,30-2*i),(22-6*q+math.sin(a+1)*3,24-10*q+4*i),(22+math.sin(a+2)*4,40-36*q),(22+7*q+math.sin(a+3)*3,26-8*q+3*i),(22+13*q,30-1*i),(22+11*q,40)])); ink(o,m,c)
    m=pm(w,h,P([(6,38),(38,38),(33,48),(26,52),(18,52),(11,48)]),False); form(o,m,IRO,6*s,(.2,-.9),1.6,.5); m=pm(w,h,P([(19,51),(25,51),(27,72),(17,72)]),False); form(o,m,IRO,4*s,(-.8,-.2),1.4,.5); ink(o,lm(w,h,P([(6,38),(38,38)]),2.2*s),GLD[2]); return o
def hero(k,s=1.,dark=.45,edge=None):
    f=BO.traveler(k); o=f.o; o[...,:3]=(o[...,:3]*(1-dark)+np.array(H('14102a'))*dark).astype(np.uint8); edge is not None and (rim(o,edge,-1,0,.9),rim(o,edge,1,0,.6),rim(o,edge,0,1,.5))
    if s!=1.: h,w=o.shape[:2]; o=cv2.resize(o,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA); o[...,3]=np.where(o[...,3]>120,255,0)
    return o
# ================================================================== A  the King stands up
def shot1():
    w,h=400,190; Y,X=np.mgrid[0:h,0:w]; cx=200; hz=112; o=sky(w,h,NIT[:4],.8,np.clip(1.1-Y/120.,0,1)); m=(np.abs((X-cx)/112.)**2.2+np.abs((Y-hz)/108.)**2.2<1)&(Y<hz); o[m,:3]=ramp_at(NIT[1:5],.62-np.hypot(X-cx,(Y-54))/150.+np.where(((X-cx)%14<1)|(Y%11<1),-.08,0),bayer(h,w),.8)[m]
    q=np.hypot(X-cx,Y-40)<27; o[q]=(*H('8e9ad8').astype(int),255); moon(o,cx+6,42,19,C('5a66a8','8a98d0','c4d0f0','f4f8ff'),3,9); q2=(np.hypot(X-cx,Y-40)<28)&((np.abs(X-cx)<1.2)|(np.abs(Y-40)<1.2)|(np.abs(np.abs(X-cx)-np.abs(Y-40))<1)); o[q2]=(*NIT[0].astype(int),255); q=np.abs(np.hypot(X-cx,Y-40)-28.5)<1.6; o[q]=(*GLD[1].astype(int),255)
    fl=Y>=hz; d=np.maximum(Y-hz,0)+3.; u=(X-cx)/d; v=.34+np.clip(1-np.abs(X-cx)/(26+d*1.5),0,1)*.5-d/260.; tile=((np.floor(u*1.6)+np.floor(90./d*1.5))%2)*.10; o[fl,:3]=ramp_at(STO,v+tile,bayer(h,w),.8)[fl]; rug=fl&(np.abs(u)<.52); o[rug,:3]=ramp_at(RDD,v*1.15,bayer(h,w),.6)[rug]; rug=fl&(np.abs(np.abs(u)-.56)<.045); o[rug,:3]=GLD[2]
    # steps and throne, only a shape against the light
    for i in range(4): ww=44-i*7; y=hz+5-i*4; o[y-4:y,cx-ww:cx+ww,:3]=STO[1+(i%2)]; o[y-4,cx-ww:cx+ww,:3]=STO[4]
    m=pm(w,h,[(cx-20,hz-8),(cx-22,hz-46),(cx-15,hz-58),(cx,hz-66),(cx+15,hz-58),(cx+22,hz-46),(cx+20,hz-8)],False); ink(o,m,STO[1]); e=m&~np.roll(np.roll(m,1,0),1,1); o[e]=(*GLD[2].astype(int),255); [ink(o,lm(w,h,[(cx+s*17,hz-56),(cx+s*24,hz-66),(cx+s*21,hz-79)],6,1.4),BON[1]) for s in(-1,1)]
    m=pm(w,h,[(cx-19,hz-6),(cx-24,hz-22),(cx-21,hz-36),(cx-9,hz-40),(cx-7,hz-50),(cx+7,hz-50),(cx+9,hz-40),(cx+21,hz-36),(cx+24,hz-22),(cx+19,hz-6)]); ink(o,m,NIT[0]); e=m&~np.roll(m,1,0); o[e]=(*STO[4].astype(int),255); [ink(o,pm(w,h,[(cx+a-2,hz-49),(cx+a,hz-55),(cx+a+2,hz-49)],False),GLD[2]) for a in(-5,0,5)]; save('a1_far',o)
    r=cv(w,h); an=(X-cx)/(Y-38+.01); ray=(Y>48)&(np.abs(an)<.62)&((np.floor(an*9)%2)==0); v=np.clip(.55-(Y-48)/210.,0,1); q=ray&(bayer(h,w)<v); r[q]=(46,54,96,255); save('a1_rays',r)
    e=cv(28,10); [halo_(e,x,5,3,FIR[1]) for x in(10,18)]; [e.__setitem__((slice(4,6),slice(x-1,x+1)),(*FIR[4].astype(int),255)) for x in(10,18)]; save('a1_eyes',e)
    for i,(hh_,ww) in enumerate(((150,30),(230,56),(330,92))):
        c=column(hh_,ww,-1); c[...,:3]=np.clip(c[...,:3]*(.85-.33*i),0,255).astype(np.uint8); save(f'a1_cr{i}',c); save(f'a1_cl{i}',c[:,::-1].copy())
    save('a1_hero',frames([hero(k,.62,.62,H('8e9ad8')) for k in range(6)]),6)
def halo_(o,x,y,r,c): h,w=o.shape[:2]; Y,X=grid(o); m=np.hypot(X-x+.5,Y-y+.5)<r*(.55+.45*bayer(h,w)); o[m]=(*np.array(c).astype(int),255)
def shot2():
    w,h=640,170; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,NIT[:3],.7,np.clip(Y/150.,0,1)); hz=118
    m=Y<hz; br=np.where((Y%9<1)|(((X+(Y//9%2)*10)%20)<1),-.14,0); o[m,:3]=ramp_at(STO,.30+br+(fbm(h,w,12,3)-.5)*.2,bayer(h,w),.7)[m]; fl=Y>=hz; o[fl,:3]=ramp_at(STO,.38-(Y-hz)/170.+np.where(((X+(Y-hz)*0)%46<1)|((Y-hz)%13<1),-.14,0),bayer(h,w),.7)[fl]; m=(Y>=hz+18)&(Y<hz+40); o[m,:3]=ramp_at(RDD,.45+(fbm(h,w,9,5)-.5)*.3,bayer(h,w),.6)[m]; o[(Y==hz+18)|(Y==hz+39),:3]=GLD[1]
    import palace_free as PF
    for x in(60,220,380): over(o,PF.banner(40,92),x+26,8)
    for x in range(0,480,160): c=column(hz+4,34,1); c[...,:3]=(c[...,:3]*.75).astype(np.uint8); over(o,c,x-4,0)
    # at the end of the hall: feet on the steps, the edge of a cloak
    k=cv(250,170); 
    for i in range(4): k[130-i*13:170,30+i*16:,:3]=STO[1+i%2]; k[130-i*13:170,30+i*16:,3]=255; k[130-i*13:133-i*13,30+i*16:,:3]=STO[4]
    q=pm(250,170,[(110,92),(104,40),(112,-10),(250,-10),(250,92)],False); form(k,q,RDD,30,(-.9,-.3),1.2,.34,.4,3)
    for x0 in(116,176):
        form(k,pm(250,170,[(x0+4,-10),(x0+2,30),(x0+8,62),(x0+38,62),(x0+44,30),(x0+42,-10)]),IRO,18,(-.9,-.3),1.7,.30,.12,5); form(k,pm(250,170,[(x0-4,28),(x0+20,20),(x0+46,30),(x0+42,48),(x0+20,54),(x0,46)]),IRO,12,(-.9,-.3),1.8,.36,.1,6); form(k,pm(250,170,[(x0-14,78),(x0-2,62),(x0+40,60),(x0+48,92),(x0-16,92)]),IRO,12,(-.9,-.4),1.8,.34,.1,7); ink(k,lm(250,170,[(x0-14,82),(x0+46,82)],3),GLD[2]); ink(k,lm(250,170,[(x0-3,46),(x0+20,53),(x0+42,47)],2.4),GLD[2])
    over(o,k,430,0); save('a2_back',o)
    for i,x in enumerate((92,252,412)):
        l=light(260,200,130,110,128,(150,84,40),100,1.2); save(f'a2_light{i}',l)
    save('a2_fire',frames([bowlfire(k,1.) for k in range(4)]),4); c=column(260,84,1); c[...,:3]=(c[...,:3]*.22).astype(np.uint8); save('a2_near',c)
def gaunt(k):
    """his hand on the arm of the throne; k 0 at rest .. 4 clenched"""
    w,h=340,170; o=cv(w,h); L=(-.55,-.8); q=k/4.
    form(o,pm(w,h,[(70,92),(300,92),(306,170),(66,170)],False),STO,20,L,1.2,.45,.2,2); form(o,pm(w,h,[(62,80),(308,80),(312,98),(58,98)],False),STO,9,L,1.6,.62,.1,3); [ink(o,lm(w,h,[(62,y),(310,y)],2),GLD[2]) for y in(99,)]; ink(o,lm(w,h,[(62,98),(310,98)],1),GLD[4])
    sk=pm(w,h,[(150,112),(186,104),(222,112),(228,132),(212,146),(206,164),(166,164),(160,146),(144,132)]); form(o,sk,BON,14,L,1.6,.55,.12,4); [ink(o,pm(w,h,[(186-g*8,136),(186-g*28,122),(186-g*30,134),(186-g*20,143)]),IRO[0]) for g in(-1,1)]; [form(o,lm(w,h,[(186-g*36,118),(186-g*62,116),(186-g*76,98)],13,3),BON,6,L,1.6,.5,.1,5) for g in(-1,1)]; ink(o,pm(w,h,[(183,146),(189,146),(186,152)],False),IRO[0])
    if k>=3:                                                     # the stone gives way
        for p in([(150,82),(142,98),(150,118),(138,140)],[(214,82),(226,100),(218,120)],[(180,82),(176,96)]): ink(o,lm(w,h,p,2.4,1),IRO[0]); ink(o,lm(w,h,[(x+1.5,y) for x,y in p],1),STO[5])
    form(o,pm(w,h,[(-10,20),(60,14),(128,30),(140,62),(120,86),(40,92),(-10,96)]),IRO,30,L,1.7,.48,.12,5)
    for x in(16,54,92): ink(o,lm(w,h,[(x,12),(x+10,50),(x+2,94)],3),IRO[0]); ink(o,lm(w,h,[(x+3,13),(x+13,50),(x+5,93)],1.4),GLD[2])
    form(o,pm(w,h,[(118,26-q*3),(160,18-q*4),(206,30-q*5),(216,58),(196,82),(140,86),(118,70)]),IRO,24,L,1.8,.54,.1,6)
    for i in range(4):                                           # fingers
        x=136+i*23; a=22*(1-q); kx,ky=x+14,34-q*8+i*2; tx,ty=x+20+a*.7,92-a*.9+q*4
        form(o,lm(w,h,[(x+4,46),(kx,ky),(kx+7,62),(tx,ty)],21,15),IRO,9,L,1.9,.56,.08,8+i); form(o,em(w,h,kx,ky+2,9,8),GLD,6,L,1.6,.45,.1,3); ink(o,lm(w,h,[(kx-4,62),(kx+16,60)],2),IRO[0]); ink(o,pm(w,h,[(tx-6,ty-3),(tx+7,ty-2),(tx+3,ty+12)],False),IRO[1])
    rim(o,H('ffb070'),-1,0,.0); return o
def shot3():
    w,h=400,180; o=cv(w,h); o[...,3]=255; Y,X=grid(o); o[...,:3]=ramp_at(RDD[:4],.52-(X-60)/520.-np.abs(Y-60)/260.+np.sin(X*.10+np.sin(Y*.02)*3)*.13,bayer(h,w),.9); q=X<70; o[q,:3]=ramp_at(STO,.6-(70-X)/90.,bayer(h,w),.7)[q]; q=(X>=68)&(X<73); o[q,:3]=GLD[2]; o[(X==69),:3]=GLD[4]; save('a3_back',o); save('a3_hand',frames([gaunt(k) for k in range(5)]),5)
def shot4():
    fr=[]
    for i,(e,b) in enumerate(((0,.30),(0,.34),(.35,.42),(.7,.55),(1.,.72),(1.,.86))):
        k=K_(330,230,165,92,1.75); kbody(k,False,(-.2,-.9)); khead(k,e,0,False,(-.25,-.9)); o=k.o; a=o[...,3]>0; Y,X=grid(o); ex=np.hypot((X-165)/150.,(Y-92)/120.); f=np.clip(b*1.25-ex*.55,.10,1.); f=np.floor(f*8+bayer(*f.shape))/8.; keep=(o[...,0].astype(int)-o[...,2]>40)&(o[...,:3].astype(int).sum(2)>470)&(np.abs(Y-97)<8)&(np.abs(X-165)<40)&(e>0); f=np.where(keep,1.,f); o[...,:3]=np.clip(o[...,:3]*f[...,None]+np.array(NIT[0])*(1-f[...,None]),0,255).astype(np.uint8); o[~a]=0; fr.append(o)
    save('a4_face',frames(fr),6); w,h=400,170; o=sky(w,h,C('07060e','0d0a18','160f24','2a1428'),.8,np.clip(np.mgrid[0:h,0:w][0]/190.,0,1)); save('a4_back',o); save('a4_glow',light(330,120,165,60,120,(130,70,20),50,1.6))
def shot5():
    w,h=400,190; Y,X=np.mgrid[0:h,0:w]; cx=200; o=sky(w,h,C('12081a','2a0f28','5a1a34','a43a3c','f08048'),.9,np.clip(1-np.hypot((X-cx)/210.,(Y-70)/140.),0,1)); an=np.arctan2(Y-74,X-cx); ray=(np.sin(an*18)>.35)&(bayer(h,w)<.34); o[ray,:3]=lerp(o[ray,:3],H('ffb060'),.3); q=np.hypot(X-cx,Y-66)<62; o[q,:3]=ramp_at(C('c8502c','ff9a48','ffd884','fff6d0'),1-np.hypot(X-cx,Y-66)/62.,bayer(h,w),.8)[q]; b=(np.hypot(X-cx,Y-66)<65)&((np.abs(X-cx)<2)|(np.abs(Y-66)<2)|(np.abs(np.hypot(X-cx,Y-66)-34)<1.5)|(np.abs(np.hypot(X-cx,Y-66)-63)<3)|(np.abs(np.abs(X-cx)-np.abs(Y-66))<1.6)); o[b]=(*C('2a0f1c')[0].astype(int),255); save('a5_back',o)
    k=K_(330,420,165,84,1.12); kbody(k,False,(0,-1)); khead(k,1.,0,False,(0,-1)); o=k.o; a=o[...,3]>0
    Y,X=grid(o); e_=(o[...,0]>230)&(o[...,2]<190)&(np.abs(Y-88)<7)&(np.abs(X-165)<26); f=.26+np.clip((110-Y)/900.,0,.1); o[...,:3]=np.where(e_[...,None],o[...,:3],np.clip(o[...,:3]*f[...,None]+np.array(H('1a0a18'))*.55,0,255)).astype(np.uint8); o[~a]=0; rim(o,H('ff9a50'),1,1,.95); rim(o,H('ff9a50'),-1,0,.95); g=np.pad(o,((0,0),(0,0),(0,0))); rim(g,H('ffc880'),0,1,.8); o=g; save('a5_king',o)
    save('a5_hero',frames([hero(k_,.72,.72,H('ff9a50')) for k_ in range(6)]),6); f=cv(400,60); f[14:,...,:3]=C('0c0712')[0]; f[14:,...,3]=255; f[14:15,:,:3]=H('c85a38'); r=rnd(4); [f.__setitem__((slice(14-r.randint(1,5),15),slice(x,x+r.randint(3,9))),(*C('180c18')[0].astype(int),255)) for x in r.randint(0,390,26)]; save('a5_floor',f)
    for i in range(3): r=rnd(i+7); s=[13,9,6][i]; q=cv(s*3,s*3); form(q,pm(s*3,s*3,[(s*1.5+math.cos(t)*s*r.uniform(.8,1.3),s*1.5+math.sin(t)*s*r.uniform(.7,1.2)) for t in np.arange(0,6.2,1.05)],False),STO,s*.6,(.2,-.9),1.6,.45,.2,i); save(f'a5_stone{i}',q)
def shot6():
    w,h=420,190; Y,X=np.mgrid[0:h,0:w]; hz=64
    def floor(crack):
        o=sky(w,h,C('14081a','36122a','6a2434'),.8,np.clip(Y/64.,0,1)); fl=Y>=hz; d=np.maximum(Y-hz,0)+8.; u=(X-210)/d; v=.62-np.hypot(X-210,(Y-150)*1.6)/330.; g=((np.floor(u*1.5)+np.floor(150./d))%2)*.08; gr=(np.abs((u*1.5)%1-.0)<.04)|(np.abs((150./d)%1)<.05); o[fl,:3]=ramp_at(STO,v+g-gr*.16,bayer(h,w),.8)[fl]; m=fl&(np.abs(u)<.9); o[m,:3]=ramp_at(RDD,v+.05,bayer(h,w),.7)[m]; m=fl&(np.abs(np.abs(u)-.95)<.05); o[m,:3]=GLD[2]
        if crack:
            r=rnd(8)
            for i in range(13):
                a=i*.483+r.uniform(-.2,.2); x,y=210,140; P=[(x,y)]
                for j in range(7): a+=r.uniform(-.5,.5); x+=math.cos(a)*22; y+=math.sin(a)*9; P.append((x,y))
                ink(o,lm(w,h,P,5,1.4,False)&fl,IRO[0]); ink(o,lm(w,h,[(p,q+2) for p,q in P],1.4,1,False)&fl,STO[5])
            m=((X-210)/86.)**2+((Y-142)/17.)**2<1; ink(o,m&(bayer(h,w)<.7),IRO[1])
        return o
    save('a6_floor',floor(0)); save('a6_crack',floor(1))
    w,h=300,270; o=cv(w,h); L=(-.7,-.6); f=lambda p,c,R=16,b=.5,sd=2: form(o,pm(w,h,p),c,R,L,1.8,b,.12,sd)
    f([(-10,-10),(30,-10),(44,90),(28,196),(0,214),(-10,214)],RDD,30,.40,1); [ink(o,lm(w,h,[(x,0),(x+8,90),(x-4,200)],2),RDD[1]) for x in(4,16,28)]
    f([(62,-10),(54,60),(66,130),(78,196),(150,196),(164,120),(176,50),(168,-10)],IRO,40,.56,2); [ink(o,lm(w,h,[(112,-6),(116,60),(118,150)],3),IRO[1])]; ink(o,lm(w,h,[(115,-6),(119,60),(121,150)],1.4),IRO[5])
    f([(46,40),(66,18),(112,8),(162,18),(186,44),(176,78),(116,92),(56,76)],IRO,22,.62,3); ink(o,lm(w,h,[(56,76),(116,92),(176,78)],3.4),GLD[2]); ink(o,lm(w,h,[(56,74),(116,90),(176,76)],1.2),GLD[4]); f([(104,30),(116,-22),(130,28),(120,44)],BON,8,.55,4)
    f([(52,196),(58,168),(96,150),(140,150),(176,164),(214,182),(250,204),(276,226),(270,240),(54,240)],IRO,30,.52,5)
    for i,(x0,y0,x1) in enumerate(((150,150,150),(176,160,176),(202,174,200),(226,190,224))): ink(o,lm(w,h,[(x0,y0+4),(x1-8,y0+34),(x1-22,240)],4),IRO[0]); ink(o,lm(w,h,[(x0+4,y0+5),(x1-4,y0+34),(x1-18,240)],1.8),GLD[2 if i%2 else 3])
    f([(228,206),(262,204),(290,232),(276,240),(230,240)],GLD,10,.46,6); f([(48,206),(28,196),(12,214),(34,224),(56,226)],BON,8,.5,7); f([(44,232),(284,232),(286,244),(44,244)],IRO,6,.34,8); f([(60,150),(146,138),(156,152),(66,168)],GLD,7,.42,9); save('a6_boot',o)
    fr=[]
    for k in range(5):
        o=cv(420,90); Y,X=grid(o); q=(k+1)/5.; r=rnd(3)
        for i in range(40): a=r.uniform(-1,1); x=210+a*(50+150*q); y=70-r.rand()*40*q*(1-abs(a)*.5); s=r.uniform(6,16)*(1.15-q*.8); m=np.hypot(X-x,(Y-y)*1.2)<s; o[m]=(*(STO[4] if i%3 else STO[5]).astype(int),255) if q<.95 else o[m]; 
        o[(bayer(90,420)<q*.75)]=0; fr.append(o)
    save('a6_dust',frames(fr),5)
def shot7():
    w,h=420,190; Y,X=np.mgrid[0:h,0:w]; an=np.arctan2(Y-90,X-210); d=np.hypot((X-210)/230.,(Y-90)/150.); o=sky(w,h,C('10060f','2c0c1e','62182a','a83430','ee7a3c','ffc060'),.9,np.clip(1.02-d,0,1)); ray=(np.sin(an*26+np.sin(d*9))>.2)&(bayer(h,w)<.4); o[ray,:3]=lerp(o[ray,:3],H('ffc878'),.28); save('a7_back',o)
    fr=[]
    for m in(.0,.55,1.,1.08): k=K_(330,250,165,80,1.12); kbody(k,False,(.1,-.9)); khead(k,1.,m,False,(.1,-.9)); rim(k.o,H('ff9a50'),1,0,.9); rim(k.o,H('ff9a50'),-1,0,.9); fr.append(k.o)
    save('a7_king',frames(fr),4)
    for n,sg in(('l',1),('r',-1)):
        f_=[]
        for k in range(4):
            o=cv(150,200); a=k*1.571; m=pm(150,200,[(150,40),(96,34+math.sin(a)*4),(40,58+math.sin(a+1)*7),(6,92+math.sin(a+2)*9),(30,110+math.sin(a+2.4)*8),(16,150+math.sin(a+3)*8),(60,170),(150,200)]); form(o,m,RDD,20,(.6,-.6),1.3,.42,.5,k); e=np.sin((X[:200,:150] if 0 else np.mgrid[0:200,0:150][1])*.16+np.mgrid[0:200,0:150][0]*.05+a)>.82; o[m&e,:3]=RDD[1]; rim(o,H('ff9a50'),sg*0,1,.8); f_.append(o if sg>0 else o[:,::-1].copy())
        save('a7_cape'+n,frames(f_),4)
# ================================================================== B  the King breaks
def kneeler():
    """on one knee, seen from the side, his head low"""
    Z=.70; w,h=int(300*Z),int(230*Z); o=cv(w,h); L=(.7,-.6); q_=lambda p:[(x*Z,y*Z) for x,y in p]; F0=globals(); pm=lambda w,h,p,*a:F0['pm'](w,h,q_(p),*a); lm=lambda w,h,p,a,b=None,*c:F0['lm'](w,h,q_(p),a*Z,None if b is None else b*Z,*c); em=lambda w,h,x,y,a,b:F0['em'](w,h,x*Z,y*Z,a*Z,b*Z); form=lambda o,m,c,R,*a:F0['form'](o,m,c,R*Z,*a)
    form(o,pm(w,h,[(96,60),(60,96),(34,160),(14,214),(96,214),(120,150)]),RDD,30,L,1.2,.42,.4,2)
    form(o,pm(w,h,[(92,150),(70,186),(60,214),(142,214),(150,176)]),IRO,24,L,1.6,.42,.1,3)
    form(o,pm(w,h,[(128,140),(188,132),(212,150),(206,176),(150,182),(120,170)]),IRO,22,L,1.7,.50,.1,4); form(o,pm(w,h,[(186,140),(216,146),(214,196),(226,212),(182,212),(184,176)]),IRO,16,L,1.7,.50,.1,5); form(o,em(w,h,204,148,17,15),IRO,12,L,1.8,.6,.1,6); ink(o,lm(w,h,[(184,182),(216,182)],3),GLD[2]); ink(o,lm(w,h,[(182,210),(228,210)],3),GLD[1])
    form(o,pm(w,h,[(84,72),(104,46),(150,50),(166,84),(160,140),(136,170),(96,164),(80,120)]),IRO,36,L,1.7,.44,.12,7); [ink(o,lm(w,h,[(104,y),(136,y+8),(162,y)],2.4),IRO[0]) for y in(112,134)]
    form(o,pm(w,h,[(152,46),(176,42),(202,60),(206,88),(192,102),(168,98),(150,80)]),GRN,20,L,1.7,.48,.12,8); form(o,pm(w,h,[(196,86),(204,76),(209,62),(212,64),(211,84),(203,96)]),BON,4,L,1.4,.6); ink(o,lm(w,h,[(186,76),(196,80),(203,78)],2),GRN[0]); ink(o,lm(w,h,[(186,72),(198,70),(206,74)],4),GRN[1]); form(o,pm(w,h,[(150,44),(176,36),(186,46),(180,70),(182,100),(160,98),(146,74)]),IRO,12,L,1.6,.62,.1,13); ink(o,lm(w,h,[(183,48),(179,72),(182,98)],2),GLD[2]); form(o,pm(w,h,[(170,96),(194,100),(202,92),(206,118),(196,150),(186,160),(178,136)]),GRY,9,L,1.5,.5,.2,14); [ink(o,lm(w,h,[(x,104),(x+3,124),(x+1,146)],1.4),GRY[1]) for x in(182,190)]
    for i,(x,y,a,b) in enumerate(((104,118,34,18),(108,98,38,20),(114,76,40,24))): form(o,em(w,h,x,y,a,b),IRO,16,L,1.8,.50+i*.03,.1,9+i); m=em(w,h,x,y,a,b)&~em(w,h,x-1,y-3,a,b); o[m]=(*GLD[2].astype(int),255)
    form(o,pm(w,h,[(98,58),(92,30),(80,12),(108,26),(116,54)]),BON,7,L,1.4,.55)
    form(o,pm(w,h,[(104,120),(142,128),(160,168),(152,196),(134,198),(130,168),(100,146)]),IRO,16,L,1.7,.52,.1,14); form(o,pm(w,h,[(132,192),(158,190),(166,210),(130,214)]),IRO,10,L,1.8,.6,.1,15); rim(o,H('ffb878'),-1,0,.75); rim(o,H('ffb878'),0,1,.35); return o
def crownpic(burn=False):
    k=K_(80,54,40,48,.92); C_=GLD; m=k.m([(-31,-8),(-34,-32),(-25,-20),(-21,-40),(-12,-23),(0,-48),(12,-23),(21,-40),(25,-20),(34,-32),(31,-8),(0,-4)],False); form(k.o,m,C_,8,(.6,-.7),1.6,.55,.2,3); ink(k.o,k.ln([(-31,-9),(0,-5),(31,-9)],4),C_[1]); ink(k.o,k.ln([(-31,-12),(0,-8),(31,-12)],1.4),C_[4]); return k.o
def shot8():
    w,h=420,190; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,NIT[:4],.8,np.clip(1-np.hypot((X-270)/280.,(Y-60)/150.),0,1)); hz=128; br=np.where((Y%12<1)|(((X+(Y//12%2)*14)%28)<1),-.10,0); o[...,:3]=np.where((Y<hz)[...,None],np.clip(o[...,:3]*(1+br[...,None]*2),0,255),o[...,:3]); fl=Y>=hz; o[fl,:3]=ramp_at(STO,.52-np.abs(X-230)/420.-(Y-hz)/260.+np.where((X-210+(Y-hz)*1.4)%52<1.5,-.14,0),bayer(h,w),.8)[fl]; ray=(np.abs((X-300)+(Y)*.9)<34)&(Y<hz+20); q=ray&(bayer(h,w)<.34); o[q,:3]=lerp(o[q,:3],H('b8c4f0'),.45); q=(((X-196)/80.)**2+((Y-146)/12.)**2<1)&(bayer(h,w)<.5); o[q,:3]=lerp(o[q,:3],H('b8c4f0'),.35); save('b1_back',o); save('b1_king',kneeler()); save('b1_crown',crownpic())
    w,h=170,130; save('b1_hero',frames([hero(k,.8,.35,H('b8c4f0')) for k in range(6)]),6)
def shot9():
    k=K_(360,300,180,-14,1.9); kbody(k,False,(-.3,-.9)); o=k.o; o[...,:3]=(o[...,:3]*.5).astype(np.uint8); save('b2_plate',o)
    for i,(n,L_) in enumerate(((5,26),(8,46),(12,84))): z=K_(360,300,180,-14,1.9); z.o[...]=o; z.o[...,3]=255; bolts(z,40+i,n,L_,(0,98),None,FIR,1.5+i*.5); d=(z.o[...,:3].astype(int)-np.where(o[...,3:]>0,o[...,:3],0).astype(int)); ch=np.abs(d).sum(2)>0; q=cv(360,300); q[ch]=z.o[ch]; q[o[...,3]==0]=0; save(f'b2_crack{i}',q)
    save('b2_heart',light(360,300,180,172,96,(255,140,50),84,1.5,7)); save('b2_core',light(360,300,180,172,30,(255,240,190),28,1.1,5))
def shot10():
    k=K_(360,330,180,70,1.35); kbody(k,True,(0,-1)); khead(k,1.,1.1,True,(0,-.9)); bolts(k,12,11,80,(0,84)); rim(k.o,FIR[2],1,0,.9); rim(k.o,FIR[2],-1,0,.9); save('b3_body',k.o); w,h=420,190; Y,X=np.mgrid[0:h,0:w]; an=np.arctan2(Y-100,X-210); d=np.hypot((X-210)/220.,(Y-100)/140.); o=sky(w,h,C('0c0610','240a1c','5a1626','b43a28','ff8a38','ffd070'),.9,np.clip(1.05-d,0,1)); ray=(np.sin(an*22)>.1)&(bayer(h,w)<.45); o[ray,:3]=lerp(o[ray,:3],H('ffe090'),.3); save('b3_back',o)
    z=K_(360,330,180,70,1.35); kbody(z,False,(-.3,-.9)); a=z.o; Y,X=grid(a); A=a[...,3]>0
    # the armour, broken in pieces that belong together
    r=rnd(5); pts=[(-95,70),(95,70),(-92,118),(92,118),(-28,80),(28,80),(-24,130),(24,130),(0,104),(-98,170),(98,170)]; D=np.stack([np.hypot(X-180-px*1.35,Y-70-py*1.35)+(fbm(330,360,14,i)-.5)*16 for i,(px,py) in enumerate(pts)]); w_=D.argmin(0)
    for i in range(len(pts)):
        m=A&(w_==i)&(Y<330); 
        if not m.any(): continue
        ys,xs=np.where(m); q=cv(xs.max()-xs.min()+1,ys.max()-ys.min()+1); q[ys-ys.min(),xs-xs.min()]=a[ys,xs]; rim(q,FIR[3],1,1,.8); save(f'b3_plate{i}',q); PLATES.append((i,int(xs.min()),int(ys.min()),pts[i]))
PLATES=[]
def shot11():
    fr=[]
    for q in range(4): k=K_(330,250,165,92,1.5); kbody(k,True,(0,-1)); khead(k,1.,[1.,1.12,1.04,1.16][q],True,(0,-.9)); bolts(k,12+q%2,11,78,(0,84),None,FIR,2.0+.4*(q%2)); rim(k.o,FIR[2],1,0,.95); rim(k.o,FIR[2],-1,0,.95); fr.append(k.o)
    save('b4_king',frames(fr),4); fr=[]
    for q in range(4):
        o=cv(420,150); Y,X=grid(o); t=q*1.571
        for i,(c,hh) in enumerate(zip((FIR[0],FIR[0]*1.5,FIR[1],FIR[2]),(130,98,64,34))): tg=lambda f,p:1-np.abs(np.sin(X*f+p))**.55; n=tg(.052,t*.5+i*.7)*34+tg(.11,-t*.5+i*1.9)*20+tg(.031,i*1.3)*22; m=Y>150-hh*.62-n+18; ink(o,m,c)
        fr.append(o)
    save('b4_fire',frames(fr),4)
# ================================================================== C  the boat
SEA=C('141a3c','22305e','34508a','5a80aa','a0a8c4','ffd8a8'); DAWN=C('1c1840','3a2c62','6e4684','b0668c','e88c84','ffb97e','ffe4a8')
def dawn(w,h,hz,sx,seed=4):
    Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,DAWN,.8,np.clip(Y/hz,0,1)*.98); stars(o,50,9,C('a8a4e0','ffffff'),int(hz*.42)); halo(o,sx,hz-6,130,H('ffe0a0'),.6,7,ry=70); over(o,cloudbank(w,h,seed,C('5e4a86','9c6492','dc8890','ffd0a0'),16,(6,17),int(hz*.48))); over(o,cloudbank(w,h,seed+9,C('8a609c','cc8094','f8b48c','ffe8b0'),14,(3,10),int(hz*.78))); m=np.hypot(X-sx,Y-hz+4)<20; o[m&(Y<hz)]=(*H('fffbe4').astype(int),255); return o
def seapic(w,h,sx,k=0,seed=4,cols=None):
    """water from the horizon (top) down, with the light of the sun on it"""
    o=cv(w,h); Y,X=grid(o); cols=cols or C('f0b090','c4889c','8a6ea0','54558c','2c3a74'); n=noise2(h,w+40,24,seed,3)[:, (k*3)%40:(k*3)%40+w]; o[...,:3]=ramp_at(cols,np.clip(Y/62.,0,1)+(n-.5)*.4,bayer(h,w),.7); o[...,3]=255; g=noise2(h,w+40,10,seed+7,2)[:,(k*7)%40:(k*7)%40+w]
    if sx is not None: m=(np.abs(X-sx)<8+Y*.7)&(g>.46+np.abs(X-sx)/150.); o[m]=(*H('fff0c0').astype(int),255); m=(np.abs(X-sx)<20+Y*1.1)&(g>.66); o[m]=(*H('ffc894').astype(int),255)
    return o
def volcano(w,h,cx,base,ww,hh_,C_=None,seed=3,glow=True):
    o=cv(w,h); Y,X=grid(o); C_=C_ or C('2c1c40','442a52','6a3e60','98586a'); x=np.arange(w); u=np.abs(x-cx)/ww; top=base-hh_*np.clip(1-u,0,1)**1.55+noise1(w,seed,((14,1),(6,.6),(3,.4)))*3*(u<1); top=np.where(np.abs(x-cx)<ww*.10,base-hh_*.80+np.abs(x-cx)/ww*9+noise1(w,seed+1,((5,1),(2,.5)))*2,top); m=(Y>=top[None])&(Y<base)&(u[None]<1); r_=fbm(h,w,9,seed+4,22); v=.60-(X-cx)/(ww*1.7)+(r_-.5)*.9; o[m,:3]=ramp_at(C_,v,bayer(h,w),.7)[m]; o[m,3]=255
    if glow:
        for p in([(0,-.80),(4,-.62),(-3,-.46),(6,-.30),(2,-.14)],[(3,-.80),(14,-.55),(12,-.36),(24,-.16)],[(-4,-.80),(-12,-.58),(-24,-.34)]): P=[(cx+a*ww/100.*1.6,base+b*hh_) for a,b in p]; ink(o,lm(w,h,P,max(2,ww*.030),1.2)&m,FIR[1]); ink(o,lm(w,h,P,max(1,ww*.014),.8)&m,FIR[3])
        q=m&(np.abs(X-cx)<ww*.11)&(Y<base-hh_*.80+4); ink(o,q,FIR[3])
    return o
def boat(k,back=False,big=1.,alone=False):
    """the boatman's boat: he rows, the traveler sits in front and looks ahead. k 0..7"""
    w,h=int(230*big),int(120*big); f=K_(w,h,w/2,86*big,big); o=f.o; L=(-.3,-.9); a=k*.785; W_=C('1c1226','3a2436','5e3a42','8c5a4c','c08a5c'); sw=math.sin(a)
    hx,hy=-40+sw*4,-20                                                   # boatman, standing, hood and pole
    form(o,f.m([(hx-9,14),(hx-11,-14),(hx-8+sw*2,-36),(hx+2+sw*2,-40),(hx+9+sw*2,-30),(hx+11,-8),(hx+12,14)]),C('16142a','262244','3c3860','5e5a84'),10*big,(.7,-.6),1.5,.45,.2,2); form(o,f.m([(hx-7+sw*2,-36),(hx-6+sw*3,-50),(hx+2+sw*3,-55),(hx+9+sw*3,-48),(hx+8+sw*2,-36)]),C('16142a','262244','3c3860','5e5a84'),7*big,(.7,-.6),1.5,.5,.1,3); ink(o,f.e(hx+6+sw*3,-45,3,4),C('c89878')[0])
    px=sw*12; P=[(hx+16-px,-66),(hx+14,-22),(hx+10+px*1.3,30)]; ink(o,f.ln(P,2.6,2.6,False),W_[3]); ink(o,f.ln([(hx+4+sw*2,-28),(hx+15-px*.3,-34)],5,4),C('3c3860')[0]); ink(o,f.ln([(hx+4+sw*2,-22),(hx+14,-14)],5,4),C('262244')[0])
    tx=26 if not alone else 900; form(o,f.m([(tx-10,14),(tx-13,-6),(tx-8,-22),(tx+4,-24),(tx+10,-10),(tx+12,14)]),C('1a1830','36324e','544e6c','8a86a0'),9*big,(.7,-.6),1.5,.5,.15,4); form(o,f.m([(tx-7,-24),(tx-10+sw,-34),(tx-4+sw,-42),(tx+4,-42),(tx+8,-34),(tx+5,-24)]),C('8a86a8','b8b0cc','e6e0ee','ffffff'),6*big,(.7,-.6),1.5,.6,.2,5); ink(o,f.e(tx+5,-29,2.6,4),C('e0b498')[0]); ink(o,f.m([(tx-10,-16),(tx-24+sw*3,-10),(tx-30+sw*4,-2),(tx-12,2)]),C('36324e')[0]); ink(o,f.ln([(tx-14,8),(tx+6,-30)],2.4),C('8a7080')[0])
    m=f.m([(-84,-10),(-74,6),(-50,14),(0,16),(50,14),(76,6),(92,-14),(82,18),(56,30),(0,33),(-52,30),(-76,18)]); form(o,m,W_,14*big,L,1.5,.5,.2,6); [ink(o,f.ln([(-72,y),(0,y+7),(76,y-2)],1),W_[1]) for y in(12,19)]; ink(o,f.ln([(-83,-9),(-50,13),(0,15),(50,13),(91,-13)],2.4),W_[4])
    ink(o,f.ln([(84,-8),(88,-30)],2),W_[2]); ink(o,f.m([(84,-30),(93,-30),(92,-20),(85,-20)],False),FIR[3]); ink(o,f.e(88.5,-25,2.4,3),FIR[4]); return o
def shot12():
    w,h=420,190; o=dawn(w,h,104,214); over(o,seapic(w,86,214),0,104); Y,X=grid(o); v=volcano(w,190,318,106,46,34,None,5); over(o,v,0,0); halo(o,318,78,26,FIR[2],.4,4); fl=pm(w,h,[(150,140),(278,140),(330,190),(98,190)],False); o[fl,:3]=ramp_at(C('4a3a66','7a6290','b894a4','ffd8b0'),.5+(Y-140)/90.,bayer(h,w),.7)[fl]; o[(Y==140)&(X>150)&(X<278),:3]=H('ffe8c0'); [ink(o,lm(w,h,[(210+a*.6,140),(210+a,190)],1.4),H('6a5486')) for a in(-80,-40,0,40,80)]; save('c1_out',o)
    d=cv(220,200); Y,X=grid(d); 
    for x in range(0,220,18): c=[1,2,1,3][(x//18)%4]; d[:,x:x+18,:3]=C('160e1e','26182a','382434','4a303c')[c]; d[:,x:x+1,:3]=H('6a4648'); d[:,x+17:x+18,:3]=H('0e0914')
    d[...,3]=255; 
    for y in(26,92,158): d[y:y+13,:,:3]=IRO[1]; d[y:y+2,:,:3]=IRO[4]; [d.__setitem__((slice(y+5,y+9),slice(x,x+4)),(*IRO[5].astype(int),255)) for x in range(8,214,18)]
    r=d.copy(); d[:,216:,:3]=H('ffd090'); d[:,212:216,:3]=H('c87a58'); save('c1_doorl',d); r=r[:,::-1].copy(); r[:,:4,:3]=H('ffd090'); r[:,4:8,:3]=H('c87a58'); save('c1_doorr',r)
    save('c1_light',light(420,200,210,96,190,(170,110,56),120,1.3,7)); a=cv(420,190); m=(np.abs((np.mgrid[0:190,0:420][1]-210)/150.)**2.6+np.abs((np.mgrid[0:190,0:420][0]-190)/182.)**2.6>1); a[m]=(*C('0f0b18')[0].astype(int),255); e=m&~ndi.binary_erosion(m,np.ones((3,3)),iterations=5); a[e]=(*STO[2].astype(int),255); e=m&~ndi.binary_erosion(m,np.ones((3,3)),iterations=2); a[e]=(*GLD[1].astype(int),255); save('c1_arch',a); save('c1_hero',frames([hero(k,1.,.55,H('ffd8a0')) for k in range(6)]),6)
def shot13():
    w,h=640,200; hz=92; save('c2_sky',dawn(w,h+24,hz+24,300,7)); save('c2_sea',frames([seapic(w,110,300,k,5) for k in range(4)]),4); save('c2_isle',volcano(200,100,100,96,86,74,C('3a2850','583860','8a5070','c47a7a'),5))
    fr=[]
    for k in range(4):
        o=cv(120,90); Y,X=grid(o); r=rnd(3)
        for i in range(26): t=(i+k/4.)/26.; x=20+t*78+math.sin(t*7)*6; y=84-t*66; s=4+t*13; m=np.hypot(X-x,Y-y)<s; o[m]=(*lerp(H('5a3a5a'),H('b87a8a'),t).astype(int),255); m&=np.hypot(X-x+s*.3,Y-y+s*.35)<s*.62; o[m]=(*lerp(H('8a5060'),H('f0b0a0'),t).astype(int),255)
        o[(bayer(90,120)<np.clip((np.mgrid[0:90,0:120][1]-60)/70.,0,.7))]=0; fr.append(o)
    save('c2_smoke',frames(fr),4)
    # the cliff with the palace, a stair down to a small jetty
    import front_free as FF
    o=cv(420,240); Y,X=grid(o); t=np.interp(np.arange(420),[0,150,214,240,262,300,330,420],[92,92,94,112,150,186,196,260])+noise1(420,5,((16,1),(6,.5)))*3; m=Y>=t[None]; e=fbm(240,420,9,6,30); o[m,:3]=ramp_at(C('17142e','28224a','43386a','6a5488','a87a90'),.50-(Y-t[None])/240.+(e-.5)*1.2+(X-150)/600.,bayer(240,420),.6)[m]; o[m,3]=255; tp=m&(Y<t[None]+4); o[tp,:3]=H('5a6a6a'); p=FF.small(); over(o,p,18,97-p.shape[0]); r=m&~np.roll(m,-1,1); o[r]=(*H('ffb890').astype(int),255)
    P=[(206,96),(232,116),(222,134),(250,152),(240,170),(276,190)]; [ink(o,lm(420,240,[a,b],5,5,False),H('8a7090')) or ink(o,lm(420,240,[(a[0],a[1]-2),(b[0],b[1]-2)],1.6,1.6,False),H('ffd0a0')) for a,b in zip(P,P[1:])]
    for x in(278,300,322,344): ink(o,lm(420,240,[(x,190),(x,214)],4),H('2e1e34'))
    ink(o,pm(420,240,[(264,186),(356,186),(358,193),(262,193)],False),H('6a4450')); ink(o,lm(420,240,[(264,186),(357,186)],1.6),H('ffc890')); ink(o,lm(420,240,[(352,186),(352,168)],2.4),H('3a2436')); ink(o,pm(420,240,[(348,160),(356,160),(355,169),(349,169)],False),FIR[3]); ink(o,em(420,240,352,165,2.4,3),FIR[4]); save('c2_cliff',o)
    b=[]
    for k in range(4): z=boat(0,big=.42,alone=True); q=cv(z.shape[1],z.shape[0]+4); over(q,z,0,[0,1,2,1][k]); b.append(q)
    save('c2_boat',frames(b),4); save('c2_gull',frames([gull(k) for k in range(4)]),4)
def gull(k):
    o=cv(24,14); d=[-5,-1,4,-1][k]; ink(o,lm(24,14,[(1,6+d*.6),(7,5-d*.3),(12,8)],2,2),H('f4e6e8')); ink(o,lm(24,14,[(23,6+d*.6),(17,5-d*.3),(12,8)],2,2),H('f4e6e8')); return o
def wave(w,h,k,cols,amp,L,seed=1,foam=None):
    o=cv(w,h); Y,X=grid(o); a=k*math.pi/4; t=amp*1.6+np.sin(X*2*np.pi/L+a)*amp+np.sin(X*2*np.pi/(L*.5)-a*2+1)*amp*.35; v=(Y-t)/h*1.3+(noise2(h,w,18,seed,4)-.5)*.35; m=Y>=t; o[m,:3]=ramp_at(cols,v,bayer(h,w),.7)[m]; o[m,3]=255
    if foam is not None: q=m&(Y<t+2)&(np.sin(X*2*np.pi/L+a)<-.1); o[q,:3]=foam
    return o
def shot14():
    w,h=520,170; save('c3_sky',dawn(w,h,86,330,12)); save('c3_sea',frames([seapic(w,60,330,k,8) for k in range(4)]),4)
    save('c3_far',frames([wave(448,60,k,C('e0a094','9a7aa0','5e5c94','34427e'),3,64,2,H('ffe0b8')) for k in range(8)]),8); save('c3_mid',frames([wave(480,80,k,C('8a78a4','4c5290','2c3a74','1c2858'),5,96,3,H('ffd8b8')) for k in range(8)]),8); save('c3_near',frames([wave(480,90,k,C('4a4a88','27326a','182250','0e1438'),8,160,4,H('c8b8e0')) for k in range(8)]),8)
    save('c3_boat',frames([boat(k) for k in range(8)]),8); o=cv(190,90); p_=FF_small(); ph=p_.shape[0]; i_=pm(190,90,[(0,ph+26),(12,ph+14),(22,ph-3),(168,ph-3),(178,ph+12),(190,ph+26)],False); form(o,i_,C('28224a','43386a','6a5488','8a6a90'),12,(.7,-.5),1.4,.5,.6,4); over(o,p_,30,0); q=o[...,3]>0; o[q,:3]=lerp(o[q,:3],H('9a6a92'),.62); save('c3_palace',o)
def FF_small(): import front_free as FF; o=FF.small(); h,w=o.shape[:2]; o=cv2.resize(o,(w*2//3,h*2//3),interpolation=cv2.INTER_AREA); o[...,3]=np.where(o[...,3]>120,255,0); return o
def shot15():
    w,h=420,190; Y,X=np.mgrid[0:h,0:w]; hz=118; o=sky(w,h,C('0e0a1c','241232','4c1c3c','8a2f3c','d85f3c','ff9c50'),.9,np.clip(1.02-np.hypot((X-210)/260.,(Y-104)/118.),0,1)); over(o,cloudbank(w,h,21,C('1c1028','34183a','5e2642','a44440'),20,(8,22),44)); save('c4_sky',o); save('c4_isle',volcano(420,190,210,130,176,118,C('140c1e','241430','3e1e3c','6a3040'),9)); g=light(420,190,210,38,120,(255,120,40),80,1.3,7); save('c4_glow',g)
    fr=[]
    for k in range(4):
        o=cv(260,120); Y,X=grid(o)
        for i in range(34): t=(i+k/4.)/34.; x=60+t*170+math.sin(t*6)*12; y=112-t*96; s=8+t*22; m=np.hypot(X-x,Y-y)<s; o[m]=(*lerp(H('5a2030'),H('1e1428'),t).astype(int),255); m&=np.hypot(X-x+s*.25,Y-y-s*.35)<s*.7; o[m]=(*lerp(H('c85030'),H('34203a'),min(1,t*1.5)).astype(int),255)
        fr.append(o)
    save('c4_smoke',frames(fr),4); save('c4_sea',frames([seapic(w,80,210,k,11,C('c0503c','6a2840','34183a','1a1030','0c0a1e')) for k in range(4)]),4); b=[]
    for k in range(8): z=boat(k,big=.5); q=z[...,3]>0; f_=(z[...,:3].astype(int).sum(2)>600)[...,None]; z[...,:3]=np.where(f_,z[...,:3],(z[...,:3]*.4).astype(np.uint8)); rim(z,H('ff8a48'),0,1,.7); b.append(z)
    save('c4_boat',frames(b),8); c=cv(420,90); t=70-np.abs(np.linspace(-1,1,420))**2*46+noise1(420,8,((14,1),(5,.7)))*5; m=np.mgrid[0:90,0:420][0]>=t[None]; c[m]=(*C('0a0714')[0].astype(int),255); save('c4_front',c)
V=lambda x,y:('V',x,y)
HALL='dust'
def shots():
    pl=[]
    for i,x,y,(px,py) in PLATES: s=1 if px>0 else -1 if px<0 else (1 if i%2 else -1)*.3; pl.append([f'b3_plate{i}',V(-20+x,-22+y),V(-20+x,-22+y),dict(go=1.5,fly=V(s*(70+i*9),-90-((i*37)%60)))])
    return dict(
    king=dict(music='',shots=[
      dict(time=9.,open=1.6,lines=[[1.2,'They say a castle remembers everyone who walks through it.'],[5.2,'This one had not heard a footstep in a hundred years.']],layers=[['a1_far',V(-40,-20),V(-40,-26)],['a1_rays',V(-40,-20),V(-40,-26),dict(add=True)],['a1_eyes',V(146,40),V(146,34),dict(show=5.6,fade=1.2)],
        ['a1_cl0',V(66,-14),V(46,-18)],['a1_cr0',V(224,-14),V(244,-18)],['a1_cl1',V(26,-34),V(-16,-42)],['a1_cr1',V(238,-34),V(280,-42)],['a1_cl2',V(-34,-70),V(-150,-90)],['a1_cr2',V(262,-70),V(378,-90)],['a1_hero',V(106,58),V(106,50),dict(frames=6,fps=6.,step=.7)]],specks=['dust',40],events=[[.2,'sound','slam'],[.2,'shake',.7],[2.4,'sound','step'],[3.6,'sound','step'],[4.8,'sound','step']]),
      dict(time=8.4,join='cut',lines=[[.6,'In the villages they still tell the children about him.'],[4.4,'The king who laughed so loud that the birds flew up.']],layers=[['a2_back',V(0,-16),V(-300,-16),dict(at=7.6)],
        ['a2_light0',V(-22,-40),V(-22,-40),dict(on=0,add=True,show=1.)],['a2_light1',V(138,-40),V(138,-40),dict(on=0,add=True,show=2.6)],['a2_light2',V(298,-40),V(298,-40),dict(on=0,add=True,show=4.2)],
        ['a2_fire',V(88,66),V(88,66),dict(on=0,frames=4,fps=9.,show=1.)],['a2_fire',V(248,66),V(248,66),dict(on=0,frames=4,fps=9.,show=2.6)],['a2_fire',V(408,66),V(408,66),dict(on=0,frames=4,fps=9.,show=4.2)],['a2_near',V(250,-50),V(-420,-50),dict(at=7.6)]],specks=['ember',14],events=[[1.,'sound','fire'],[2.6,'sound','fire'],[4.2,'sound','fire']]),
      dict(time=6.4,join='cut',lines=[[.6,'But they never tell them what became of him.']],layers=[['a3_back',V(-40,-20),V(-56,-20)],['a3_hand',V(-14,-16),V(-26,-18),dict(frames=5,fps=6.,once=True,start=2.4)]],specks=['dust',30],events=[[2.9,'sound','charge'],[3.4,'sound','slam'],[3.4,'shake',.6]],),
      dict(time=6.,join='dark',lines=[[2.2,'Only that there is still a light on, up there.']],layers=[['a4_back',V(-40,-16),V(-40,-16)],['a4_face',V(-5,-22),V(-5,-34),dict(frames=6,fps=3.2,once=True,start=1.6)],['a4_glow',V(-5,14),V(-5,2),dict(add=True,show=2.8,fade=.6,beat=[.5,.4])]],specks=['dust',18],events=[[2.6,'sound','thunder_far']]),
      dict(time=7.6,join='cut',lines=[[.8,'So look up now, little traveler.'],[4.,'This is the last king of the Ironfang.']],layers=[['a5_back',V(-40,-16),V(-40,-24)],['a5_king',V(-5,104),V(-5,-22),dict(go=.6,at=6.4)],['a5_floor',V(-40,106),V(-40,108)],['a5_hero',V(-34,36),V(-34,38),dict(frames=6,fps=7.)],
        ['a5_stone0',V(60,-60),V(60,190),dict(go=1.8,at=3.1,ease='in')],['a5_stone1',V(236,-50),V(236,190),dict(go=2.6,at=3.8,ease='in')],['a5_stone2',V(196,-40),V(196,190),dict(go=3.4,at=4.5,ease='in')],['a5_stone1',V(30,-50),V(30,190),dict(go=4.,at=5.2,ease='in')]],specks=['ember',40],events=[[.7,'sound','thunder_b'],[.8,'shake',.6],[1.6,'shake',.6],[2.6,'shake',.7],[3.6,'shake',.8],[4.6,'shake',.8],[5.6,'shake',.5]]),
      dict(time=3.4,join='cut',lines=[],layers=[['a6_floor',V(-50,-20),V(-50,-20)],['a6_crack',V(-50,-20),V(-50,-20),dict(show=1.1)],['a6_boot',V(10,-270),V(10,-126),dict(go=.7,at=1.1,ease='in')],['a6_dust',V(-50,52),V(-50,52),dict(frames=5,fps=7.,once=True,show=1.1,hide=1.8)],['a5_stone0',V(60,100),V(60,100),dict(show=1.1,go=1.1,fly=V(-90,-120))],['a5_stone1',V(220,104),V(220,104),dict(show=1.1,go=1.1,fly=V(100,-140))],['a5_stone2',V(110,104),V(110,104),dict(show=1.1,go=1.1,fly=V(-40,-170))],['a5_stone2',V(190,104),V(190,104),dict(show=1.1,go=1.1,fly=V(60,-160))]],specks=['dust',20],events=[[1.1,'sound','slam'],[1.1,'sound','hit_heavy'],[1.1,'shake',1.6],[1.1,'flash','ffe0b0'],[1.1,'specks',120]]),
      dict(time=6.6,join='cut',lines=[],title='Gorath',sub='The Unyielding',title_at=1.3,title_in=.5,low=True,layers=[['a7_back',V(-50,-26),V(-50,-22)],['a7_capel',V(-36,-10),V(-40,-10),dict(frames=4,fps=7.)],['a7_caper',V(206,-10),V(210,-10),dict(frames=4,fps=7.)],['a7_king',V(-5,-6),V(-5,-14),dict(frames=4,fps=9.,once=True,start=.5)]],specks=['ember',70],events=[[.7,'sound','roar'],[.7,'shake',1.4],[1.3,'shake',1.3],[1.3,'sound','thunder_a'],[1.9,'shake',1.],[2.6,'shake',.6]]),
    ]),
    change=dict(music='',shots=[
      dict(time=8.8,open=1.,lines=[[.8,'And for one breath, the whole island held still.'],[4.6,'The guards. The cooks. The woman with the bread. They all hoped.']],layers=[['b1_back',V(-50,-26),V(-56,-26)],['b1_king',V(58,-20),V(54,-20)],['b1_crown',V(146,-18),V(176,80),dict(go=2.4,at=3.1,ease='in')],['b1_hero',V(214,20),V(218,20),dict(frames=6,fps=4.)]],specks=['ash',26],events=[[3.1,'sound','hit'],[3.2,'shake',.3]]),
      dict(time=7.4,join='dark',lines=[[.8,'But a heart that was told to live forever takes no orders.'],[4.8,'Not even from a king.']],layers=[['a4_back',V(-40,-16),V(-40,-16)],['b2_plate',V(-20,-112),V(-20,-104)],['b2_heart',V(-20,-112),V(-20,-104),dict(add=True,beat=[.8,1.])],['b2_crack0',V(-20,-112),V(-20,-104),dict(show=2.6)],['b2_crack1',V(-20,-112),V(-20,-104),dict(show=4.1)],['b2_crack2',V(-20,-112),V(-20,-104),dict(show=5.6)],['b2_core',V(-20,-112),V(-20,-104),dict(add=True,beat=[.8,1.])]],specks=['ember',14],events=[[.05,'sound','step'],[1.3,'sound','step'],[2.55,'sound','step'],[2.6,'shake',.4],[3.8,'sound','step'],[4.1,'sound','hit'],[4.1,'shake',.6],[5.05,'sound','step'],[5.6,'sound','hit_heavy'],[5.6,'shake',1.],[6.3,'sound','step']]),
      dict(time=5.,join='cut',lines=[],layers=[['b3_back',V(-50,-26),V(-50,-22)],['b3_body',V(-20,-22),V(-20,-22)],*pl,['b3_glow',V(-50,-30),V(-50,-30),dict(add=True,show=1.4,beat=[1.6,.6])]],specks=['ember',60],events=[[.1,'sound','charge'],[.4,'shake',.5],[1.,'shake',.8],[1.5,'sound','slam'],[1.5,'sound','roar'],[1.5,'flash','fff0c0'],[1.5,'shake',1.8],[1.5,'specks',160],[2.6,'shake',1.]]),
      dict(time=5.6,join='cut',lines=[],title='Gorath',sub='King Without End',title_at=.9,title_in=.4,low=True,layers=[['b3_back',V(-50,-26),V(-50,-26)],['b4_fire',V(-50,18),V(-50,10),dict(frames=4,fps=8.)],['b4_king',V(-5,-10),V(-5,-18),dict(frames=4,fps=10.)],['b3_glow',V(-50,-30),V(-50,-30),dict(add=True,beat=[1.6,.8])]],specks=['ember',100],events=[[.2,'sound','roar'],[.2,'shake',1.4],[.9,'sound','thunder_a'],[.9,'shake',1.5],[1.8,'shake',1.],[2.8,'shake',.6]]),
    ]),
    sea=dict(music='music_intro',shots=[
      dict(time=9.,open=.6,lines=[[1.2,'That is how the story is told today, on the island of the ogres.'],[5.4,'They tell it with their doors open.']],layers=[['c1_out',V(-50,-26),V(-50,-22)],['c1_hero',V(56,6),V(56,-8),dict(frames=6,fps=7.,step=1.,go=2.2,at=9.)],['c1_doorl',V(-60,-20),V(-206,-20),dict(go=.8,at=5.2)],['c1_doorr',V(160,-20),V(306,-20),dict(go=.8,at=5.2)],['c1_light',V(-50,-30),V(-50,-30),dict(add=True,show=1.2,fade=2.4,hide=6.4)],['c1_arch',V(-50,-26),V(-50,-24)]],specks=['gold',40],events=[[.8,'sound','slam'],[.8,'shake',.5]]),
      dict(time=11.,lines=[[1.,'They tell of the king who asked for a second plate.'],[6.,'And of the boatman, who only said: took you long enough.']],layers=[['c2_sky',V(-10,-4),V(-120,-44),dict(at=10.)],['c2_isle',V(330,12),V(196,-28),dict(at=10.)],['c2_smoke',V(424,-50),V(290,-90),dict(at=10.,frames=4,fps=3.)],['c2_sea',V(-10,108),V(-130,68),dict(at=10.,frames=4,fps=4.)],['c2_boat',V(318,104),V(120,64),dict(at=10.,frames=4,fps=2.4)],['c2_cliff',V(-20,-34),V(-218,-74),dict(at=10.)],['c2_gull',V(40,20),V(300,2),dict(frames=4,fps=6.,bob=2.)],['c2_gull',V(20,34),V(250,24),dict(frames=4,fps=7.,bob=2.)]],specks=['petal',20],events=[]),
      dict(time=11.5,lines=[[1.,'Nobody was set free that day. Not yet.'],[6.,'But for one evening, nobody asked when it would stop.']],layers=[['c3_sky',V(-60,-24),V(-90,-24)],['c3_palace',V(30,-2),V(8,-2)],['c3_sea',V(-60,60),V(-90,60),dict(frames=4,fps=4.)],['c3_far',V(-70,66),V(-110,66),dict(frames=8,fps=5.)],['c3_mid',V(-60,80),V(-130,80),dict(frames=8,fps=6.)],['c3_boat',V(30,5),V(62,5),dict(frames=8,fps=4.,bob=2.)],['c3_near',V(-10,98),V(-150,98),dict(frames=8,fps=6.)],['c2_gull',V(270,14),V(120,2),dict(frames=4,fps=6.,bob=2.)]],specks=['spray',26],events=[]),
      dict(time=10.,lines=[],title='The Ashen Furnace',sub='the next island',title_at=4.2,title_in=1.2,low=True,layers=[['c4_sky',V(-50,-26),V(-50,-22)],['c4_smoke',V(100,-104),V(110,-108),dict(frames=4,fps=2.5)],['c4_isle',V(-50,-14),V(-50,-30)],['c4_glow',V(-50,-14),V(-50,-30),dict(add=True,beat=[.4,.5])],['c4_sea',V(-50,98),V(-50,92),dict(frames=4,fps=4.)],['c4_boat',V(60,74),V(110,66),dict(frames=8,fps=4.,bob=1.)],['c4_front',V(-50,80),V(-50,96)]],specks=['ember',60],events=[[1.,'sound','thunder_far'],[4.2,'sound','thunder_b'],[4.2,'shake',.7]]),
    ]))
def gd(v):
    if isinstance(v,tuple) and len(v)==3 and v[0]=='V': return f'Vector2({v[1]:g}, {v[2]:g})'
    if isinstance(v,dict): return '{'+', '.join(f'"{k}": {gd(x)}' for k,x in v.items())+'}'
    if isinstance(v,(list,tuple)): return '['+', '.join(gd(x) for x in v)+']'
    if isinstance(v,bool): return 'true' if v else 'false'
    if isinstance(v,float): return f'{v:g}' if v!=int(v) else f'{v:.1f}'
    if isinstance(v,str) and len(v)==6 and all(c in '0123456789abcdef' for c in v): return f'Color("{v}")'
    return json.dumps(v)
def write():
    from eruption_shots import ERUPTION; from king_shots import KING; from star_shots import STAR
    if not PLATES: shot10()                                       # the pieces of his armour are counted while they are drawn
    D={**shots(),'eruption':ERUPTION,**KING,**STAR}; T=['class_name Films','extends RefCounted','## The films inside the levels: the King stands up, the King breaks, the boat, the volcano breaks out. How a shot is written down: see Film.','## Written by Tools/pixel_kit/build_films.py, change timing and text there.','','const LIST := {']
    for n,f in D.items(): T.append(f'\t"{n}": {{"music": {json.dumps(f["music"])}, '+('"wind": true, ' if f.get('wind') else '')+'"shots": ['); T+=['\t\t'+gd({**s,'layers':[[a for a in l] for l in s['layers']]})+',' for s in f['shots']]; T.append('\t]},')
    open(os.path.join(HERE,'..','..','Game','scripts','ui','films.gd'),'w').write('\n'.join(T+['}'])+'\n')
def still(s,t):
    W=cv(320,138); W[:]=(13,10,20,255); whole=s['time']+1.5; pos=[]
    for l in s['layers']:
        o=l[3] if len(l)>3 else {}; pic,fr=LAY[l[0]]; w=pic.shape[1]//fr; k=t/whole
        if 'at' in o or 'by' in o: a=o.get('go',0); b=o.get('at',o.get('by',1)*whole); k=min(1,max(0,(t-a)/(b-a))); e=o.get('ease',''); k=k*k if e=='in' else 1-(1-k)**2 if e=='out' else k*k*(3-2*k)
        x,y=[l[1][i]+(l[2][i]-l[1][i])*k for i in(1,2)]; al=t-o.get('go',0)
        if 'fly' in o and al>0: x+=o['fly'][1]*al; y+=o['fly'][2]*al+150*al*al
        if 'on' in o: x+=pos[o['on']][0]; y+=pos[o['on']][1]
        pos.append((x,y)); sh=o.get('show',0); f=int(max(0,t-o.get('start',sh))*o.get('fps',0)); f=min(f,fr-1) if o.get('once') else f%fr
        if t<sh or t>o.get('hide',99): continue
        p=pic[:,f*w:f*w+w]
        if o.get('add'):
            z=cv(320,138); over(z,p,x,y); W[...,:3]=np.clip(W[...,:3].astype(int)+z[...,:3]*(z[...,3:]>0),0,255).astype(np.uint8)
        else: over(W,p,x,y)
    return W[...,:3]
def draw(only=None):
    import inspect
    for i in range(1,16): (only is None or i in only) and globals()[f'shot{i}']()
    if only is None or {10,11}&set(only): save('b3_glow',light(420,190,210,130,150,(120,50,14),110,1.2,6))
if __name__=='__main__':
    if len(sys.argv)>2 and sys.argv[1]=='show':
        n=int(sys.argv[2]); need={n}|({5} if n==6 else set())|({4} if n==9 else set())|({10} if n==11 else set())|({13} if n==14 else set()); draw(sorted(need)); L=[s for f in shots().values() for s in f['shots']]; T=[float(x) for x in sys.argv[3:]]; I=[still(L[n-1],t) for t in T]; q=np.zeros((-(-len(I)//2)*140,642,3),np.uint8); [q.__setitem__((slice(i//2*140,i//2*140+138),slice(i%2*322,i%2*322+320)),a) for i,a in enumerate(I)]; Image.fromarray(q).resize((1284,q.shape[0]*2),0).save('/tmp/wd/film.png')
    else: draw(); os.makedirs(OUT,exist_ok=True); [Image.fromarray(o).save(f'{OUT}/{n}.png') for n,(o,_) in LAY.items()]; write(); print(len(LAY),'pictures')
