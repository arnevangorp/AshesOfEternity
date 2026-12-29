"""The Cloak of Death: what Azrael leaves behind (ConceptArt/Cloak_of_death.png, choice A of Docs/designs/cloak_of_death). A pointed hood with nobody in it, cloth in folds over the
shoulders, a robe to the ground, and one long torn cape that the wind carries away and that never hangs still. Drawn large with a few tones and brought back to the pixels of the game.
Where he stands, bends and holds his hands comes from the pictures of the traveler, so every weapon fits. The pictures are wider than his (160x80), because of the cape.
python3 build_blackcloak.py     writes player_blackcloak: player.png, free.png (without arms), both _frames.tres and player.json"""
import os,re,json,math,numpy as np,cv2
from PIL import Image
from multiprocessing import Pool
G=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','characters')); SRC,DST=f'{G}/player',f'{G}/player_blackcloak'
S=8; W,H=160,80; FX,FY=80,76; F0=64; K_=.95
hx_=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4)); PAL=[(0,0,0)]+[hx_(c) for c in('07070b','0e0f16','181a24','252834','363b4b','505869','77819a','a7b1c6','4b5266','7c869c','2c303e')]; GLV=9
def curve(p,n=7,closed=True):
    p=[np.array(q,float) for q in p]; o=[]; m=len(p)
    for i in range(m if closed else m-1):
        a,b,c,d=(p[(i-1)%m],p[i],p[(i+1)%m],p[(i+2)%m]) if closed else (p[max(0,i-1)],p[i],p[i+1],p[min(m-1,i+2)])
        for k in range(n): t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o if closed else o+[p[-1]]
class Pic:
    """Draws in the measures of the design: he stands at y 66, the point of the hood is at 2.6, x goes from his middle and the wind blows to -x. Body gives the place on the picture."""
    def __init__(s,b,m): s.o=np.zeros((H*S,W*S),np.uint8); s.b=b; s.m=m
    def at(s,x,y):
        b=s.b; yt=b['top']-4.; yn=yt+24.4*K_
        if y<27: Y=yt+(y-2.6)*K_
        else: Y=yn+(y-27)/39.*(62.-yn)
        hip=45.; X=np.interp(Y,[yn,max(yn+4,hip),max(yn+8,62)],[b['hx'],b['hip'],b['foot']]); return X+s.m*x*K_,Y
    def P(s,p,raw=False): return np.round(np.array([((x-32+FX)*S,(y-62+FY)*S) for x,y in((q if raw else s.at(*q)) for q in p)])*16).astype(np.int32)
    def put(s,m,t,clip): m=m>0; m=m if clip is None else m&clip; s.o[m]=t; return m
    def shape(s,p,t,smooth=True,clip=None): m=np.zeros_like(s.o); cv2.fillPoly(m,[s.P(curve(p) if smooth else p)],1,8,4); return s.put(m,t,clip)
    def line(s,p,w0,w1,t,clip=None,raw=False):
        q=s.P(curve(p,7,False),raw)/16./S; n=len(q); m=np.zeros_like(s.o)
        for i in range(n-1):
            a,b=q[i],q[i+1]; d=b-a; l=np.hypot(*d)+1e-6; u=np.array((-d[1],d[0]))/l; wa,wb=(w0+(w1-w0)*i/(n-1))/2,(w0+(w1-w0)*(i+1)/(n-1))/2; cv2.fillPoly(m,[np.round(np.array([a-u*wa,a+u*wa,b+u*wb,b-u*wb])*S*16).astype(np.int32)],1,8,4)
            if w0>3: cv2.circle(m,tuple(np.round(b*S).astype(int)),int(wb*S),1,-1)
        return s.put(m,t,clip)
    def small(s):
        q=s.o.reshape(H,S,W,S).transpose(0,2,1,3).reshape(H*W,-1); acc=np.zeros((H*W,len(PAL)),np.float32)
        for k in np.unique(s.o): acc[:,k]=(q==k).sum(1)*(1.12 if k in(6,7,8) else 1.)
        b=acc.argmax(1); on=(q>0).sum(1)>=S*S*.45; acc[:,0]=0; b=np.where(on,acc.argmax(1),0).reshape(H,W); n=np.zeros((H,W),int); q=np.pad(b>0,1).astype(int); n=q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:]; b[n==0]=0; on=b>0; q=np.pad(on,1); lit=on&(~q[:-2,1:-1]|~q[1:-1,:-2]); rest=on&(~q[2:,1:-1]|~q[1:-1,2:])&~lit; b=np.where(lit&(b<GLV),np.clip(b+2,6,7),np.where(rest&(b<GLV),np.maximum(b,5),b)); o=np.zeros((H,W,4),np.uint8); o[...,:3]=np.array(PAL,np.uint8)[b]; o[...,3]=(b>0)*255; return o
