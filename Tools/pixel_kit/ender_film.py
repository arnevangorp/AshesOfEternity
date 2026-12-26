"""The big painted pictures of the last boss: on his throne, his eyes, the memory of Death, standing up, and the cosmic form."""
from ender_kit import *
AR=C('0a0815','130f24','1f1836','31274f','4b3f74','7467a2','b6abdc'); SKN=C('3c2c54','6e587c','a48ca6','d0bccc','f0e4ea','fffaf6'); HR=C('07060f','100d20','1c1834','312a54','544a82'); CPE=C('150a30','2a1258','48208a','6e38bc','9c64e4','c89cff')
W,H2=400,225
ONLY=None; AN=dict(a=0.,p=0.)      # what is painted now (back / fig / None = all), and how far cape and hair have swung
def ovk(o,k):
    if ONLY!='back': over(o,k.o)
class K:
    def __init__(s,w,h,cx,cy,sc,flip=False): s.o=cv(w,h); s.w,s.h,s.cx,s.cy,s.s,s.fl=w,h,cx,cy,sc,-1 if flip else 1; s.sw=None
    def P(s,p):
        if s.sw: a,ph,y0,l=s.sw; p=[(x+a*math.sin(ph+y*.040+x*.015)*min(1,max(0,(y-y0)/l))**1.2,y+a*.35*math.sin(ph*1.+x*.05)*min(1,max(0,(y-y0)/l))) for x,y in p]
        return [(s.cx+x*s.s*s.fl,s.cy+y*s.s) for x,y in p]
    def m(s,p,sm=True): return pm(s.w,s.h,s.P(p),sm)
    def ln(s,p,a,b=None,sm=True): return lm(s.w,s.h,s.P(p),max(.8,a*s.s),max(.8,(a if b is None else b)*s.s),sm)
    def e(s,x,y,a,b): X,Y=s.P([(x,y)])[0]; return em(s.w,s.h,X,Y,a*s.s,b*s.s)
    def f(s,p,c,R=12,b=.5,sd=1,l=(-.5,-.85),k=1.6,t=.12,sm=True): m=s.m(p,sm); form(s.o,m,c,R*s.s,l,k,b,t,sd); return m
    def g(s,p,a=2,b=None,m=None,sm=True):
        q=s.ln(p,a,b,sm); q2=s.ln([(x-.4,y-.5) for x,y in p],a*.42,None,sm); q=q if m is None else q&m; q2=q2 if m is None else q2&m; ink(s.o,q,GLD[1]); ink(s.o,q&~np.roll(q,-1,0),GLD[2]); ink(s.o,q2,GLD[4])
def halo_ring(k,cx,cy,R,cos=False,seed=2):
    """the broken ring of stone behind his head"""
    r=rnd(seed); Y,X=grid(k.o); x0,y0=k.P([(cx,cy)])[0]; d=np.hypot(X-x0,Y-y0)/k.s; an=np.degrees(np.arctan2(Y-y0,X-x0)); 
    for a0,a1,dr in((-172,-140,0),(-134,-108,2),(-102,-80,-1),(-74,-44,1),(-38,-8,0),(-2,14,3),(168,180,2)): q=(np.abs(d-R-dr)<R*.105*(1-.35*np.abs((an-(a0+a1)/2)/(a1-a0)*2)**3))&(an>a0+r.uniform(0,3))&(an<a1); form(k.o,q,VST if not cos else NEB[1:],R*.1*k.s,(-.4,-.9),1.7,.45,.25,int(a0+200)); ink(k.o,q&(np.abs(d-R-dr+R*.05)<.9),GLD[3] if not cos else AUR[4])
def hairback(k,*a,**b): k.sw=(AN['a'],AN['p'],-14,110); hairback_(k,*a,**b); k.sw=None
def hairfront(k,*a,**b): k.sw=(AN['a']*.9,AN['p']+.3,-14,110); hairfront_(k,*a,**b); k.sw=None
def hairback_(k,x=0,y=0,wild=0.,cols=HR,l=(-.4,-.9)):
    q=[(x-20,y-34),(x-34,y-10),(x-38,y+24),(x-46-wild*30,y+58),(x-40-wild*44,y+96),(x-24,y+70),(x+24,y+70),(x+42+wild*46,y+100),(x+48+wild*30,y+58),(x+38,y+24),(x+34,y-10),(x+20,y-34),(x,y-44)]; m=k.f(q,cols,14,.36,7,l,1.6,.3)
    for i in range(-5,6):
        if i: p=[(x+i*4,y-38),(x+i*7,y-6),(x+i*8.2+wild*i*2,y+34),(x+i*9+wild*i*8,y+88)]; ink(k.o,k.ln(p,1.6,.8)&m,cols[0 if i%2 else 3]); ink(k.o,k.ln([(a+2,b) for a,b in p[:3]],.9)&m,cols[4 if i%3==0 else 2])
def shade(o,m,cols,amt=1.,blur=2.):
    """one or two steps darker (or lighter, amt<0) in the skin colours, with a soft dithered edge"""
    h,w=m.shape; q=cv2.GaussianBlur(m.astype(np.float32),(0,0),blur)*abs(amt); B=bayer(h,w); c=np.array(cols); on=o[...,3]>0; d=((o[...,None,:3].astype(float)-c[None,None])**2).sum(-1).argmin(-1); st=np.floor(q+B).astype(int); z=on&(st>0)&(((o[...,None,:3].astype(float)-c[None,None])**2).sum(-1).min(-1)<30); o[z,:3]=c[np.clip(d-int(np.sign(amt))*st,0,len(cols)-1)][z].astype(int)
