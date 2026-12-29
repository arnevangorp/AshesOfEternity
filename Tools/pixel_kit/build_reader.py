"""Every movement of The Reader for the game: reader.py taken apart at the joints. python3 build_reader.py [show names step]"""
import sys; WHAT=sys.argv[1:]; sys.argv=sys.argv[:1]
import reader as R, unclaimed_cut as U, boss_pack as BP, numpy as np, math, functools
W,H,OX,GY=290,196,134,182; P0=R.P0; TAU=2*math.pi; sn=lambda t:math.sin(t*TAU); cs=lambda t:math.cos(t*TAU)
UPL=[(60,110),(120,92),(190,96),(238,150),(236,238),(190,256),(170,345),(150,372),(40,372),(40,320),(66,262)]; FOL=[(26,336),(158,336),(166,470),(152,552),(40,552),(26,470)]
UPR=[(402,172),(440,160),(495,170),(548,340),(545,372),(430,372),(414,300)]; FOR=[(424,336),(552,336),(554,470),(536,552),(430,552),(422,470)]
LEL=[(112,540),(256,540),(252,746),(96,746)]; LER=[(328,540),(470,540),(490,746),(328,746)]
TOR=[(206,14),(382,14),(388,128),(450,166),(430,250),(430,345),(446,470),(452,590),(120,590),(140,470),(160,345),(182,250),(214,165),(208,120)]
S0,E0,H0=(140,205),(92,350),(98,498); S1,E1,H1=(448,215),(488,350),(482,498)           # shoulder, elbow, fist in the drawing
to=lambda p:(OX+(p[0]-290)/P0,GY+(p[1]-738)/P0)
rot=lambda v,a:(v[0]*math.cos(a)-v[1]*math.sin(a),v[0]*math.sin(a)+v[1]*math.cos(a))
@functools.lru_cache(1)
def back():
    """the sack with the letters that stick out of it, once"""
    o=np.zeros((H,W,4),np.uint8); C,G=OX,GY; R.sack(o,C-30,G-60,30,40,3); R.sack(o,C+22,G-70,24,32,5); R.sack(o,C-8,G-88,30,24,8); m=o[...,3]>0; o[m,:3]=(o[m,:3]*.74+np.array((40,28,66))*.2).astype(np.uint8); q=np.random.RandomState(6)
    for i in range(30): a=q.uniform(-2.9,-.2); r=q.uniform(.80,1.12); R.letter(o,C-6+math.cos(a)*36*r-6,G-88+math.sin(a)*22*r-2,q.rand()<.7,q.randint(8,12),q.randint(5,8),q.randint(0,2),q.uniform(-.5,.5))
    return o
@functools.lru_cache(1)
def coat():
    o=np.zeros((H,W,4),np.uint8); C,G=OX,GY
    for i,(x,y) in enumerate([(9,-75),(17,-74),(24,-70),(-8,-71),(2,-70),(12,-68),(21,-64),(5,-63),(15,-61),(23,-57)]): R.letter(o,C+x-4,G+y,i%2==0,10,7,(i+1)%2 if i>7 else 0,(-.25,.15,.3,-.1)[i%4])
    for i,(x,y) in enumerate(((-9,-37),(-2,-36),(5,-37),(-6,-31),(2,-30),(-2,-24))): R.letter(o,C+x-3,G+y,i%2==0,9,7,i%2,(.12,-.1,.2)[i%3])
    for x,y in((-17,-44),(11,-44),(-13,-45),(15,-45)): R.letter(o,C+x,G+y,False,6,5,0,.3)
    return o
def over(o,s,dx=0,dy=0):
    dx,dy=int(round(dx)),int(round(dy)); q=np.zeros_like(s); a0,a1,b0,b1=max(0,-dy),min(H,H-dy),max(0,-dx),min(W,W-dx); q[a0+dy:a1+dy,b0+dx:b1+dx]=s[a0:a1,b0:b1]; m=q[...,3]>0; o[m]=q[m]
def bend(o,k,y0):
    """everything above y0 leans, row by row"""
    if abs(k)<.4: return o
    q=np.zeros_like(o)
    for y in range(H): d=int(round(k*max(0,y0-y)/70.)); q[y]=o[y] if d==0 else np.roll(o[y],d,0)
    return q
