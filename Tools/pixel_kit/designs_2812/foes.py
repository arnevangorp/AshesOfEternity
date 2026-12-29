"""Volcano: the enemies that are in the owner's two maps but not on his enemy sheet, and the run of the small ones. Uses the painter of designs_2612 (en2.Fig)."""
import sys,math,pickle; sys.path.insert(0,'/tmp/hold'); from np1 import *
import en5,np2
from en2 import *
CR=np2.crop
RED=R('421c30','742a3c','a84440','d4704c'); SKIN=R('5e3442','8f5850','c08470'); HAIR=R('24172c','3a2638','573a4a'); STEEL=R('443c5a','6c6284','a098b2','d2cadb'); LEA=R('2c1c2c','4a2f38','6e4a48','9a6c58'); ORG=R('4e2436','843a3c','b86044','e08c54'); GRY=R('332a46','54486a','7c7092','aca2b8'); SCA=R('3a1c30','66303c','94463f','c2653f'); LAV=R('a83428','ec5a24','ff9a34','ffdc6a')
def limb(f,x,y,a1,a2,l1,l2,r,w,r2=None,w2=None):
    """two bones from a joint; angles in degrees, 0 = straight down, plus = forward (right). returns the end"""
    a,b=math.radians(a1),math.radians(a2); kx,ky=x+math.sin(a)*l1,y+math.cos(a)*l1; ex,ey=kx+math.sin(b)*l2,ky+math.cos(b)*l2
    f.part([(x,y),(kx,ky)],r,'line',w=[w[0],w[1]]); f.part([(kx,ky),(ex,ey)],r2 or r,'line',w=w2 or [w[1],w[2]]); return ex,ey,kx,ky
def gait(p): s=2*math.pi*p; t=8+40*math.sin(s); k=18+62*max(0,math.sin(s+1.9)); return t,t-k
def spear(f,x,y,a,L=52):
    dx,dy=math.cos(math.radians(a)),math.sin(math.radians(a)); p=lambda t:(x+dx*t,y+dy*t); f.part([p(-L/2+4),p(L/2-4)],LEA[1:],'line',w=1.6,edge=False,cover=.4)
    for s in(-1,1): e=s*(L/2-5); n=(-dy,dx); q=p(e+s*7); m=p(e+s*2); f.part([(p(e)[0]+n[0]*1,p(e)[1]+n[1]*1),(m[0]+n[0]*2.3,m[1]+n[1]*2.3),q,(m[0]-n[0]*2.3,m[1]-n[1]*2.3),(p(e)[0]-n[0]*1,p(e)[1]-n[1]*1)],STEEL[1:],rnd=2,edge=False,cover=.4); f.part([p(e-s*2),p(e)],RED[2:],'line',w=2.4,edge=False)