def hairfront(k,*a,**b): k.sw=(AN['a']*.9,AN['p']+.3,-14,110); hairfront_(k,*a,**b); k.sw=None
def hairback_(k,x=0,y=0,wild=0.,cols=HR,l=(-.4,-.9)):
    q=[(x-20,y-34),(x-34,y-10),(x-38,y+24),(x-46-wild*30,y+58),(x-40-wild*44,y+96),(x-24,y+70),(x+24,y+70),(x+42+wild*46,y+100),(x+48+wild*30,y+58),(x+38,y+24),(x+34,y-10),(x+20,y-34),(x,y-44)]; m=k.f(q,cols,14,.36,7,l,1.6,.3)
    for i in range(-5,6):
        if i: p=[(x+i*4,y-38),(x+i*7,y-6),(x+i*8.2+wild*i*2,y+34),(x+i*9+wild*i*8,y+88)]; ink(k.o,k.ln(p,1.6,.8)&m,cols[0 if i%2 else 3]); ink(k.o,k.ln([(a+2,b) for a,b in p[:3]],.9)&m,cols[4 if i%3==0 else 2])
def shade(o,m,cols,amt=1.,blur=2.):
    """one or two steps darker (or lighter, amt<0) in the skin colours, with a soft dithered edge"""
    h,w=m.shape; q=cv2.GaussianBlur(m.astype(np.float32),(0,0),blur)*abs(amt); B=bayer(h,w); c=np.array(cols); on=o[...,3]>0; d=((o[...,None,:3].astype(float)-c[None,None])**2).sum(-1).argmin(-1); st=np.floor(q+B).astype(int); z=on&(st>0)&(((o[...,None,:3].astype(float)-c[None,None])**2).sum(-1).min(-1)<30); o[z,:3]=c[np.clip(d-int(np.sign(amt))*st,0,len(cols)-1)][z].astype(int)
def gorget(k,l=(-.5,-.8)):
    """high collar of dark steel: hides the neck, so the face ends where the chin ends"""
    k.f([(-19,30),(-13,38),(0,43),(13,38),(19,30),(24,70),(-24,70)],AR,8,.20,9,l,1.3,.08,False); k.f([(-4,42),(0,40),(4,42),(7,70),(-7,70)],AR,6,.30,8,l,1.4,.08,False); k.g([(-19,31),(-14,40),(0,47),(14,40),(19,31)],1.5,None,None,False); k.g([(0,47),(0,62)],1.2,None,None,False)
def head(k,x=0,y=0,eye=1.,cos=0.,l=(-.5,-.8),mouth=0,detail=True):
    """long pale face, narrow eyes, black hair with a parting. cos = how much of it has turned to sky (0..1, from his left side)"""
    o=k.o; Sx=SKN; S=k.s; q=lambda p:[(x+a,y+b) for a,b in p]; bl=2.4*S
    f=k.f(q([(-24,-26),(-25.5,-6),(-25,14),(-22.5,25),(-15.5,36),(-8,42.5),(-3.5,44.5),(3.5,44.5),(8,42.5),(15.5,36),(22.5,25),(25,14),(25.5,-6),(24,-26),(0,-42)]),Sx,20,.72,4,l,.75,.03); M=lambda p:k.m(q(p))&f; side=1 if l[0]<0 else -1
    for sg in(-1,1):
        g=lambda p:[(sg*a,b) for a,b in p]; st=1.5 if sg==side else .8
        shade(o,M(g([(26,12),(18.5,21),(13.5,33),(12,42),(24,28)])),Sx,st,bl); shade(o,M(g([(3,2),(8,-3),(20,-4),(24,1),(19,9),(8,9),(4,8)])),Sx,1.25,1.1*S); shade(o,M(g([(26,-28),(19,-20),(23,2),(27,2)])),Sx,st,bl)
    shade(o,M([(side*1.5,3),(side*2.5,14),(side*5.5,24),(side*1,28),(side*7,29),(side*8,20),(side*5,8)]),Sx,1.3,1.*S); shade(o,M([(-side*1.8,6),(-side*.2,6),(-side*.2,22),(-side*2,22)]),Sx,-1.2,.7*S); shade(o,M([(-4,37.6),(4,37.6),(2.6,39.4),(-2.6,39.4)]),Sx,.7,.8*S)
    ink(o,k.ln(q([(-4.2,25.4),(-2.6,27.2),(0,26.6),(2.6,27.2),(4.2,25.4)]),1.2),Sx[1]); ink(o,k.ln(q([(-7.4,34.2),(-3.4,33.2),(0,33.8),(3.4,33.2),(7.4,34.2)]),1.3),Sx[1]); ink(o,k.ln(q([(-4.4,33.9),(4.4,33.9)]),.9),Sx[0])
    if mouth: ink(o,k.m(q([(-5,33),(0,32.5),(5,33),(2.6,35.4+mouth*2.6),(-2.6,35.4+mouth*2.6)])),Sx[0])
    for sg in(-1,1):
        g=lambda p:q([(sg*a,b) for a,b in p])
        if eye>0:
            u=3.2*eye; w=k.m(g([(6,5.2),(10,4.6-u),(15.5,3.2-u),(21,1.2),(17.5,5),(11,6.4)])); ink(o,w,SKN[3]); X0=x+sg*13.4; ir=k.e(X0,y+2.9,3.3,3.5)&w; ink(o,ir,AUR[0]); ink(o,k.e(X0,y+3.6,2.6,2.4)&w,AUR[1]); ink(o,k.e(X0,y+4.6,1.9,1.2)&w,AUR[2]); ink(o,k.e(X0,y+2.6,1.1,1.4)&w,HR[0]); ink(o,k.e(X0-1.3,y+1.6,.8,.8)&w,AUR[4]); ink(o,k.ln(g([(5.4,5.6),(10,4.2-u),(15.5,2.8-u),(22.6,.2)]),1.9,1.),HR[0]); ink(o,k.ln(g([(9,6.8),(14,6.6),(18.5,4.6)]),.8),Sx[1])
        else: ink(o,k.ln(g([(5.6,4.6),(12,6.4),(18,5.2),(22.6,2.4)]),1.7,1.),HR[0]); ink(o,k.ln(g([(8,1.4),(14,.4),(20,.6)]),.8),Sx[1])
        ink(o,k.ln(g([(4.4,-1.4),(9,-5),(17,-7.6),(25,-5.4)]),2.7,1.1),HR[1])
    if cos>0:
        Y,X=grid(o); lim=k.cx+(x+27-54*cos)*S; edge=X+np.sin(Y*.35)*2.5+(fbm(k.h,k.w,8,3)-.5)*16>lim; z=f&edge; lum=px.lab(o[...,:3])[...,0]/100.; keep=lum<.12; v=lum*.95-.10+(fbm(k.h,k.w,14,5)-.5)*.28; N=ramp_at(NEB,v,bayer(k.h,k.w),.7); o[z&~keep,:3]=N[z&~keep]; r=rnd(3).rand(k.h,k.w)<.02; o[z&r&~keep,:3]=255; e=f&edge&~np.roll(edge,1,1); ink(o,e,AUR[4])
        for sg in((1,) if cos<.8 else(-1,1)): w=k.m(q([(sg*a,b) for a,b in((5.6,5.4),(10,1.4),(15.5,-.2),(22,.8),(17.5,5.4),(11,6.8))])); ink(o,w,AUR[4]); ink(o,k.ln(q([(sg*a,b) for a,b in((5,6),(10,.6),(15.5,-1),(23,.2))]),1.3),AUR[0])
    return f