mix=lambda A,B,k:[(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k) for a,b in zip(A,B)]
# the edge on top and the torn edge below: hanging in the evening wind, flat behind him when he runs, on the ground when he is down
TOP=dict(calm=[(-6,21),(-13,31),(-20,42),(-31,50),(-44,51),(-55,45),(-63,35)],run=[(-5,21),(-15,25.5),(-26,28),(-38,31),(-50,31),(-61,26),(-70,20)],low=[(-6,24),(-12,38),(-19,51),(-29,59),(-40,61),(-49,61),(-57,59)])
LOW=dict(calm=[(-61,43),(-65,45),(-58,51),(-60,56),(-50,57),(-49,62),(-41,60),(-36,65),(-29,62),(-20,66),(-10,64),(-2,60)],run=[(-67,28),(-72,31),(-63,35),(-66,41),(-54,40),(-54,47),(-45,44),(-41,51),(-32,49),(-23,57),(-13,56),(-3,56)],low=[(-60,63),(-62,65),(-55,65),(-52,66.4),(-46,65),(-43,66.6),(-37,65),(-32,66.6),(-26,65),(-18,66.6),(-10,65),(-2,63)])
WG=dict(calm=[(-6,20),(-15,28),(-25,35),(-38,38),(-31,40),(-41,44),(-30,44),(-35,50),(-23,47),(-22,53),(-13,47),(-4,44)],run=[(-5,20),(-16,23),(-28,24),(-43,23),(-35,26.5),(-47,30),(-34,31),(-40,37),(-26,36),(-24,42),(-14,39),(-4,40)],low=[(-6,22),(-11,31),(-17,41),(-26,50),(-20,49),(-25,56),(-18,54),(-20,60),(-13,55),(-12,61),(-8,54),(-4,48)])
def cape(p,pose,k,ph,amp):
    def wav(q): 
        x,y=q; r=min(1.,abs(x)/34.); return x+math.cos(ph+x*.085)*.9*amp*r,min(y+math.sin(ph+x*.085)*2.5*amp*r,66.4)
    T,L,G_=[[wav(q) for q in mix(D['calm'],D[pose],k)] for D in(TOP,LOW,WG)]
    lo=lambda f,i,g=0.:(T[i][0]*(1-f)+ (np.interp(-T[i][0],[-z[0] for z in L[::-1]],[z[0] for z in L[::-1]]))*f, T[i][1]*(1-f)+np.interp(-T[i][0],[-z[0] for z in L[::-1]],[z[1] for z in L[::-1]])*f+g)
    m=p.shape(curve(T,7,False)+[np.array(q) for q in L]+[np.array((2,30))],2,False); p.shape([(x,y+1) for x,y in T[:-1]]+[lo(.45,i) for i in(5,4,3,2,1)]+[(-7,38)],3,True,m)
    p.line([(-7,27)]+[lo(.36,i) for i in(1,2,3,4,5)],2.4,1.,1,m); p.line([(-6.5,32)]+[lo(.62,i) for i in(1,2,3,4)],1.6,.8,4,m); p.line([(-5,36)]+[lo(.82,i) for i in(1,2,3)],2.2,1.,1,m); p.line([(-3,42),lo(.95,1),lo(.95,2)],1.4,.8,4,m); p.line([(x,y+.6) for x,y in T],1.5,1.,6,m); return T,L,G_
def shred(p,G_):
    m=p.shape(G_,3,False); a,b,c=G_[1],G_[2],G_[3]; p.line([(-8,G_[0][1]+5),(a[0]-3,a[1]+6),(b[0]-5,b[1]+5)],1.6,.8,1,m); p.line([(-7,G_[0][1]+9),(a[0]+1,a[1]+11),(b[0]+1,b[1]+10)],1.4,.8,4,m); p.line([(x,y+.5) for x,y in(G_[0],a,b,c)],1.3,.9,7,m)