def boot(f,x,y,up=0,r=LEA): f.part([(x-2,y-3),(x+1.6,y-3),(x+4.4,y-.4+up*.3),(x+4.4,y+1.4),(x-2.4,y+1.4)],r,rnd=2)
# ---------------------------------------------------------------- spear fighter
def spearman(p=None):
    """fighter in red with a spear that has a blade on both ends. p = place in the run, none = he waits"""
    f=Fig(64,52); run=p is not None; cx=32; s=2*math.pi*(p or 0); by=abs(math.cos(s))*-1.8 if run else 0; ln=4.5 if run else 0; hip=(cx-ln*.4,32+by); sh=(cx+ln*.6,19+by); hd=(cx+ln+1,12+by)
    if run:
        t,k=gait(p+.5); ex,ey,*_=limb(f,*hip,t,k,8,8.5,LEA[:3],[5,4,3]); boot(f,ex,min(ey+1.4,48))
    # tails of the scarf
    w=math.sin(s*2)*1.6 if run else 0; x0,y0=hd[0]-2,hd[1]+5
    if run: f.part([(x0,y0),(x0-7,y0+1+w),(x0-13,y0-1-w),(x0-17,y0+2+w)],RED[1:],'line',w=[3.4,3,2.6,1.2])
    else: f.part([(x0-1,y0),(x0-6,y0+5),(x0-8,y0+12)],RED[1:],'line',w=[3.2,3,1.4])
    if not run:
        for x in(cx-4,cx+4): f.part([(x,34),(x,44)],LEA[:3] if x>cx else LEA,'line',w=[5,4]); boot(f,x-.4,47)
    else:
        t,k=gait(p); ex,ey,*_=limb(f,*hip,t,k,8,8.5,LEA,[5,4,3]); boot(f,ex,min(ey+1.4,48))
    # skirt in strips
    sw=math.sin(s)*3 if run else 0
    f.part([(hip[0]-5,hip[1]-2),(hip[0]+5,hip[1]-2),(hip[0]+8+sw,hip[1]+9),(hip[0]+4+sw*.5,hip[1]+7.6),(hip[0]+1,hip[1]+11),(hip[0]-3,hip[1]+8),(hip[0]-7-sw-(4 if run else 0),hip[1]+10)],RED[:3],rnd=5,fold=lambda x,y:np.sin(x*1.25)*.5)
    for x in(-5,1,6): f.px(int(hip[0]+x+sw*.6),int(hip[1]+8),'ff9a34'); 
    f.part([(sh[0]-6,sh[1]-1),(sh[0]+6,sh[1]-1),(hip[0]+4.6,hip[1]),(hip[0]-4.6,hip[1])],SKIN,rnd=6); f.part([(sh[0]-6,sh[1]-1),(sh[0]-1,sh[1]-2),(hip[0]+5,hip[1]-3),(hip[0]+1,hip[1]-1)],RED,rnd=3); f.part([(hip[0]-5,hip[1]-1),(hip[0]+5,hip[1]-1)],LEA,'line',w=3); f.px(int(hip[0]),int(hip[1]-1),'e6b862',2)
    # head
    f.part([(hd[0]-4.6,hd[1]-3),(hd[0],hd[1]-6),(hd[0]+4.6,hd[1]-3),(hd[0]+4.6,hd[1]+3),(hd[0]+1,hd[1]+6),(hd[0]-4,hd[1]+4)],SKIN,rnd=5); f.part([(hd[0]-5.4,hd[1]+3),(hd[0]-5,hd[1]-4),(hd[0]-1,hd[1]-7),(hd[0]+4.6,hd[1]-5),(hd[0]+5.2,hd[1]-1.6),(hd[0]+1,hd[1]-3),(hd[0]-2,hd[1]-1.6),(hd[0]-2.8,hd[1]+3)],HAIR,rnd=4); tx=hd[0]-3-(4 if run else 0); f.part([(hd[0]-2,hd[1]-6),(tx-1,hd[1]-9),(tx-5,hd[1]-6)],HAIR,'line',w=[3,3,1.4])
    f.part([(hd[0]-4.4,hd[1]+1.8),(hd[0]+4.6,hd[1]+1.6),(hd[0]+3.6,hd[1]+5.6),(hd[0]-3,hd[1]+7)],RED[:3],rnd=3); f.art(hd[0]+(1 if run else -1),hd[1]-1,['W.W'] if not run else ['.W.W'],dict(W='ffe9b0'))
    # arms and spear
    a=-16 if run else -38; gx,gy=(cx+4+math.sin(s)*1.5,28+by) if run else (cx,28); spear(f,gx,gy,a+(math.sin(s)*4 if run else 0),50)
    d=8 if run else 7; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
    for q,side in((1,1),(-1,-1)): hx,hy=gx+ca*d*q,gy+sa*d*q; ex=(sh[0]+side*6+hx)/2+side*2.4; ey=(sh[1]+hy)/2+2; f.part([(sh[0]+side*5.4,sh[1]+1),(ex,ey),(hx,hy)],SKIN if side<0 else SKIN[:3],'line',w=[4,3.2,3]); f.part([(ex,ey),(hx-ca*1.4*q,hy-sa*1.4*q)],LEA[1:],'line',w=3.2,edge=False,cover=.55)
    return f