def hairfront_(k,x=0,y=0,cols=HR,wild=0.,l=(-.4,-.9)):
    q=lambda p:[(x+a,y+b) for a,b in p]; o=k.o
    A=[[(-3,-42),(-16,-41),(-28,-30),(-33,-6),(-33,22),(-39-wild*8,52),(-34-wild*26,84),(-28,54),(-25,24),(-25,2),(-21,-14),(-10,-26)],[(-5,-42),(12,-43),(27,-31),(34,-6),(33,22),(40+wild*8,54),(33+wild*30,90),(28,54),(26,24),(26,2),(22,-12),(12,-24)],[(-6,-41),(6,-40),(15,-28),(20,-14),(23,2),(17,-9),(9,-20),(1,-28)],[(-2,-42),(-12,-36),(-19,-22),(-22,0),(-17,-12),(-11,-22),(-4,-29)]]
    for i,p in enumerate(A):
        m=k.f(q(p),cols,7,.40,11+i,l,1.7,.2); 
        for d in(.28,.55,.8):
            c=[tuple(np.array(p[j])*(1-d)+np.array(p[-1-j])*d) for j in range(1,len(p)//2)]; ink(o,k.ln(q(c),1.3,.7)&m,cols[4 if d==.28 else 0 if d==.55 else 3])
def frame_(a,b):
    """local axes of a limb: t along it (0..1), n across in units"""
    dx,dy=b[0]-a[0],b[1]-a[1]; n=math.hypot(dx,dy); return lambda t,u:(a[0]+dx*t-dy/n*u,a[1]+dy*t+dx/n*u)
def shoulder(k,sg,x,y,sc=1.,R=None,l=(-.5,-.85)):
    """pointed pauldron in three plates with golden edges"""
    q=lambda p:[(x+sg*a*sc,y+b*sc) for a,b in p]
    for i,(p,e) in enumerate((([(-8,20),(8,40),(20,52),(30,40),(30,20),(10,6)],[(-8,20),(8,40),(20,52),(30,40),(31,22)]),([(-14,8),(4,26),(24,32),(44,20),(32,2),(10,-8)],[(-14,8),(4,26),(24,32),(45,19)]),([(-20,-6),(-8,8),(14,16),(34,8),(56,-16),(30,-14),(12,-22),(-8,-18)],[(-20,-6),(-8,8),(14,16),(34,8),(57,-17),(30,-15)]))): m=k.f(q(p),AR,9*sc,.46+i*.07,30+i,l,1.9,.08,False); k.g(q(e),2.,None,None,False)
    ink(k.o,k.m(q([(10,-13),(14,-4),(10,7),(6,-4)]),False),GLD[3]); k.g(q([(10,7),(10,14)]),1.4); k.g(q([(-6,-6),(6,-4)]),1.2); k.g(q([(14,-4),(30,-7)]),1.2)
def chest(k,x=0,y=0,l=(-.5,-.85),cape=True):
    """breastplate after the concept: dark, sharp, golden lines that run from a star; layered plates down to the belt"""
    q=lambda p:[(x+a,y+b) for a,b in p]; o=k.o
    k.f(q([(-36,-4),(-40,18),(-27,58),(-21,92),(21,92),(27,58),(40,18),(36,-4),(12,-12),(-12,-12)]),AR,26,.36,41,l,1.5,.08,False)
    for i,(yy,ww) in enumerate(((76,20),(64,22),(52,25))): p=[(-ww,yy-10),(0,yy+4),(ww,yy-10),(ww-1,yy+4),(0,yy+19),(1-ww,yy+4)]; k.f(q(p),AR,6,.50,43+i,l,1.7,.08,False); k.g(q([(1-ww,yy+4),(0,yy+19),(ww-1,yy+4)]),1.6,None,None,False)
    k.f(q([(-37,2),(-38,20),(-28,40),(0,58),(28,40),(38,20),(37,2),(14,-8),(-14,-8)]),AR,22,.48,44,l,1.7,.08,False); k.g(q([(-38,20),(-28,40),(0,58),(28,40),(38,20)]),2.2,None,None,False)
    x0,y0=k.P(q([(0,18)]))[0]
    for p in([(10,14),(24,4),(36,6)],[(10,20),(24,22),(34,32)],[(6,26),(12,36),(12,46)],[(24,4),(30,-4)]): [k.g(q([(sg*a,b) for a,b in p]),1.6) for sg in(-1,1)]
    k.g(q([(0,28),(0,92)]),2.); ring=np.abs(np.hypot(grid(o)[1]-x0,grid(o)[0]-y0)-11*k.s)<max(.8,.9*k.s); ink(o,ring,GLD[3]); star8(o,x0,y0,16*k.s,22*k.s,GLD,1.); ink(o,k.m(q([(0,62),(-3.4,68),(0,75),(3.4,68)]),False),AUR[2])
    for sg in(-1,1): g=lambda p:q([(sg*a,b) for a,b in p]); k.f(g([(2,2),(6,-16),(16,-27),(19,-10),(14,2)]),AR,5,.50,50,l,1.8,.08,False); k.g(g([(2,2),(6,-16),(16,-27),(19,-10)]),1.6,None,None,False)
def faulds(k,x,y,l=(-.5,-.85),long_=1.):
    """belt and the plates that hang from it"""
    q=lambda p:[(x+a,y+b*long_) for a,b in p]
    for sg in(-1,1):
        for i,p in enumerate(([(14,2),(30,8),(44,44),(30,52),(16,34)],[(6,2),(22,4),(34,30),(20,46),(6,28)])): g=q([(sg*a,b) for a,b in p]); k.f(g,AR,9,.42+i*.08,70+i,l,1.8,.08,False); k.g(g[1:],1.8,None,None,False)
    k.f(q([(-22,-6),(22,-6),(23,4),(0,12),(-23,4)]),AR,5,.60,73,l,1.7,.08,False); k.g(q([(-22,-6),(0,-3),(22,-6)]),1.6); k.g(q([(-23,4),(0,12),(23,4)]),1.8,None,None,False); ink(k.o,k.m(q([(0,-5),(-6,3),(0,12),(6,3)]),False),GLD[2]); ink(k.o,k.m(q([(0,-1),(-3,3),(0,8),(3,3)]),False),AUR[2])
def tabard(k,x,y,n,w=12,l=(-.5,-.85)):
    p=[(x-w,y),(x+w,y),(x+w*1.15,y+n*.72),(x,y+n),(x-w*1.15,y+n*.72)]; k.f(p,CPE,14,.48,5,l,1.2,.2,False); k.g([(x-w,y),(x-w*1.15,y+n*.72),(x,y+n),(x+w*1.15,y+n*.72),(x+w,y)],1.8,None,None,False); star8(k.o,*k.P([(x,y+n*.36)])[0],7*k.s,12*k.s); k.g([(x,y+n*.52),(x,y+n*.86)],1.2)
def greave(k,x,y,kx,ky,fx,fy,l=(-.5,-.85),sd=1):
    """leg: thigh to the knee, shin to a pointed boot"""
    if math.hypot(kx-x,ky-y)>24: F=frame_((x,y),(kx,ky)); k.f([F(0,-14),F(0,14),F(1,10),F(1,-10)],AR,11,.40,sd,l,1.7,.08,False); k.g([F(.3,-13),F(.55,0),F(.3,13)],1.6,None,None,False)
    F=frame_((kx,ky),(fx,fy)); k.f([F(.05,-10),F(.05,10),F(.34,12),F(.80,7),F(.92,7),F(.92,-7),F(.80,-7),F(.34,-12)],AR,11,.46,sd+1,l,1.8,.08,False); k.g([F(.1,0),F(.86,0)],2.); [k.g([F(t,-u),F(t+.16,0),F(t,u)],1.6,None,None,False) for t,u in((.30,11.5),(.52,9.6))]
    k.f([(kx-13,ky-6),(kx-5,ky-15),(kx+5,ky-15),(kx+13,ky-6),(kx+10,ky+10),(kx,ky+22),(kx-10,ky+10)],AR,9,.58,sd+2,l,1.8,.08,False); k.g([(kx-13,ky-6),(kx-10,ky+10),(kx,ky+22),(kx+10,ky+10),(kx+13,ky-6)],1.8,None,None,False); ink(k.o,k.m([(kx,ky-9),(kx-4,ky),(kx,ky+10),(kx+4,ky)],False),GLD[3])
    s_=-1 if fx<0 else 1; k.f([(fx-8,fy-14),(fx+8,fy-14),(fx+9+s_*3,fy-1),(fx+s_*11+4,fy+9),(fx+s_*11-4,fy+10),(fx-9+s_*3,fy+3)],AR,7,.50,sd+3,l,1.8,.08,False); k.g([(fx-9,fy-6),(fx+s_*2,fy+1),(fx+9,fy-6)],1.6,None,None,False)
def hand(k,pts,w=5.4,cols=SKN,b=.66):
    for i,p in enumerate(pts): m=k.ln(p,w,w*.6); form(k.o,m,cols,3*k.s,(-.4,-.9),1.5,b,.04,60+i); e=m&~np.roll(m,-1,0); ink(k.o,e,cols[1])
def arm(k,s_,e_,h_,w=None,sd=1,l=(-.5,-.85)):
    """upper arm, sharp elbow plate, vambrace that gets wider to the elbow"""
    F=frame_(s_,e_); k.f([F(0,-10),F(0,10),F(1,8),F(1,-8)],AR,9,.40,sd,l,1.7,.08,False); k.g([F(.45,-9),F(.62,0),F(.45,9)],1.5,None,None,False)
    G=frame_(e_,h_); u=1 if G(0,1)[1]>G(0,-1)[1] else -1; k.f([G(-.02,-8),G(-.02,8),G(.18,12),G(.55,9),G(.90,6.4),G(1,7.6),G(1,-7.6),G(.90,-6.4),G(.55,-9),G(.18,-12)],AR,9,.50,sd+1,l,1.8,.08,False)
    k.g([G(.16,0),G(.88,0)],1.7); k.g([G(1,-7.6),G(.92,0),G(1,7.6)],2.,None,None,False); k.g([G(.34,-11),G(.52,0),G(.34,11)],1.6,None,None,False)
    k.f([G(-.28,u*3),G(-.06,-9),G(.16,-9),G(.30,0),G(.16,9),G(-.06,9)],AR,7,.60,sd+2,l,1.9,.08,False); k.g([G(.16,-9),G(.30,0),G(.16,9)],1.8,None,None,False); k.g([G(-.28,u*3),G(.0,0)],1.3)
def sub(k,x,y,f): X,Y=k.P([(x,y)])[0]; z=K(k.w,k.h,X,Y,k.s*f,k.fl<0); z.o=k.o; return z
def hall(w,h,cx,base,ww=190,moonx=30,dark=1.,seed=11):
    """the great window from close by, with the pillars beside it"""
    o=sky(w,h,VST[:3],.7,np.clip(1.2-np.mgrid[0:h,0:w][0]/h,0,1)); o[...,:3]=lerp(bricks(h,w,VST,4,21,12,1),o[...,:3],.25); Y,X=grid(o); top=base-250; a=lambda q:arch(w,h,cx-ww/2+q,cx+ww/2-q,top+q*1.1,base)
    ink(o,a(-9),VST[3]); ink(o,a(-6),VST[1]); ink(o,a(-2),GLD[2]); ink(o,a(0),VST[0]); g=a(4); z=nebula(h,w,seed)*1.08; o[g,:3]=np.clip(z,0,255)[g]; q=o.copy(); halo(q,cx+moonx,46,74,H('c8a8ff'),.85,7); moon(q,cx+moonx,46,31,C('9a8ad8','c0b4ee','e4dcff','ffffff'),4,16); o[g]=q[g]
    L_=np.zeros((h,w),bool)
    for d in(-ww*.21,ww*.21): L_|=np.abs(X-cx-d)<1.5
    L_|=(np.abs(X-cx)<1.)
    for y in range(int(top+70),int(base),44): L_|=np.abs(Y-y)<1.1
    for x,y,r in((cx,top+58,24),(cx-ww*.21,top+96,17),(cx+ww*.21,top+96,17)): d=np.hypot(X-x,Y-y); L_|=np.abs(d-r)<1.2
    ink(o,L_&g,VST[0]); e=np.roll(L_,1,1)&~L_&g; o[e,:3]=lerp(o[e,:3],GLD[3],.35)
    for sg in(-1,1):
        x=cx+sg*(ww/2+28); m=np.abs(X-x)<17; o[m,:3]=ramp_at(VST,.60-(X-x)/60.-Y/h*.12-np.where((Y+7)%22<1,.16,0),bayer(h,w),.6)[m]; 
    return o
def steps(o,cx,y,ws,hs=9):
    h,w=o.shape[:2]
    for i,a in enumerate(ws): box(o,cx-a,y+i*hs,cx+a,y+i*hs+hs,VST[3]); box(o,cx-a,y+i*hs,cx+a,y+i*hs+2,VST[6]); box(o,cx-a,y+i*hs+hs-1,cx+a,y+i*hs+hs,VST[1]); [box(o,x,y+i*hs+3,x+1,y+i*hs+hs-1,VST[2]) for x in range(int(cx-a+17+i*7),int(cx+a),31)]; box(o,cx-24,y+i*hs,cx+24,y+i*hs+hs,PUR[2 if i%2 else 3]); box(o,cx-24,y+i*hs+hs-1,cx+24,y+i*hs+hs,PUR[0]); [box(o,cx+d,y+i*hs,cx+d+2,y+i*hs+hs,GLD[2]) for d in(-24,22)]
def motes(o,n,seed,cols=AUR[1:],box_=None):
    r=rnd(seed); h,w=o.shape[:2]; x0,y0,x1,y1=box_ or(0,0,w,h)
    for _ in range(n): x,y=r.randint(x0,x1-2),r.randint(y0,y1-2); s=r.choice([1,1,1,2]); o[y:y+s,x:x+s,:3]=cols[r.randint(len(cols))]
def pic_throne(eye=0.,glow_=1.):
    """shot 2: he sits, tired, his head on his hand, the broken scythe over his hip"""
    w,h=W,H2+20; cx=200; o=hall(w,h,cx,198,200,52); Y,X=grid(o); fl=Y>=194; o[fl,:3]=ramp_at(VFL,.46-(Y-194)/200.-np.abs(X-cx)/500.,bayer(h,w),.6)[fl]
    for sg in(-1,1): g=guardian(1.5); g=g if sg<0 else g[:,::-1]; g[...,:3]=(g[...,:3]*.62).astype(np.uint8); over(o,g,cx+sg*158-57,38)
    T=throne(1.46); T[...,:3]=(T[...,:3]*.86).astype(np.uint8); over(o,T,cx-109,-8); steps(o,cx,h-30,(104,122,142),10); glow(o,cx+30,60,150,(70,50,150),.5,110)
    k=K(w,h,cx,151,.98); L=(-.45,-.9)
    k.f([(-34,-84),(-48,-40),(-52,10),(-62,52),(-92,92),(-44,94),(0,74),(44,96),(110,98),(80,58),(60,16),(52,-36),(34,-84)],CPE,20,.30,3,L,1.4,.35)
    for p in([(-42,-50),(-46,10),(-70,88)],[(44,-50),(50,14),(80,92)],[(54,0),(68,50),(100,96)],[(-52,30),(-66,62),(-84,90)]): ink(k.o,k.ln(p,2.6,1.2),CPE[0]); ink(k.o,k.ln([(x+2.6,y) for x,y in p],1.4,.8),CPE[4])
    k.g([(-62,52),(-92,92),(-44,94)],2.2); k.g([(44,96),(110,98),(80,58)],2.2); hx,hy=-7,-111; z=sub(k,hx,hy,.70); hairback(z,0,4,.5)
    chest(k,0,-78,L); faulds(k,0,6,L,.8); greave(k,-18,6,-31,16,-28,90,L,60); greave(k,18,6,32,16,32,90,L,70); tabard(k,0,14,58,11,L); shoulder(k,1,34,-78,.92); shoulder(k,-1,-34,-76,.92)
    a,b=scythe_parts(.98); a=turn(a,-5); over(k.o,a,cx-150,64); b=turn(b,-58); over(k.o,b,cx+66,120)
    arm(k,(48,-50),(62,-14),(30,-2),sd=80); hand(k,[[(32,-6),(24,-7),(20,1)],[(32,-3),(23,-3),(18,5)],[(32,1),(24,2),(20,9)],[(33,-8),(27,-11),(21,-10)]],4.4)
    gorget(z,L); head(z,0,0,eye,0,L); hairfront(z,0,0,HR,.3)
    arm(k,(-47,-48),(-60,-14),(-36,-72),sd=90); hand(k,[[(-35,-74),(-31,-83),(-23,-88)],[(-37,-76),(-33,-87),(-25,-93)],[(-39,-76),(-36,-90),(-27,-98)],[(-33,-72),(-27,-79),(-20,-83)]],4.4)
    rim(k.o,H('8a70d8'),1,0,.5); rim(k.o,H('b8a4f0'),0,1,.5); ovk(o,k)
    if ONLY=='fig': return k.o
    if glow_: x,y=cx-150+68,64+68; glow(o,x+16,y-6,44,(120,70,220),.8*glow_); glow(o,x+16,y-6,13,(200,170,255),.9*glow_)
    for x in(26,374,58,342): over(o,candles(3,x),x-10,h-50+(8 if x in(58,342) else 0)); glow(o,x,h-46,46,(150,96,50),.8)
    motes(o,46,3); return o[:H2+12]
def pic_eyes(eye=1.):
    """shot 4: his eyes open"""
    w,h=W,H2; YY,XX=np.mgrid[0:h,0:w]; o=sky(w,h,C('0a0716','150e2c','24174a','34206a'),.8,np.clip(1.1-np.hypot((XX-250)/260.,(YY-70)/170.),0,1)); L=(.55,-.75); k=K(w,h,196,98,2.0); halo_ring(k,2,-8,66); hairback(k,0,4,.3,HR,L); gorget(k,L); b=K(w,h,196,98,2.9); b.o=k.o; chest(b,0,40,L); shoulder(b,1,36,40,1.,None,L); shoulder(b,-1,-36,40,1.,None,L); head(k,0,0,eye,0,L); hairfront(k,0,0,HR,.25,L)
    X=XX; Y=YY; a=k.o[...,3]>0; sh=np.clip(.66+(X-150)/330.,.46,1.06); sh=np.floor(sh*9+bayer(h,w))/9; e=(np.abs(Y-104)<9)&(np.abs(np.abs(X-196)-27)<18)&(k.o[...,2]>k.o[...,1]+40); sh=np.where(e,1.05,sh); k.o[a,:3]=np.clip(k.o[...,:3]*sh[...,None],0,255)[a]; rim(k.o,H('9c80e8'),-1,0,.8); ovk(o,k)
    if ONLY=='fig': return k.o
    for sg in(-1,1): glow(o,196+sg*27,104,34,(120,60,240),.75,13); glow(o,196+sg*27,104,7,(230,210,255),.5,4)
    motes(o,60,5); return o
def pic_memory():
    """shot 5: what he did. Death bows, he stands in front of it, the scythe lies broken between them; only shapes against the light"""
    w,h=W,H2+12; Y,X=np.mgrid[0:h,0:w]; cx=196; d=np.hypot((X-cx)/250.,(Y-92)/150.); an=np.arctan2(Y-92,X-cx); o=sky(w,h,C('140a2c','2e1560','5a2ca8','9a62e8','d8b8ff','fff6ff'),.9,np.clip(1.06-d*1.15,0,1)); ray=(np.sin(an*22+AN['p'])>.35)&(bayer(h,w)<.35)&(d>.12); o[ray,:3]=lerp(o[ray,:3],H('ffffff'),.16); S=H('120a24'); S2=H('2c1a56'); E=H('e8d4ff'); fy=212
    k=K(w,h,296,fy,1.12); k.sw=(AN['a']*.7,AN['p']+2,-150,150); D=k.m([(-46,4),(-60,-30),(-54,-72),(-46,-98),(-58,-112),(-60,-128),(-50,-142),(-30,-152),(-12,-158),(2,-150),(12,-130),(34,-104),(62,-60),(74,-20),(104,4)]); ink(k.o,D,S); [ink(k.o,k.ln(p,2.6,1)&D,S2) for p in([(-26,-104),(-34,-50),(-30,4)],[(0,-112),(8,-50),(4,4)],[(26,-94),(44,-40),(54,4)],[(-14,-150),(-26,-132),(-28,-112)])]; ink(k.o,k.m([(-56,-126),(-46,-134),(-36,-126),(-36,-112),(-46,-104),(-56,-112)]),H('05030c')); ink(k.o,k.e(-49,-119,1.7,1.7),AUR[3])
    ink(k.o,k.m([(-40,-84),(-62,-64),(-80,-44),(-74,-36),(-52,-46),(-30,-62)]),S); [ink(k.o,k.ln([(-76,-41+i*2.4),(-88,-40+i*5),(-95,-33+i*6)],2.4,.9),S) for i in range(4)]; rim(k.o,E,1,0,.9); rim(k.o,E,0,1,.6); ovk(o,k)
    if ONLY=='fig': return k.o
    fl=Y>=fy; o[fl,:3]=S; o[(Y==fy),:3]=E
    for q,x,t in((scythe_parts(.62)[0],118,6),(scythe_parts(.62)[1],214,-4)): q=turn(q,t); m=q[...,3]>0; q[m,:3]=S.astype(int); rim(q,E,0,1,1.); ys=np.where(m.any(1))[0]; q=q[ys[0]:ys[-1]+1]; over(o,q,x,fy+3-q.shape[0])
    k=K(w,h,82,fy,1.12); L_=lambda p,sm=True:ink(k.o,k.m(p,sm),S)
    k.sw=(AN['a']*1.3,AN['p'],-90,80); L_([(-8,-86),(-22,-72),(-34,-44),(-52,-16),(-78,2),(-40,-2),(-20,2),(0,-20),(8,-60)]); k.sw=None; L_([(-10,-84),(2,-88),(12,-82),(13,-62),(9,-42),(12,-22),(10,2),(20,4),(4,4),(2,-20),(-2,-36),(-8,-18),(-10,2),(0,4),(-18,4),(-17,-20),(-13,-46)],False); L_([(-6,-104),(1,-109),(8,-106),(10,-99),(8,-93),(3,-89),(-4,-92)]); k.sw=(AN['a'],AN['p']+1,-112,40); L_([(2,-109),(-8,-108),(-15,-98),(-26,-82),(-42,-72),(-28,-72),(-14,-80),(-4,-92)]); k.sw=None; L_([(-14,-86),(-24,-92),(-16,-82)],False); L_([(8,-86),(20,-92),(14,-80)],False)
    ink(k.o,k.ln([(8,-78),(22,-66),(36,-70)],6,4.4,False),S); rim(k.o,E,-1,0,.9); rim(k.o,E,0,1,.6)
    s=sword(.46,False); a=math.radians(-46); s=turn(s,-46); m=s[...,3]>0; s[m,:3]=S.astype(int); rim(s,E,0,1,1.); rim(s,E,1,0,.8); hx,hy=k.P([(38,-71)])[0]; n=s.shape[0]; ly=(256-150)*.46; over(o,s,hx-n/2-math.sin(a)*ly,hy-n/2-math.cos(a)*ly); over(o,k.o); glow(o,150,92,60,(150,110,220),.4); motes(o,70,8,[E,H('ffffff'),AUR[2]]); return o
def standing(k,cos=0.,l=(-.45,-.9),legs=False):
    """the whole man: hip at 0,0"""
    wd=.7 if cos==0 else 1.1; HC=HR if cos<.9 else [lerp(a,b,.6) for a,b in zip(HR,NEB)]; e=1.; k.sw=(AN['a']*1.7,AN['p']+.8,-60,190)
    k.f([(-34,-84),(-66-wd*8,-20),(-78-wd*26,60),(-110-wd*50,136),(-70,122),(-40,136),(0,124),(44,138),(74,122),(120+wd*50,138),(88+wd*24,56),(68+wd*8,-20),(34,-84)],CPE,24,.34,3,l,1.4,.4)
    for p in([(-42,-60),(-66,20),(-90,126)],[(42,-60),(68,16),(98,126)],[(58,-20),(96,60),(146,132)],[(-56,-20),(-90,60),(-136,130)],[(30,0),(40,70),(48,132)],[(-30,0),(-38,70),(-44,130)]): ink(k.o,k.ln(p,3,1.4),CPE[0]); ink(k.o,k.ln([(a+3,b) for a,b in p],1.6,.8),CPE[4])
    k.g([(-78-wd*26,60),(-110-wd*50,136),(-70,122)],2.2); k.g([(74,122),(120+wd*50,138),(88+wd*24,56)],2.2); k.sw=None; z=sub(k,0,-113,.70); hairback(z,0,4,wd,HC); halo_ring(z,0,-6,72,cos>.5)
    if legs: greave(k,-14,20,-20,64,-27,128,l,60); greave(k,14,20,20,64,28,128,l,70)
    chest(k,0,-78,l); faulds(k,0,8,l,1.15); tabard(k,0,18,84,11,l); shoulder(k,1,35,-78,1.); shoulder(k,-1,-35,-78,1.); gorget(z,l); return z,HC
def pic_rise():
    """shot 6: he stands, the stones lift off the floor, the sword is back in his hand, the scythe falls"""
    w,h=W,H2+12; cx=212; o=hall(w,h,cx,196,220,-64); Y,X=grid(o); fl=Y>=192; o[fl,:3]=ramp_at(VFL,.52-(Y-192)/160.-np.abs(X-cx)/420.,bayer(h,w),.6)[fl]; [ink(o,fl&(np.abs(np.hypot((X-cx)/150.,(Y-218)/24.)-r_)<t),GLD[2]) for r_,t in((1.,.016),(.92,.008),(.60,.014))]; glow(o,cx,96,200,(90,60,190),.6,150)
    k=K(w,h,cx,123,.76); L=(-.45,-.9); z,_=standing(k,0.,L,True); arm(k,(47,-48),(74,-14),(58,30),sd=80); hand(k,[[(59,31),(56,38),(51,44)],[(61,32),(60,41),(56,48)],[(56,30),(51,35),(47,39)]],5); head(z,0,0,1.,0,L); hairfront(z,0,0,HR,.8)
    s=sword(.70); an=128; s=turn(s,an); hx,hy=k.P([(-104,-20)])[0]; n=s.shape[0]; a=math.radians(an); ly=(258-150)*.70; over(k.o,s,hx-n/2-math.sin(a)*ly,hy-n/2-math.cos(a)*ly); arm(k,(-47,-48),(-80,-42),(-100,-22),sd=90); hand(k,[[(-100,-22),(-106,-26),(-109,-20)],[(-99,-18),(-107,-20),(-109,-14)],[(-98,-14),(-105,-14),(-107,-9)],[(-101,-26),(-105,-31),(-110,-28)]],5.4)
    rim(k.o,H('8a70d8'),1,0,.6); rim(k.o,H('d0bcff'),0,1,.5); ovk(o,k)
    if ONLY=='fig': return k.o
    if ONLY is None: a,b=scythe_parts(.62); over(o,turn(a,24),272,86); over(o,turn(b,-24),318,150)
    for x,y,a,b,sd in () if ONLY else ((40,150,30,24,1),(70,196,18,14,2),(24,96,14,12,3),(372,140,32,26,4),(340,96,16,14,5),(384,70,18,16,6),(116,60,12,10,8),(300,40,14,12,9)): r_=rock(a,b,sd); rim(r_,H('c8a8ff'),1,0,.6); over(o,r_,x-a/2,y-b/2)
    motes(o,110,9); return o
def pic_cosmic():
    """second form: he has turned into the sky he studied"""
    w,h=W,H2+12; cx,cy=200,70; Y,X=np.mgrid[0:h,0:w]; d=np.hypot((X-cx),(Y-cy)*1.25); an=np.arctan2((Y-cy)*1.25,X-cx); sp=np.sin(an*2-np.log(d+6)*3.2+AN['p'])*.5+.5; v=sp*np.clip(1.2-d/240.,0,1)*.80+(fbm(h,w,24,5)-.5)*.5+.06; o=cv(w,h); o[...,3]=255; o[...,:3]=ramp_at(NEB,v,bayer(h,w),.9); stars(o,420,6,C('b8a0ff','ffffff','ffffff'),h)
    q=d<66; o[q,:3]=C('05030d')[0]; [ink(o,np.abs(d-r_)<t,c) for r_,t,c in((70,3.4,AUR[2]),(69,1.8,AUR[4]),(76,1.,AUR[1]))]; glow(o,cx,cy,120,(120,70,230),.5,100)
    k=K(w,h,cx,158,.98); L=(0,-1); z,HC=standing(k,1.,L,True); arm(k,(-48,-48),(-86,-38),(-116,-82),sd=90); arm(k,(48,-48),(86,-38),(116,-82),sd=80)
    for sg in(-1,1): hand(k,[[(sg*116,-82),(sg*119,-92),(sg*115,-101)],[(sg*118,-81),(sg*125,-91),(sg*123,-101)],[(sg*120,-79),(sg*130,-87),(sg*131,-97)],[(sg*114,-81),(sg*110,-89),(sg*105,-94)]],4.8)
    a=k.o; m=a[...,3]>0; lum=px.lab(a[...,:3])[...,0]/100.; gd=m&(a[...,0].astype(int)-a[...,2]>18); N=ramp_at(NEB[:5],fbm(h,w,20,8)*.40+lum*1.05-.16,bayer(h,w),.7); a[m,:3]=N[m]; a[gd,:3]=AUR[3]; s=m&(rnd(2).rand(h,w)<.014); a[s,:3]=255; veins_big(k,m,5+int(AN['p']*1.3)%3)
    head(z,0,0,1.,1.,L); hairfront(z,0,0,[lerp(p,q_,.7) for p,q_ in zip(HR,C('140a34','2a1460','4c2a98','7c50d8','c8a4ff'))],1.); rim(k.o,H('d8b8ff'),1,0,.8); rim(k.o,H('d8b8ff'),-1,0,.8); rim(k.o,H('ffffff'),0,1,.6); ovk(o,k)
    if ONLY=='fig': return k.o
    if ONLY=='back': return o
    for sg in(-1,1): x,y=k.P([(sg*119,-116)])[0]; e=np.hypot((X-x),(Y-y)*1.); glow(o,x,y,38,(130,80,240),.9); ink(o,(np.hypot((X-x)/20.,(Y-y)/5.5)<1)&(np.hypot((X-x)/17.,(Y-y)/3.4)>1),AUR[4]); ink(o,e<8,AUR[4]); ink(o,e<6.4,C('05030d')[0])
    for x,y,a_,b_,sd in((36,170,30,24,1),(66,210,18,14,2),(366,176,34,26,4),(332,212,16,14,5),(22,60,18,16,6),(384,64,20,18,7)): r_=rock(a_,b_,sd); rim(r_,AUR[3],1,0,.8); rim(r_,AUR[3],-1,0,.6); over(o,r_,x-a_/2,y-b_/2)
    for a_,b_,y_ in((182,30,176),(150,20,120)):
        for i,t in enumerate(np.arange(0,6.28,.006)): x,y=int(cx+a_*math.cos(t)),int(y_+b_*math.sin(t)); (math.sin(t)>0 or not m[min(h-1,max(0,y)),min(w-1,max(0,x))]) and 0<=y<h and 0<=x<w and (i//30)%5!=4 and box(o,x,y,x+1,y+1,GLD[4 if i%7<2 else 3])
    motes(o,80,4,AUR[2:]); return o
def veins_big(k,m,seed=5):
    r=rnd(seed); o=k.o
    def go(x,y,an,l,wd,lev):
        P=[(x,y)]; a0=an
        for j in range(9):
            an+=(a0-an)*.35+r.uniform(-.6,.6); x+=math.cos(an)*l/9; y+=math.sin(an)*l/9; P.append((x,y))
            if lev<2 and r.rand()<.34 and j>1: go(x,y,an+r.choice([-1,1])*r.uniform(.5,1.),l*.45,wd*.62,lev+1)
        for u,c in((2.6,AUR[1]),(1.5,AUR[3]),(.75,AUR[4])): ink(o,k.ln(P,wd*u,wd*u*.3)&m,c)
    for an,l in((-1.57,40),(math.pi+.25,100),(-.25,100),(2.5,130),(.64,130),(1.8,150),(1.34,150),(2.15,130),(.99,130)): go(math.cos(an)*3,-60+math.sin(an)*3,an,l,1.25,0)
    x,y=k.P([(0,-60)])[0]; e=np.hypot(grid(o)[1]-x,grid(o)[0]-y); ink(o,e<5,AUR[2]); ink(o,e<3.6,AUR[4])
PICS=dict(throne=pic_throne,eyes=pic_eyes,memory=pic_memory,rise=pic_rise,cosmic=pic_cosmic)
if __name__=='__main__':
    for n in(sys.argv[1:] or PICS): o=PICS[n](); Image.fromarray(o[...,:3]).resize((o.shape[1]*3,o.shape[0]*3),0).save(f'/tmp/wd/f_{n}.png'); print(n)
