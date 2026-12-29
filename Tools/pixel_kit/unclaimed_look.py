"""The Unclaimed: everybody who was sent to the land of the dead in a boat, on the night when nobody was there any more to meet them. They grew together. It wears their broken boats as a shell.
Painted big with round shapes (build_films.form), then every point of the sprite takes the colour that is there most: the size and the detail of the big ogres. 1 point = 2 pixels of the game."""
from build_films import form,pm,lm,em,ink,C,H,cv,rnd,fbm,rim; import numpy as np,math; from PIL import Image
S=5; W,HH=176,128; w,h=W*S,HH*S; GY=118
SHD=C('07050f','130d24','20173a','322552','4b3872','6f589c'); ARM=C('0e0a1c','1d1536','312450','4b3a72','6d5898','9580c0'); LIN=C('2c2338','544a66','847890','b6abb8','e0d8dc'); WOD=C('140d1a','2b1d2e','4a3446','6e5460','967c84'); VIO=C('2c0f5c','6a26c4','b064ff','e8c4ff','ffffff'); SKN=C('4a4060','7c7090','aca0b4','d8ccd2')
PALET=np.unique(np.array([np.round(c) for L in(SHD,ARM,LIN,WOD,VIO,SKN) for c in L]).astype(int),axis=0)
def small(o,s=S):
    """every point of the sprite takes the colour it has most of"""
    hh,ww=o.shape[0]//s,o.shape[1]//s; a=o[...,3]>0; idx=np.zeros(a.shape,int); q=o[...,:3][a].astype(int); idx[a]=1+((q[:,None]-PALET[None])**2).sum(2).argmin(1) if len(q)<4e5 else 1+np.concatenate([((z[:,None]-PALET[None])**2).sum(2).argmin(1) for z in np.array_split(q,12)]); n=len(PALET)+1; cnt=np.zeros((hh,ww,n)); wt=np.exp(-((np.arange(s)-(s-1)/2)/(s*.42))**2); wt=np.outer(wt,wt)
    for j in range(s):
        for i in range(s): np.add.at(cnt,(np.repeat(np.arange(hh),ww),np.tile(np.arange(ww),hh),idx[j::s,i::s][:hh,:ww].ravel()),wt[j,i])
    e=cnt[...,0]>cnt.sum(2)*.5; cnt[...,0]=0; k=cnt.argmax(2); out=cv(ww,hh); m=~e&(k>0); out[m,:3]=PALET[k[m]-1]; out[m,3]=255; return out
class Pic:
    def __init__(s): s.o=cv(w,h)
    def q(s,p): return [(x*S,y*S) for x,y in p]
    def f(s,p,c,R=8,b=.5,t=.2,sd=1,l=(-.35,-.9),k=1.7,sm=True): form(s.o,p if isinstance(p,np.ndarray) else pm(w,h,s.q(p),sm),c,R*S,l,k,b,t,sd,.35)
    def ln(s,p,a,b=None,sm=True): return lm(w,h,s.q(p),a*S,None if b is None else b*S,sm)
    def e(s,x,y,a,b): return em(w,h,x*S,y*S,a*S,b*S)
    def q_(s,p): return pm(w,h,s.q(p),False)
    def i(s,m,c): ink(s.o,m,c)
def hand(p,x,y,a,z=1.,c=ARM,curl=.0,sd=1,claw=True):
    """a hand with long fingers, a = where it points"""
    p.f(p.e(x,y,4.6*z,4.*z),c,4*z,.55,.1,sd)
    for i in range(4):
        t=a+(i-1.5)*.38; L=(10,12,11.6,9)[i]*z; k=t+curl; m=(x+math.cos(t)*L*.55,y+math.sin(t)*L*.55); e=(m[0]+math.cos(k)*L*.6,m[1]+math.sin(k)*L*.6); p.f(p.ln([(x+math.cos(t)*2*z,y+math.sin(t)*2*z),m,e],3.7*z,2.3*z),c,2*z,.56,.05,sd+i); claw and p.f(p.ln([m,((m[0]+e[0])/2,(m[1]+e[1])/2),(e[0]+math.cos(k+curl)*3.4*z,e[1]+math.sin(k+curl)*3.4*z)],2.4*z,.7),SKN,1.2*z,.6,.05,2)
    t=a-1.25; p.f(p.ln([(x,y),(x+math.cos(t)*4*z,y+math.sin(t)*4*z),(x+math.cos(t+.7)*7*z,y+math.sin(t+.7)*7*z)],2.8*z,1.*z),c,1.5*z,.55,.05,sd+7)