# ---------------------------------------------------------------- worker of the factory
def worker(p=None):
    """small and quick: helmet with goggles, a mouth cloth against the smoke, a hammer as long as himself"""
    f=Fig(56,40); run=p is not None; cx=27; s=2*math.pi*(p or 0); by=abs(math.cos(s))*-1.8 if run else 0; ln=3.5 if run else 0; hip=(cx-ln*.4,25+by); sh=(cx+ln*.5,16+by); hd=(cx+ln+.5,9.4+by)
    if run: t,k=gait(p+.5); ex,ey,*_=limb(f,*hip,t,k,6,6.4,ORG[:3],[5,4.4,3.6]); boot(f,ex,min(ey+1.6,37))
    if run: t,k=gait(p); ex,ey,*_=limb(f,*hip,t,k,6,6.4,ORG,[5.4,4.6,3.8]); boot(f,ex,min(ey+1.6,37))
    else:
        for x in(cx-3.6,cx+3.6): f.part([(x,27),(x,34)],ORG[:3] if x>cx else ORG,'line',w=[5.4,4.4]); boot(f,x-.4,36.6)
    f.part([(sh[0]-6.4,sh[1]-2),(sh[0]+6.4,sh[1]-2),(hip[0]+6,hip[1]+2.6),(hip[0]-6,hip[1]+2.6)],ORG,rnd=6); f.part([(sh[0]-3.6,sh[1]),(sh[0]+4,sh[1]),(hip[0]+4.6,hip[1]+6),(hip[0]-4.6,hip[1]+6)],LEA,rnd=4); f.seam([(hip[0]-5,hip[1]-1),(hip[0]+5,hip[1]-1)]); f.px(int(hip[0]-2),int(hip[1]+2),'9a6c58',3,2)
    f.part((hd[0],hd[1],6.6,6),GRY,'ell',rnd=6); f.part([(hd[0]-7.6,hd[1]+1.6),(hd[0]+8,hd[1]+1.2)],GRY[1:],'line',w=2.4); f.part([(hd[0]-5.4,hd[1]+3),(hd[0]+6,hd[1]+2.6),(hd[0]+4,hd[1]+7.4),(hd[0]-3.6,hd[1]+7.4)],LEA[1:],rnd=3); q=1 if run else 0
    for x in(-3.4,1.8): f.part((hd[0]+x+q*1.4,hd[1]+2.6,2.4,2.2),R('5a3428','f09a3c','ffd76a'),'ell',rnd=2,edge=False); f.px(int(round(hd[0]+x+q*1.4))-1,int(hd[1]+1.6),'fff6cc')
    f.art(hd[0]-1,hd[1]-6.6,['OO'],dict(O='ec5a24'))
    a=-24 if run else -30; wob=math.sin(s)*7 if run else 0; gx,gy=cx+(2 if run else 0),23+by; ca,sa=math.cos(math.radians(a+wob)),math.sin(math.radians(a+wob)); P=lambda t:(gx+ca*t,gy+sa*t); f.part([P(-19),P(17)],LEA[1:],'line',w=1.8,edge=False,cover=.42); n=(-sa,ca); h=P(19); f.part([(h[0]-ca*3.4+n[0]*5.2,h[1]-sa*3.4+n[1]*5.2),(h[0]+ca*3.4+n[0]*5.2,h[1]+sa*3.4+n[1]*5.2),(h[0]+ca*3.4-n[0]*5.2,h[1]+sa*3.4-n[1]*5.2),(h[0]-ca*3.4-n[0]*5.2,h[1]-sa*3.4-n[1]*5.2)],STEEL,rnd=3); f.part([P(-21),P(-18)],STEEL[1:],'line',w=2.6)
    for side in(1,-1): hx,hy=P(side*6.4); ex=(sh[0]+side*5.6+hx)/2+side*2; ey=(sh[1]+hy)/2+2; f.part([(sh[0]+side*5.6,sh[1]),(ex,ey),(hx,hy)],ORG if side<0 else ORG[:3],'line',w=[4.2,3.6,3.2]); f.part((hx,hy,1.9,1.9),LEA[1:],'ell',edge=False)
    return f