def robe(p,side,lift,sway):
    b=p.b; m_=p.m; fl,fr=sorted((m_*(b['f0']-b['foot'])/K_,m_*(b['f1']-b['foot'])/K_)); a,c=min(-8.4 if side else -11.6,fl-3.4),max(8.4 if side else 11.8,fr+3.4); u=0. if side else 1.; g=66.-lift; s=sway
    m=p.shape([(-5-u,20),(5+u,20),(6.4+2.2*u,34),(6.8+2.6*u,48),(c-.6,g-4),(c,g),(c*.6,g-1.4),(c*.36,g+.4),(0,g-1),(a*.4,g+.6),(a*.7,g-1.2),(a,g),(a*.92,g-6),(-6.6-2*u,46),(-5.8-1.8*u,34)],2,False)
    for q,t,w0,w1 in(((-5.4,-6.,a*.70),4,1.5,1.7),((-2.2,-2.4,a*.30),1,1.4,1.7),((.8,1.,c*.09),3,1.8,2.2),((3.6,4.2,c*.46),1,1.4,1.7),((5.4+.6*u,5.8+1.2*u,c*.78),3,1.1,1.4)):
        e=.78+.22*u; p.line([(q[0]*e,36),(q[1]*e+s*.4,50),(q[2]+s,g+1)],w0,w1,t,m)
    p.line([(-5.8-1.8*u,34),(-6.8-2*u,48),(a*.95,g-1)],1.1,1.1,5,m)
def arm(p,sx,hand,view):
    """from under the folds to the handle, the elbow hangs out"""
    a=np.array(p.at(8.2*sx if view!='side' else -.5,25.5)); a=np.array((a[0],a[1]))
    if view!='side' and p.m<0: a=np.array(p.at(-8.2*sx,25.5))
    h=np.array((32+hand[0],62+hand[1])); d=h-a; l=np.hypot(*d); part=max(10.2,l/2+.05); bend=math.sqrt(max(0,part*part-l*l/4)); n=np.array((-d[1],d[0]))/max(.1,l); out=sx if view!='side' else -p.m*(1 if h[1]>a[1]-4 else -1); n=n if n[0]*out>0 else -n; n=-n if h[1]<a[1]+6 and n[1]<0 else n; e=a+d/2+n*bend*.8; u=(h-e)/max(.1,np.hypot(*(h-e))); w=e+(h-e)*.5
    p.line([a,e],7.,6.2,11,None,True); m=p.line([a,e],6.,5.4,2,None,True); p.line([a+(-1.8,0),e+(-1.6,0)],1.3,1.1,5,m,True); m=p.line([e,w],6.4,6.2,3,None,True); p.line([e+(-1.2,-1.4),w+(-1.2,-1.6)],1.3,1.1,5,m,True); p.line([w-(w-e)/max(.1,np.hypot(*(w-e)))*.6,w],5.6,5.6,1,m,True); p.line([w,h-u*2.],4.6,3.8,GLV,None,True); p.line([w+(-1.1,-.4),h-u*2.+(-.9,-.4)],1.2,1.,GLV+1,None,True); p.line([h-u*2.2,h+u*1.8],4.,3.6,GLV,None,True); p.line([h-u*2.+(-.8,-.6),h+u*1.4+(-.8,-.6)],1.2,1.1,GLV+1,None,True)
def wrap(p,side,back):
    if side:
        m=p.shape([(-4,18),(-9,21.6),(-10.8,27.6),(-8.6,32.6),(-3,35.4),(3,36.4),(8.4,33),(9.4,26.6),(7,21),(4,18)],3); L=(([(-9,24),(-3,28.6),(3,30.6),(9,28.6)],1,1.5,1.2),([(-9.8,28),(-4,32),(2,34),(8,32)],1,1.4,1.),([(-8.6,22.6),(-2,27),(4,28.6),(9,27)],5,1.2,1.),([(-10,26.6),(-4,30.6),(2,32.6),(8,31)],4,1.1,1.)); E=[(-10.4,28),(-8.4,32.4),(-3,35.2),(3,36.2),(8.4,32.8)]; R=[(-5,18.8),(-9,22),(-10.6,27.6)]
    else:
        m=p.shape([(-5,18),(-10,20.4),(-13.2,26),(-13.6,31),(-9,33.6),(-3,35),(3,37.6),(8.6,35),(13.4,30.6),(13,25),(10,20.4),(5,18)],3); E=[(-13,31.2),(-9,33.4),(-3,34.8),(3,37.2),(8.6,34.8),(13,30.8)]; R=[(-6,18.8),(-10,20.8),(-13,26),(-13.2,31)]
        L=(([(-11,23),(-4,28),(4,31),(12,30)],1,1.5,1.2),([(-12.4,27),(-5,31.6),(3,34.6),(9,33.4)],1,1.4,1.),([(-10.6,21.6),(-3,26.2),(5,28.8),(12.6,27.4)],5,1.2,1.),([(-12.8,25.6),(-5,30),(3,33),(10,32)],4,1.1,1.),([(8,21),(4,25),(-3,27)],2,2.2,1.4))
    for q,t,a,c in L: p.line(q,a,c,t,m)
    p.line(R,1.1,1.1,6,m); p.line(E,1.1,1.1,1,m)