def limb(p,a,b,c,w0,w1,w2,col,sd=1,wrap=True):
    """a long arm in rags: shoulder, elbow, wrist"""
    p.f(p.ln([a,((a[0]+b[0])/2,(a[1]+b[1])/2-1),b],w0,w1),col,w0*.5,.46,.28,sd); p.f(p.ln([b,((b[0]+c[0])/2,(b[1]+c[1])/2),c],w1,w2),col,w1*.5,.50,.28,sd+1); p.f(p.e(b[0],b[1],w1*.52,w1*.5),col,w1*.45,.56,.15,sd+2)
    r=rnd(sd)
    for q in(.22,.40,.58,.76) if wrap else ():
        x,y=b[0]+(c[0]-b[0])*q,b[1]+(c[1]-b[1])*q; n=math.atan2(c[1]-b[1],c[0]-b[0])+1.35; L=(w1+(w2-w1)*q)*.56; p.f(p.ln([(x-math.cos(n)*L,y-math.sin(n)*L),(x+math.cos(n)*L,y+math.sin(n)*L)],1.9),LIN,1.2,.50,.15,sd+3); 
        if r.rand()<.6: p.f(p.ln([(x+math.cos(n)*L,y+math.sin(n)*L),(x+math.cos(n)*L-2,y+math.sin(n)*L+4),(x+math.cos(n)*L-1+r.randint(-3,3),y+math.sin(n)*L+8+r.randint(0,5))],1.8,.6),LIN,1.,.42,.15,sd+4)
def face(p,x,y,z=1.,a=0.,sd=1,awake=False):
    """somebody who sleeps in it, still wrapped in linen"""
    ca,sa=math.cos(a),math.sin(a); R=lambda u,v:(x+(u*ca-v*sa)*z,y+(u*sa+v*ca)*z); p.f([R(-6,-5),R(-4,-8),R(1,-9),R(5.4,-6),R(6,0),R(4,6),R(0,9),R(-4.4,6),R(-6.4,0)],LIN,4*z,.42,.25,sd); p.f([R(-3.6,-4),R(0,-5.4),R(3.8,-4),R(4,1),R(2.4,5.4),R(0,6.8),R(-2.6,5.4),R(-4,1)],SKN,3.4*z,.54,.06,sd+2)
    for u in(-2.1,2.1): p.i(p.ln([R(u-1.4,-.6),R(u,.4),R(u+1.4,-.6)],.95*z),LIN[0]) if not awake else (p.i(p.e(*R(u,-.4),1.5*z,1.3*z),SHD[0]),p.i(p.e(*R(u,-.4),.8*z,.7*z),VIO[3]))
    p.i(p.ln([R(-1.2,4.),R(0,3.7),R(1.3,4.)],.8*z) if not awake else p.e(*R(0,4),1.2*z,1.7*z),LIN[0]); p.i(p.ln([R(0,.4),R(-.4,2.2)],.7*z),LIN[1]); p.f(p.ln([R(-6,-4),R(0,-5.6),R(6,-3)],1.7*z),LIN,1.2*z,.60,.1,sd+3)