REST=dict(dy=0.,lean=0.,sx=0.,sy=0.,a0=0.,b0=0.,a1=0.,b1=0.,l0=0.,l1=0.,h=0.,hx=0.,hy=0.,ha=8.,hot=0.,grip=1.,kneel=0.,lost=0.,held=0.)
def arm(o,poly_u,poly_f,S,E,Hh,a,b,dx,dy,mid=None,glow=1.):
    """upper arm turns a around the shoulder, forearm b more around the elbow. Gives back where the fist is"""
    a,b=math.radians(a),math.radians(b); s=to(S); s=(s[0]+dx,s[1]+dy); v=rot(((E[0]-S[0])/P0,(E[1]-S[1])/P0),a); e=(s[0]+v[0],s[1]+v[1]); w=rot(((Hh[0]-E[0])/P0,(Hh[1]-E[1])/P0),a+b); f=(e[0]+w[0],e[1]+w[1]); over_=abs(math.degrees(a+b))>62
    if mid: mid(f)
    if over_: R.body(o,s[0],s[1],P0,poly_u,S,math.degrees(a)); R.body(o,e[0],e[1],P0,poly_f,E,math.degrees(a+b))
    else: R.body(o,e[0],e[1],P0,poly_f,E,math.degrees(a+b)); R.body(o,s[0],s[1],P0,poly_u,S,math.degrees(a))
    return f
def picture(P):
    o=np.zeros((H,W,4),np.uint8); dy=P['dy']+P['kneel']*17; lost=P['lost']; bk=back()
    if lost<1: over(o,bk,P['sx'],dy*.8+P['sy'])
    # legs: lifted one after the other
    for poly,l,x in((LEL,P['l0'],(180,560)),(LER,P['l1'],(398,560))): p=to(x); R.body(o,p[0]+l*.4,p[1]-max(0,l)+min(dy,17)*.9*(P['kneel']>.2)+0,P0,poly,x,-l*.7,dark=.92 if l>0 else 1.)
    if P['kneel']>.2: o[GY+3:]=0
    b=np.zeros((H,W,4),np.uint8); p=to((290,400)); 
    # the far arm (without the stamp), the body, the near arm
    far=lambda:arm(b,UPL,FOL,S0,E0,H0,P['a0'],P['b0'],0,dy); front=P['a0']+P['b0']<-60; front or far(); R.body(b,p[0],p[1]+dy,P0,TOR,(290,400)); over(b,coat(),0,dy)
    if front: f=far(); R.letter(b,f[0]-6,f[1]-15,False,17,13,0,.1)
    def ham(f):
        a=math.radians(P['ha']); d=(math.sin(a),-math.cos(a)); L0,L1=26,74; P['grip']>.5 and R.stamp(b,(f[0]-d[0]*L0,f[1]-d[1]*L0),(f[0]+d[0]*L1,f[1]+d[1]*L1),hot=P['hot']>.5)
    f=arm(b,UPR,FOR,S1,E1,H1,P['a1'],P['b1'],0,dy,ham)
    if P['held']>.5: R.letter(b,f[0]-9,f[1]-13,True,18,12,0,-.12)
    b=bend(b,P['lean'],GY-32+int(dy)); m=b[...,3]>0; o[m]=b[m]
    m=o[...,3]>0; up=m&~np.roll(m,1,0); o[up,:3]=np.clip(o[up,:3]*.72+np.array((255,236,214))*.28,0,255).astype(np.uint8); dn=m&~np.roll(m,-1,0); o[dn,:3]=(o[dn,:3]*.62+np.array((54,38,92))*.38).astype(np.uint8); return o