def hood(p,view):
    if view=='side':
        m=p.shape([(-3.8,1.8),(-.6,3.2),(3.6,6.2),(6.8,10.4),(7.9,15),(7.2,20),(5.4,24),(2.8,27),(-4,27),(-8,22.4),(-8.9,16.6),(-7.6,10.6),(-5.2,5.6)],3); p.shape([(-9,18),(-3,17),(1,22),(2,27),(-4,27),(-8.4,22.6)],2,True,m); p.line([(-3.6,2.2),(-5.1,6),(-7.4,11),(-8.6,16.6),(-7.8,22)],1.3,1.2,6,m); p.line([(-2.6,5),(-4.6,10),(-6,16),(-5,22)],1.2,1.,4,m)
        i=p.shape([(4.2,8.4),(6.8,12.4),(7.2,17.6),(5.4,22.4),(3,24.6),(.8,22.4),(-.4,17.4),(.4,12.4),(2.2,9.4)],1); p.line([(4,7.8),(1.6,9.2),(-.4,12.6),(-1.2,17.6),(.2,22.8),(2.6,25)],1.1,1.,5,m&~i); return
    m=p.shape([(.6,2.6),(3.6,5),(6.8,9.4),(8.4,15),(8.8,20),(6.4,24.4),(2.6,27),(-2,27),(-6.2,24.6),(-8.8,20),(-8.4,14.6),(-6.6,9),(-3,4.8)],3); p.shape([(2,4),(5.8,9),(7.8,15),(8,20),(5.6,24.4),(4.6,18),(4,11)],2,True,m); p.line([(.4,3),(-3.2,5.4),(-6.6,9.6),(-8.2,15),(-8.2,20),(-5.8,24)],1.3,1.2,6,m)
    if view=='up': p.line([(.6,4),(1.6,10),(1.4,18),(-.4,26)],1.5,1.6,1,m); p.line([(-.6,6),(-.8,13),(-2.6,24)],1.2,1.,4,m); p.line([(-3.4,8),(-5,15),(-5.4,22)],1.3,1.1,2,m); return
    p.line([(-1,4.4),(-4.6,9.6),(-6,15),(-6,20)],1.2,1.,4,m); i=p.shape([(.2,8.2),(3.2,11),(4.9,15.6),(4.8,20.4),(2.6,24.6),(0,25.6),(-2.8,24.4),(-4.9,20.4),(-4.9,15.4),(-3,11)],1); p.line([(.2,7.6),(-3.2,10.8),(-5.3,15.4),(-5.3,20.4),(-3,24.8)],1.1,1.,5,m&~i); p.line([(.4,7.6),(3.6,10.8),(5.2,15.6),(5.2,20.4),(2.8,25)],1.,1.,4,m&~i)
def back(p,T,L,lift,sway):
    """from behind the cape lies over his whole back and turns away with the wind"""
    g=66.-lift; s=sway; m=p.shape([(-9,21),(9,21),(12.4,34),(12,48),(15+s,60),(16.4+s,g-2),(11,g-4),(9,g),(4,g-3),(0,g),(-7,g-2),(-13,g-1),(-16,50),(-12,34)],2,False)
    for q,t,a,b in(([(6,30),(4,44),(-3,57),(-12,64)],1,2.2,1.2),([(9,32),(9,46),(6,58),(2,65)],4,1.5,1.2),([(1,30),(-3,42),(-11,52),(-22,58)],3,2.6,1.2),([(-3,30),(-8,41),(-17,49),(-28,53)],1,2.,1.),([(11,33),(12,48),(13+s,62)],1,1.4,1.2),([(-6,31),(-12,41),(-20,47)],4,1.4,.9)): p.line(q,a,b,t,p.o>0)
def body(a):
    """where he is on the picture of the traveler: top of the head, middle of the head, hips and feet"""
    on=a[...,3]>0; ys=np.where(on.any(1))[0]; top=ys[0]; mid=lambda y0,y1:np.where(on[y0:y1].any(0))[0]; h=np.where(on[top:top+14])[1]; f=mid(54,62); b=mid(44,49); return dict(top=float(top),hx=(h.min()+h.max()+1)/2,hip=(b.min()+b.max()+1)/2,f0=float(f.min()),f1=float(f.max()+1),foot=(f.min()+f.max()+1)/2)