def boat(p,pts_out,pts_in,sd=1,gone=()):
    """a broken hull, seen from below: planks along it, ribs that stick out"""
    p.f(list(pts_out)+list(pts_in)[::-1],WOD[:3],5,.22,.2,sd+90,sm=False); n=len(pts_out); A=np.array(pts_out,float); B=np.array(pts_in,float); L=5
    for j in range(L):
        a=A+(B-A)*j/L; b=A+(B-A)*(j+1.02)/L; r=rnd(sd+j)
        for k in range(n-1):
            if (j,k) in gone: continue
            q=[a[k],a[k+1],b[k+1],b[k]]; p.f([tuple(v) for v in q],WOD,3.4,.62-j*.075+r.uniform(-.05,.05),.22,sd+j*7+k,(-.2,-1),1.5,False)
        p.i(p.ln([tuple(v) for v in b],.7),WOD[0]); p.i(p.ln([tuple(v+(0,.9)) for v in a],.5),WOD[3 if j<3 else 2])
    p.f(p.ln([tuple(v) for v in A],3.2),WOD,1.6,.60,.2,sd+50); [p.i(p.e(*(A[k]*(1-t)+B[k]*t),.6,.6),WOD[0]) for k in range(1,n-1) for t in(.1,.3,.5,.7,.9)]
def lantern(p,x,y,lit=1.):
    p.i(p.ln([(x,y-7),(x+.4,y)],.8),WOD[2]); p.f([(x-3.4,y),(x+3.6,y),(x+3,y+8),(x-2.8,y+8)],VIO,3,.55,.05,3,k=1.,sm=False); p.i(p.e(x,y+4.4,1.7,2.4),VIO[4]); [p.f([(x-4,y+d),(x+4.2,y+d),(x+4.2,y+d+1.6),(x-4,y+d+1.6)],WOD,2,.5,.1,2,sm=False) for d in(-1,7.6)]; [p.i(p.ln([(x+u,y),(x+u*.9,y+8)],.7),WOD[1]) for u in(-3.4,0.1,3.4)]