# ---------------------------------------------------------------- fire lizard
def lizard(p=None):
    """low and fast, with glowing glass on its back"""
    f=Fig(58,28); run=p is not None; s=2*math.pi*(p or 0); up=math.sin(s*2)*1.2 if run else 0; arch=math.sin(s)*1.6 if run else 0; by=16+up*.6
    def leg(x,ph,r,far):
        a=34*math.sin(s+ph) if run else (6 if far else -6); lift=max(0,math.cos(s+ph))*3 if run else 0; x2=x+math.sin(math.radians(a))*7; f.part([(x,by+2),(x+(2 if a<0 else -1)*.8,by+5),(x2,24.6-lift)],r,'line',w=[4,3.2,2.2]); f.part([(x2-1,25.4-lift),(x2+3,25.6-lift)],r,'line',w=1.8)
    leg(20,math.pi*.0+2.6,SCA[:3],1); leg(37,math.pi+2.6,SCA[:3],1)
    tw=math.sin(s+1)*3 if run else 1; f.part([(20,by),(12,by+1+tw*.4),(6,by-1-tw*.5),(1.6,by-4+tw)],SCA,'line',w=[7,4.6,3,1.2])
    for x,y,h in((9,by-2.6-tw*.2,3),(14,by-2,4)): f.part([(x-1.6,y+1),(x,y-h),(x+1.8,y+1)],LAV[1:],rnd=2,edge=False)
    f.part([(17,by-2-arch*.3),(25,by-5-arch),(35,by-5+arch*.4),(42,by-3),(42,by+3),(34,by+5),(22,by+5),(16,by+3)],SCA,rnd=6)
    for x,h in((20,5),(25,8),(30.5,9),(36,6.4)): y=by-3.4-(arch if x<32 else 0); f.part([(x-2.6,y+1.6),(x-1.2,y-h*.7),(x+.6,y-h),(x+2.6,y+1.6)],LAV,rnd=2,edge=False)
    f.part([(40,by-3),(46,by-5),(52,by-3.4),(56,by),(55,by+2.4),(48,by+4),(41,by+3)],SCA,rnd=4); f.part([(47,by+2.6),(55.4,by+1.4)],LAV[1:3],'line',w=1.2,edge=False,cover=.35); f.part([(43,by-3),(42,by-7.4),(46,by-4.4)],LAV[1:],rnd=2,edge=False); f.art(50,by-2.6,['YY','OK'],dict(Y='ffdc6a',O='ffb03c',K='24172c'))
    for a in([(22,by+1),(27,by+3)],[(30,by),(35,by+2)],[(38,by),(41,by+1)]): f.part(a,LAV[:2],'line',w=1.1,edge=False,cover=.36)
    f.grit(18,int(by-3),42,int(by+4),12,3,(.84,1.16)); leg(24,2.6+math.pi*.5,SCA,0); leg(41,2.6+math.pi*1.5,SCA,0); return f
def ballrun(b,N=8):
    """it bounces, its flame hangs behind"""
    h,w=b.shape[:2]; out=[]
    for i in range(N):
        t=i/N*2*math.pi; up=int(round(abs(math.sin(t))*7)); o=np.zeros((h+10,w+16,4),np.uint8); sq=1-.14*(up<2); im=np.array(Image.fromarray(b).resize((int(round(w*(1+.10*(up<2)))),int(round(h*sq))),0)); H2,W2=im.shape[:2]; base=h+9-up
        for y in range(H2):
            back=int(round(max(0,(H2*.36-y))*.55+max(0,H2*.30-y)*.25*math.sin(t*2+y*.4))); yy=base-H2+y; xx=10-back
            for x in range(W2):
                if im[y,x,3] and 0<=xx+x<w+16 and 0<=yy<h+10: o[yy,xx+x]=im[y,x]
        out.append(o)
    return out
def build():
    B={k:CR(v) for k,v in en5.build().items() if k in('magma_ball','ashbound_warrior','magma_golem','living_furnace','magma_knight')}
    F={'magma_ball':B['magma_ball'],'ashbound':B['ashbound_warrior'],'golem':B['magma_golem'],'furnace':B['living_furnace'],'knight':B['magma_knight'],'spearman':CR(spearman().o),'worker':CR(worker().o),'lizard':CR(lizard().o)}
    N=8; runs={'magma_ball':ballrun(B['magma_ball']),'spearman':[spearman(i/N).o for i in range(N)],'worker':[worker(i/N).o for i in range(N)],'lizard':[lizard(i/N).o for i in range(N)]}; return F,runs
if __name__=='__main__':
    F,Rn=build(); pickle.dump(F,open('/home/claude/v/foes.pkl','wb')); pickle.dump(Rn,open('/home/claude/v/runs.pkl','wb'))
    show({**{k:v for k,v in F.items()},**{f'{k}{i}':v for k,L in Rn.items() for i,v in enumerate(L) if i%2==0}},'/home/claude/v/foes.png',6,1900,(116,91,118))