D=lambda b=None,**k:{**(b or {}),**k}
UP=D(a1=-112.,b1=-38.,ha=-34.,lean=-9.,dy=-1.,sx=-3.,sy=2.,a0=-24.,b0=-20.); UP2=D(UP,a1=-122.,ha=-48.,lean=-13.,sx=-5.); HIT=D(a1=-58.,b1=-18.,ha=112.,lean=20.,dy=5.,sx=7.,sy=-3.,a0=26.,b0=-10.); HIT2=D(HIT,dy=7.,lean=22.,sy=2.)
BL=D(a0=58.,b0=20.,a1=40.,b1=10.,lean=-14.,sx=-16.,sy=-4.,ha=-20.); BL2=D(BL,lean=-18.,sx=-22.,sy=-6.); BR=D(a0=-40.,b0=-30.,a1=-60.,b1=-20.,lean=16.,sx=30.,sy=-8.,ha=40.); BR2=D(BR,sx=22.,lean=9.,sy=2.)
OP=D(a0=96.,b0=30.,a1=-96.,b1=-24.,lean=-6.,sx=-2.,sy=-5.,ha=-70.); RD_=D(a0=-46.,b0=-74.,a1=-10.,b1=-6.,lean=4.,dy=1.,ha=8.)
KN=D(kneel=1.,lean=15.,a0=-26.,b0=-16.,a1=-34.,b1=-20.,grip=0.,sy=6.,sx=-6.)
MOVES=dict(
 stamp=([(0,{}),(.30,D(dy=3.,lean=4.,ha=0.)),(.72,D(UP,hot=1.)),(.98,D(UP2,hot=1.)),(1.10,D(HIT,hot=1.)),(1.32,D(HIT2,hot=1.)),(1.60,D(HIT,hot=0.)),(2.05,{})],dict(hit=1.10)),
 stamp2=([(0,D(HIT,hot=1.)),(.36,D(UP,hot=1.)),(.58,D(UP2,hot=1.)),(.70,D(HIT,hot=1.)),(.92,D(HIT2,hot=1.)),(1.5,{})],dict(hit=.70)),
 bag=([(0,{}),(.42,BL),(.80,BL2),(.96,BR),(1.12,D(BR,sx=34.,sy=-4.)),(1.4,BR2),(1.85,{})],dict(lock=.55,hit=.96)),
 storm_in=([(0,{}),(.28,D(dy=4.,lean=8.,a0=20.,a1=-20.)),(.66,OP)],{}),storm_out=([(0,OP),(.5,{})],{}),
 read_in=([(0,{}),(.5,RD_)],{}),read_out=([(0,RD_),(.45,{})],{}),
 greet=([(0,D(RD_,held=0.,lean=8.,dy=2.)),(1.0,D(RD_,lean=8.,dy=2.5)),(1.35,D(lean=-3.,dy=-1.)),(1.7,D(UP,hot=1.)),(1.95,D(UP2,hot=1.)),(2.07,D(HIT,hot=1.)),(2.35,D(HIT2,hot=1.)),(3.0,{})],dict(look=1.2,slam=2.07)),
 pant_in=([(0,{}),(.25,D(lean=-6.,a0=30.,a1=-30.,sx=-4.,sy=4.)),(.60,KN),(.75,D(KN,dy=2.))],dict(tear=.25)),pant_out=([(0,KN),(.5,D(kneel=.4,lean=6.,grip=1.)),(.85,{})],{}),
 hurt=([(0,D(lean=-8.,dy=2.,a0=14.,a1=-12.)),(.35,{})],{}),
 down=([(0,D(lean=-8.,dy=2.)),(.4,D(kneel=.5,lean=10.,grip=0.)),(.8,D(KN,lean=19.,dy=3.)),(1.1,KN),(3.0,D(KN,dy=1.))],{}))
LOOPS=dict(
 idle=(2.2,26,lambda t:dict(dy=1.1*sn(t)+1.,sy=.8*sn(t-.15),sx=.8*sn(t-.2),a0=2.*sn(t-.1),a1=-1.5*sn(t-.1),b0=-3+1.5*sn(t),ha=8+1.2*sn(t-.1))),
 walk=(1.1,24,lambda t:dict(dy=1.6*abs(sn(t))-.6,l0=max(0.,sn(t))*8.,l1=max(0.,-sn(t))*8.,sx=2.6*sn(t-.1),sy=1.6*abs(sn(t-.08)),lean=2.+2.*sn(t),a0=11.*sn(t),b0=-10+4*sn(t),a1=-7.*sn(t),ha=8+4*sn(t))),
 storm=(.7,14,lambda t:D(OP,a0=96+8*sn(t),a1=-96-8*sn(t+.2),sy=-5+2*sn(t),lean=-6+2*sn(t+.3))),
 read=(1.8,20,lambda t:D(RD_,dy=1+1.*sn(t),b0=-74+3*sn(t),lean=4+1.5*sn(t-.1))),
 pant=(1.3,20,lambda t:D(KN,dy=1.8*sn(t),lean=15+2*sn(t-.1),a0=-26+9*sn(t),a1=-34-8*sn(t+.4))),
 give=(2.4,20,lambda t:D(KN,dy=.8*sn(t),lean=9+1*sn(t),a1=-74+2*sn(t),b1=-12.,held=1.)),
 sitread=(2.8,20,lambda t:D(KN,lean=12+1.5*sn(t),a0=-40.,b0=-60+2*sn(t),a1=-20.,b1=-30.)))
if __name__=='__main__':
    BP.build('reader',picture,MOVES,LOOPS,REST,(W,H),(OX,GY),(120,176),show=(WHAT[1].split(','),int(WHAT[2]),'/tmp/h/s.png') if WHAT[:1]==['show'] else None)