REST=dict(near=((92,58),(124,76),(130,106)),far=((108,52),(142,62),(152,100)),na=1.45,fa=1.5,curl=.25,head=(116,56),mouth=0.,small=0.,sink=0.,awake=False,lamp=0)
def picture(P=None,**k):
    P={**REST,**(P or {}),**k}; p=Pic(); r=rnd(3); t=P['small']; hx,hy=P['head']
    # what drips from it and stays on the ground
    for i in range(13): x=16+i*11; p.f(p.e(x,GY-1+(i%3),9+(i%4)*2,3.4),SHD,3,.30,.3,i)
    # the arm on the far side, darker
    fr,el,ha=P['far']; limb(p,fr,el,ha,15,11,8,SHD,11); hand(p,ha[0],ha[1],P['fa'],1.05,SHD,P['curl'],21)
    # legs
    for x,b,sd in((88,.36,31),(54,.44,32)): p.f([(x-9,78),(x+9,76),(x+13,96),(x+9,110),(x+15,GY),(x-12,GY),(x-9,108),(x-13,94)],SHD,9,b,.4,sd); [p.f(p.ln([(x-8+u*5,GY-4),(x-9+u*6,GY+1)],3.4,2),SHD,1.6,.6,.1,u) for u in range(5)]; [p.f(p.ln([(x-10+u*1.5,86+u*7),(x+10-u,83+u*7)],2.2),LIN,1.3,.34,.2,sd+u) for u in range(3)]
    # the body: many, grown together
    p.f([(24,72),(28,46),(44,30),(72,24),(100,28),(118,42),(120,62),(108,82),(84,96),(52,98),(32,90)],SHD,26,.44,.55,41)
    for i,q in enumerate(([(30,60),(46,72),(52,92)],[(40,48),(60,62),(70,90)],[(58,40),(80,58),(90,88)],[(84,38),(100,56),(104,80)],[(104,42),(114,56),(112,74)])): p.f(p.ln(q,9,5),SHD,5,.56,.45,43+i)
    # shoulders and backs of single people that can still be seen
    for x,y,a,b,sd in((44,80,10,8,1),(98,70,11,10,2),(70,52,12,9,3),(36,60,8,9,4),(80,86,11,7,5)): p.f(p.e(x,y,a,b),SHD,7,.60,.35,60+sd)
    # arms that still reach out
    for i,(x,y,a,L,z) in enumerate(((60,92,1.9,15,.62),(76,94,1.45,14,.58),(38,84,2.5,17,.62),(96,86,1.1,16,.60),(28,66,2.9,15,.56),(50,60,2.2,11,.52))):
        a+=math.sin(i*2+t)*.18; m=(x+math.cos(a)*L*.55+1.5,y+math.sin(a)*L*.55); e=(x+math.cos(a+.25)*L,y+math.sin(a+.25)*L); p.f(p.ln([(x,y),m,e],4.8,3.),ARM,2.4,.52,.2,70+i); hand(p,e[0],e[1],a+.2,z,ARM,.15,80+i,False)
    for i,(x,y,z,a) in enumerate(((66,66,1.10,-.15),(88,60,1.0,.22),(48,72,.95,-.4),(82,79,.92,.1),(60,84,.80,.3),(102,76,.84,-.2))): face(p,x,y,z,a,90+i*5,P['awake'])
    # shrouds that hang from under the boat
    for i,(x,y,L,b) in enumerate(((24,62,34,-6),(34,50,30,-4),(50,40,18,2),(78,32,16,2),(94,32,22,3),(18,70,30,-7))): u=math.sin(i*1.7+t)*3; p.f([(x-4,y),(x+4.4,y-1),(x+5+b*.5+u*.4,y+L*.55),(x+3+b+u,y+L),(x+1+b+u,y+L-5),(x-1+b+u,y+L+2),(x-3+b*.7+u*.6,y+L*.6)],LIN,4,.42,.3,110+i); p.i(p.ln([(x,y+3),(x+b*.4+u*.4,y+L*.5),(x+b*.8+u,y+L*.8)],.8),LIN[1])
    # the boat on its back
    boat(p,[(8,86),(10,62),(20,40),(38,23),(62,13),(88,11),(110,13),(126,6),(136,-6+8)],[(26,84),(30,66),(38,50),(52,38),(70,31),(90,29),(108,29),(124,18),(140,4)],5,gone=((3,1),(4,1),(4,2),(3,4),(4,4),(2,5),(3,5),(4,6),(3,0),(4,0)))
    for i,(x,y,a,L) in enumerate(((44,34,2.0,12),(60,28,1.75,10),(80,26,1.55,9),(30,52,2.4,12))): p.f(p.ln([(x,y),(x+math.cos(a)*L*.5+1,y+math.sin(a)*L*.5),(x+math.cos(a+.3)*L,y+math.sin(a+.3)*L)],3,1.4),WOD,1.8,.62,.2,130+i)
    # an oar, and the splinters of a second boat
    p.f(p.ln([(52,30),(30,12),(14,0)],3.,2.4),WOD,1.6,.58,.12,26); p.f([(18,8),(10,2),(3,-7),(8,-10),(16,-4),(22,4)],WOD,3,.58,.2,27); [p.f([(x-3,y),(x+a-1.4,y-L),(x+a+1.6,y-L+2),(x+3.4,y)],WOD,2,.5,.2,28+k,sm=False) for k,(x,y,a,L) in enumerate(((26,40,-7,16),(33,31,-5,13),(74,16,-3,9)))]
    p.f(p.ln([(134,3),(142,3),(147,9),(146,14)],3.2,1.6),WOD,2,.6,.1,140); lantern(p,146,20+P['lamp'])
    # its head: a hood of linen, and nobody in it
    d=P['mouth']; p.f([(hx-15,hy+4),(hx-14,hy-10),(hx-4,hy-18),(hx+9,hy-16),(hx+17,hy-5),(hx+17,hy+7+d*3),(hx+10,hy+17+d*8),(hx-2,hy+17+d*7),(hx-13,hy+13)],LIN,10,.44,.35,150); p.f([(hx-3,hy-9),(hx+7,hy-11),(hx+14,hy-3),(hx+14.5,hy+6+d*4),(hx+8,hy+14+d*8),(hx,hy+13+d*7),(hx-5,hy+4)],SHD,9,.10,.1,151,k=.6)
    for i,q in enumerate(([(hx-14,hy-6),(hx-4,hy-13),(hx+9,hy-14)],[(hx-14,hy+3),(hx-8,hy+1),(hx-4,hy-6)],[(hx-13,hy+11),(hx-6,hy+9),(hx-3,hy+13+d*6)])): p.f(p.ln(q,2.6),LIN,1.6,.60,.12,152+i); p.i(p.ln([(x,y+1.5) for x,y in q],.7),LIN[0])
    for u,z in((2.6,1.),(11.2,.86)): p.i(p.e(hx+u,hy-1.6,4.*z,2.9*z),VIO[0]); p.i(p.q_([(hx+u-3.2*z,hy-3.4*z-.4),(hx+u+2.9*z,hy-2.*z-.6),(hx+u+2.*z,hy+.6*z),(hx+u-1.4*z,hy+.4*z)] if u<5 else [(hx+u-2.9*z,hy-2.*z-.6),(hx+u+3.2*z,hy-3.4*z-.4),(hx+u+1.4*z,hy+.4*z),(hx+u-2.*z,hy+.6*z)]),VIO[2]); p.i(p.e(hx+u,hy-1.3,1.5*z,1.*z),VIO[4])
    if d>0:
        m=pm(w,h,p.q([(hx,hy+5),(hx+7,hy+4),(hx+13,hy+5),(hx+10,hy+10+d*8),(hx+3,hy+10+d*8)])); p.f(m,[SHD[0],VIO[0],VIO[0],VIO[1]],6,.30,.2,160,k=.8); p.f(p.e(hx+6.5,hy+8+d*6,3.2,1.+3*d),VIO[:3],3,.55,.1,161); [p.f([(hx+x-1,hy+4),(hx+x+1.4,hy+4),(hx+x+.2,hy+8+d*2)],LIN,1.,.7,.05,4,sm=False) for x in(2,5.4,8.8,11.4)]; [p.f([(hx+x-1,hy+11+d*8),(hx+x+1.4,hy+11+d*8),(hx+x+.2,hy+7+d*7)],LIN,1.,.6,.05,4,sm=False) for x in(3.6,7,10)]
    for i,(x,L) in enumerate(((-13,20),(-8,15),(-3,11))): p.f(p.ln([(hx+x,hy+10),(hx+x-1,hy+10+L*.6),(hx+x-3+math.sin(t+i)*2,hy+10+L)],3.4,.9),LIN,1.8,.44,.2,170+i)
    # the arm on this side
    fr,el,ha=P['near']; p.f(p.e(fr[0],fr[1]-1,11,10),ARM,9,.52,.35,180); limb(p,fr,el,ha,17,12.5,8.6,ARM,185); hand(p,ha[0],ha[1],P['na'],1.18,ARM,P['curl'],195); [p.f(p.ln(q,2.8),LIN,1.6,.55,.15,200+i) for i,q in enumerate(([(fr[0]-9,fr[1]-6),(fr[0]+1,fr[1]+1),(fr[0]+10,fr[1]-1)],[(fr[0]-8,fr[1]+1),(fr[0]+1,fr[1]+7),(fr[0]+9,fr[1]+5)]))]
    o=small(p.o)
    if P['sink']: k=int(P['sink']); o=np.roll(o,k,0); o[:k]=0; o[GY+1:]=0
    return o
POSES=dict(rest={},slam=dict(near=((94,50),(116,26),(136,8)),far=((110,46),(138,30),(156,14)),na=-.5,fa=-.6,curl=.5,mouth=1.,head=(116,54)),grab=dict(near=((94,60),(128,72),(156,74)),far=((110,54),(144,58),(164,62)),na=.1,fa=0.,curl=.35,mouth=.6),cry=dict(near=((92,62),(112,88),(100,108)),far=((108,58),(134,82),(140,106)),head=(116,48),mouth=1.2,awake=True,na=2.0),sink=dict(sink=46,near=((92,58),(124,60),(134,50)),na=-.6))
if __name__=='__main__':
    L=[picture(POSES[k]) for k in('rest','slam','cry')]; W_=Image.new('RGB',(3*W*4,HH*4+10),(56,60,92)); 
    for i,o in enumerate(L): im=Image.fromarray(o).resize((W*4,HH*4),0); W_.paste(im,(i*W*4,5),im)
    W_.save('/tmp/k4/unc.png')