def draw(job):
    n,f,cnt,a,an,arms=job; mv,v=n.rsplit('_',1); side=v in('right','left'); view='side' if side else v; m=-1 if v=='left' else 1; b=body(a); p=Pic(b,m); T=2*math.pi
    loop=mv in('idle','walk','run'); ph=.4-T*f/cnt if loop else .4-f*1.15; pose,k,amp,lift=dict(idle=('run',0.,1.,0.),walk=('run',.34,1.2,1.4),run=('run',1.,1.3,4.6),attack=('run',(.25,.6,.75,.35)[f%4],1.2,.6),heavy=('run',(.1,.15,.45,.8,.6,.3)[f%6],1.2,1.),light=('run',(.1,.2,.5,.7,.5,.25)[f%6],1.2,.6),cast=('run',(.2,.7,.6)[f%3],1.4,.4),hurt=('run',.8,1.3,.8),down=('low',(.35,.7,.95,1.)[f%4],(.8,.6,.3,.2)[f%4],0.))[mv]
    if not side and mv=='run': k=.72
    sway=math.sin(ph)*(.5 if mv=='idle' else 1.3 if mv in('walk','run') else .6); TT,LL,GG=cape(p,pose,k,ph,amp)
    if mv in('walk','run','heavy','light','hurt'):                          # his boots under the hem
        c=np.array([PAL[2],PAL[4]]); on=(a[...,3]>0); on[:50]=False; lum=(a[...,:3].astype(float)*[.3,.59,.11]).sum(-1); big=np.zeros((H,W),np.uint8); big[FY-62:FY+2,FX-32:FX+32]=np.where(on,np.where(lum>95,4,2),0); q=np.kron(big,np.ones((S,S),np.uint8)); p.o=np.where(q>0,q,p.o)
    hands=[(sx,an[key]) for key,sx in(('L',-1),('R',1),('N',1)) if key in an] if arms else []; high=lambda h:h[1]<-30
    if view=='down': p.shape([(4,22),(12,30),(14,46),(17+sway,60-lift*.5),(13,58-lift*.5),(14+sway,65-lift),(9,62-lift),(6,65-lift)],2,False); p.line([(11.6,30),(13.6,46),(16+sway,58-lift*.5)],1.,1.,4)
    if view!='up': shred(p,GG)
    robe(p,side,lift,sway)
    if view=='up':
        for sx,h in hands: high(h) or arm(p,sx,h,view)
        back(p,TT,LL,lift,sway); shred(p,GG); wrap(p,side,True); hood(p,view)
        for sx,h in hands: high(h) and arm(p,sx,h,view)
    else:
        for sx,h in hands: high(h) or arm(p,sx,h,view)
        wrap(p,side,False); hood(p,view)
        for sx,h in hands: high(h) and arm(p,sx,h,view)
    return p.small()
if __name__=='__main__':
    j=json.load(open(f'{SRC}/player.json')); N=j['anchors']; cols=max(len(v) for v in N.values()); os.makedirs(DST,exist_ok=True)
    for sheet in('player','free'):
        a=np.array(Image.open(f'{SRC}/{sheet}.png').convert('RGBA')); arms_a=np.array(Image.open(f'{SRC}/free.png').convert('RGBA')); jobs=[(n,f,len(N[n]),arms_a[r*F0:r*F0+F0,f*F0:f*F0+F0],N[n][f],sheet=='player') for r,n in enumerate(N) for f in range(len(N[n]))]
        with Pool(2) as pool: R=pool.map(draw,jobs,8)
        o=np.zeros((len(N)*H,a.shape[1]//F0*W,4),np.uint8); rows=list(N)
        for q,z in zip(jobs,R): r=rows.index(q[0]); o[r*H:r*H+H,q[1]*W:q[1]*W+W]=z
        Image.fromarray(o).save(f'{DST}/{sheet}.png'); t=open(f'{SRC}/{sheet}_frames.tres').read().replace('characters/player/','characters/player_blackcloak/')
        t=re.sub(r'Rect2\((\d+), (\d+), 64, 64\)',lambda q:f'Rect2({int(q[1])//F0*W}, {int(q[2])//F0*H}, {W}, {H})',t); open(f'{DST}/{sheet}_frames.tres','w').write(t)
    json.dump(dict(j,frame=[W,H],foot=[FX,FY]),open(f'{DST}/player.json','w'),separators=(',',':'))
