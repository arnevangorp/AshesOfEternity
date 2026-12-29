"""Vorath from the front, painted like King Gorath in his films (build_films.py: K_, form, kbody, khead): round shapes, few colours, dots between them. After the owner's drawing: bone mask with teeth from ear to ear,
violet eyes and a third one, a broken ring of stars behind his head, long white hair, night blue plates with an edge of bone, torn violet cloak."""
from build_films import *
BNE=C('2c1e44','5a4478','9478a8','cdaed0','eedcf0','fffaff'); HAR=C('1e1a48','3c387c','6a66b4','a4a0dc','d8d4f6','ffffff'); PLT=C('060718','10142e','1e2450','363c74','5c5e9e','9c9ad0'); TRM=C('3c2c50','7a6288','b89cbc','ecd8ec'); VIO=C('160830','3a1280','7a2cd8','b45cff','e6b8ff','fff6ff'); CLK=C('10061c','2a103e','4c1a62','7a2e84','b254ac'); TEA=C('0c2a38','1c6a70','4cc0b0','c8fff0')
SKYB=C('1c0e44','4a22a0','8a4ce8','d08cff','ffd8ff','ffffff'); SKYH=C('3a1470','7a2cc0','c85cf0','ffa0f0','ffe0ff','ffffff'); SKYP=C('0a0420','1e0c50','401c92','7c3cd8','c078ff','ffd0ff')
def pal(sky): return (SKYB,SKYH,SKYP) if sky else (BNE,HAR,PLT)
def halo_ring(k,a=0.,sky=False,cy=8,R=118):
    """the broken ring behind his head: four sickles and long thin stars, slowly turning"""
    c=pal(sky)[0]; o=k.o; f=lambda r,t:(math.cos(t)*r,cy+math.sin(t)*r)
    for i in range(6):
        t0=a+i*math.pi/3+.16; n=9; out=[f(R+7*math.sin(math.pi*j/n)**.7,t0+.76*j/n) for j in range(n+1)]; inn=[f(R-4*math.sin(math.pi*j/n)**.7,t0+.76*j/n) for j in range(n,-1,-1)]; form(o,k.m(out+inn),c,5*k.s,(-.4,-.8),1.5,.52,.1,i)
        t=t0-.16; L=26 if i%2 else 40
        q=[f(R-18,t),f(R,t-.055),f(R+L,t),f(R,t+.055)]; form(o,k.m(q,False),c,4*k.s,(-.4,-.8),1.5,.62,.05,9+i); q=[f(R,t-.19),f(R+4,t),f(R,t+.19),f(R-4,t)]; form(o,k.m(q,False),VIO[1:],3*k.s,(-.4,-.8),1.4,.6,.05,3); ink(o,k.ln([f(R-14,t),f(R+L-6,t)],1.),VIO[4] if not sky else SKYB[5])
def hair(k,p=0.,sky=False,wind=0.):
    """a full white mane that waves to both sides; p = 0..1 one round"""
    c=pal(sky)[1]; o=k.o; T=p*2*math.pi; N=9
    def lock(sg,u,L,a,q0,ph): 
        P=[]
        for j in range(8): q=j/7.; w=math.sin(T-q*5.2+ph)*(3+13*q)*(1+wind)*min(1,q*3); P.append((sg*(8+20*u+math.cos(a)*L*q+wind*26*q*q),-30+40*u+math.sin(a)*L*q+q0*q*q+w))
        return P
    for sg in(-1,1):
        # thin wavy locks in two rows, from the lowest to the highest
        U=[(u,row,lock(sg,u,(116,88,124,98,130,92,110,84,102)[i]-16*u-row*8,-.74+1.66*u,34-10*u,i*1.7+row*2.4+(sg>0)*.7)) for row in(1,0) for i,u in enumerate(np.linspace(0,1,9)+row*.055)]
        for i,(u,row,Q) in enumerate(sorted(U,key=lambda z:(-z[1],-z[0]))):
            P=np.array(curve(Q,False)); n=len(P); T_=np.gradient(P,axis=0); T_/=np.maximum(np.hypot(*T_.T)[:,None],1e-6); q=np.linspace(0,1,n); W_=(12.5-2.*u)*(.55+1.6*q*(1-q))*(1-q**2.4); Nn=np.stack([-T_[:,1],T_[:,0]],1); up=P-Nn*W_[:,None]*(1 if sg>0 else -1); lo=P+Nn*W_[:,None]*(1 if sg>0 else -1)
            form(o,k.m(list(up)+list(lo[::-1]),False)|k.ln(Q,3,1.),c[1:] if not row else c[:4],7*k.s,(-.2,-.95),1.6,.62-.16*u,.16,i+20)
            for f_,cc,ww in((.92,c[0],1.6),(.50,c[2],1.),(.12,c[2],1.2),(-.30,c[5],1.1),(-.66,c[4],1.)): ink(o,k.ln([tuple(P[j]+Nn[j]*W_[j]*f_*(1 if sg>0 else -1)) for j in range(0,int(n*.94),4)],ww,.5),cc)
def body(k,sky=False,lit=(-.4,-.9)):
    o=k.o; P=pal(sky)[2]; B=C('4a2288','9a50e8','f0b0ff','ffffff') if sky else TRM; S=k.s
    form(o,k.m([(-60,56),(-72,120),(-64,250),(64,250),(72,120),(60,56),(0,44)]),P,40*S,lit,1.4,.42,.14,4)
    for i,y in enumerate((104,136,168,200)): form(o,k.two([(2,y+10),(30,y-6),(52,y-12),(50,y+14),(28,y+20),(2,y+36)]),P,12*S,lit,1.7,.52,.1,5+i); ink(o,k.ln([(-52,y-11),(-30,y-5),(0,y+11),(30,y-5),(52,y-11)],2.),P[0]); ink(o,k.ln([(-51,y-9),(-30,y-3),(0,y+13),(30,y-3),(51,y-9)],.9),P[4])
    form(o,k.m([(-58,66),(-30,86),(0,122),(30,86),(58,66),(52,58),(26,72),(0,104),(-26,72),(-52,58)]),B,6*S,lit,1.6,.55,.1,8); form(o,k.m([(0,84),(9,98),(0,116),(-9,98)],False),VIO[1:],7*S,lit,1.6,.62,.1,9); ink(o,k.m([(0,90),(3,98),(0,104),(-3,98)],False),VIO[4])
    form(o,k.m([(-46,54),(-24,40),(0,56),(24,40),(46,54),(40,76),(16,84),(0,92),(-16,84),(-40,76)]),CLK,12*S,lit,1.5,.50,.35,10); [ink(o,k.ln([(a*.6,58),(a,72),(a*1.1,80)],1.4),CLK[1]) for a in(-30,-16,16,30)]
    for sg in(-1,1):
        f=lambda p:[(sg*x,y) for x,y in p]
        for i,(a,b) in enumerate(((112,146),(108,112),(98,80),(82,54))):
            form(o,k.m(f([(46-i*2,b-4),(68,b-24),(a,b-20),(a+18,b+4),(a+12,b+28),(a-18,b+20),(54,b+20)])),P,20*S,lit,1.8,.50+i*.04,.12,20+i); q=f([(a+17,b+5),(a+11,b+27),(a-18,b+19),(52,b+19)]); ink(o,k.ln(q,4.4),B[0]); ink(o,k.ln(q,3.),B[2]); ink(o,k.ln([(x,y-1) for x,y in q],1.),B[3])
        for p in([(84,36),(86,14),(92,-10),(97,14),(98,38)],[(106,48),(116,30),(130,20),(121,40),(116,58)],[(118,84),(132,74),(146,70),(135,88),(124,100)]): form(o,k.m(f(p)),pal(sky)[0][1:],6*S,lit,1.5,.56,.08,31)
        form(o,k.e(sg*78,60,8,8),VIO[1:],6*S,lit,1.5,.55,.05,3); ink(o,k.e(sg*78,60,3,3),VIO[4]); q=k.e(sg*78,60,11,11)&~k.e(sg*78,60,8.4,8.4); ink(o,q,B[2])
def head(k,eyes=1.,mouth=0.,sky=False,lit=(-.35,-.9),third=1.):
    """the mask. mouth 0..1 = how far the jaw is open"""
    o=k.o; S=k.s; c=pal(sky)[0]; d=mouth*24; N=PLT[0] if not sky else C('08021c')[0]; two=lambda p:p+[(-x,y) for x,y in p[::-1]]
    form(o,k.m([(-22,20),(-24,64),(24,64),(22,20)]),PLT,14*S,lit,1.2,.30,.1,2)
    # spikes on his skull, the middle one the longest
    for x,h,w in((-29,17,4),(29,17,4),(-20,25,4.6),(20,25,4.6),(-10,17,3.8),(10,17,3.8),(0,38,5.4)): b=-27-math.sqrt(max(0,900-x*x))*.22; form(o,k.m([(x-w,b+9),(x*1.10-w*.5,b-h*.45),(x*1.22,b-h),(x*1.10+w*.5,b-h*.45),(x+w,b+9)],False),c,4*S,lit,1.6,.56,.08,40+int(x))
    # the dark of his mouth, with light far back
    m=k.m(two([(0,18),(16,14),(29,8),(31,20),(28,36+d*.5),(20,52+d),(0,62+d)])); ink(o,m,N); Y,X=grid(o); g=np.clip(1-np.hypot((X-k.cx)/(26*S),(Y-k.cy-(36+d*.6)*S)/((9+d*.7)*S)),0,1)*(.35+.65*mouth); q=m&(np.floor(g*5+bayer(*m.shape)*.9)>=1); o[q,:3]=ramp_at(VIO[:5],g*.95,bayer(*m.shape),.8)[q]
    # the jaw
    jaw=two([(0,82+d),(9,78+d),(19,64+d),(29,42+d*.62),(35,14+d*.12),(29,12+d*.14),(25,32+d*.6),(17,48+d),(8,57+d),(0,59+d)]); form(o,k.m(jaw),c,10*S,lit,1.8,.47,.14,12)
    for x,y,h,w in((4.5,59,13,3.),(12,55,17,3.4),(18.5,47,11,2.8),(23.5,37,8,2.3)):
        for sg in(-1,1): y_=y+d*(1. if x<20 else .75); form(o,k.m([(sg*(x-w),y_+3),(sg*(x-w*.3),y_-h*.6),(sg*x,y_-h),(sg*(x+w*.6),y_-h*.5),(sg*(x+w),y_+2)],False),c[1:],3*S,lit,1.4,.64,.04,3)
    [ink(o,k.ln([(sg*3,77+d),(sg*5,66+d)],1.),c[1]) for sg in(-1,1)]; [ink(o,k.ln([(sg*30,24+d*.4),(sg*24,48+d*.8),(sg*15,66+d)],1.),c[1]) for sg in(-1,1)]
    # the skull itself, with the teeth of the upper row in its lower edge
    top=[(0,-36),(14,-34),(26,-25),(34,-9),(36,6),(33,18),(29,14)]; T=[(28,27),(25,15),(21.5,32),(18,18),(14,38),(10.5,21),(6,35),(3,22),(0,28)]
    M=k.m(two(top),True)|k.m(two([(0,-10),(29,2),(30,14)]+T),False); form(o,M,c,24*S,lit,1.9,.50,.14,4)
    [ink(o,k.ln([(sg*x,y),(sg*(x-1.),y-9)],.9),c[2]) for sg in(-1,1) for x,y in((21.5,27),(14,32),(6,29))]
    form(o,k.two([(11,12),(24,6),(32,8),(28,16),(17,18)]),c,7*S,lit,1.7,.60,.06,5); [ink(o,k.ln(p,1.)|k.ln([(-x,y) for x,y in p],1.),c[1]) for p in([(9,14),(15,19),(24,17)],[(30,-14),(26,-20),(19,-24)],[(34,2),(30,10)])]
    ink(o,k.m([(-1,2),(-4,12),(-1.4,15),(-.6,8)],False)|k.m([(1,2),(4,12),(1.4,15),(.6,8)],False),c[0])
    for sg in(-1,1):                                                          # eyes: long, slanted, violet
        f=lambda p:[(sg*x,y) for x,y in p]; so=k.m(f([(4,5),(9,-4),(20,-13),(32,-15),(31,-5),(24,5),(13,9)])); ink(o,so,VIO[0]); e=so&~np.roll(so,-1,0); ink(o,e,c[1]); form(o,k.m(f([(2,-1),(8,-9),(20,-18),(34,-20),(33,-14),(20,-12),(9,-3),(4,6)])),c,5*S,lit,1.9,.60,.05,6)
        if eyes>0:
            h=eyes; q=k.m(f([(8,3),(13,3-6*h),(22,0-10*h),(29,-3-9*h),(27,-2),(21,3),(13,6)]))&so; ink(o,q,VIO[2]); ink(o,k.e(sg*19,-3,7.6*h+.5,4.8*h)&q,VIO[3]); ink(o,k.e(sg*19,-3,5*h,3.*h)&q,VIO[4]); ink(o,k.e(sg*18.6,-3.2,2.8*h,1.8*h)&q,VIO[5])
        else: ink(o,k.ln(f([(8,4),(18,1),(28,-5)]),1.),VIO[1])
    q=k.e(0,-19,6.4,8.4); form(o,k.e(0,-19,8.6,10.8),c,4*S,(.35,.9),1.5,.5,.05,7); ink(o,q,VIO[0]); third>0 and [ink(o,k.e(0,-19,4.6*a*third,6.6*a),VIO[i]) for a,i in((1.,2),(.7,3),(.4,5))]
def cape(p,sg,sky=False,w=170,h=230):
    """one half of the cloak, blown to the side, torn at the end"""
    o=cv(w,h); a=p*2*math.pi; P=[(170,30),(118,24+math.sin(a)*6),(66,44+math.sin(a+1)*10),(20,66+math.sin(a+2)*13)]; r=rnd(4)
    for i in range(7): P+=[(4+i*9+r.randint(8),92+i*18+math.sin(a+2.2+i*.5)*9),(30+i*13,98+i*19+math.sin(a+2.6+i*.5)*7)]
    P+=[(170,240)]; m=pm(w,h,P); c=C('1a0850','4a1a9c','8a3ce0','d070f0','ffb8f8') if sky else CLK; form(o,m,c,20,(.6,-.6),1.3,.44,.45,2); Y,X=grid(o)
    for ph in(0,2.1,4.2): e=np.sin(X*.085+Y*.035+a*0+ph*0+np.sin(Y*.03+a+ph)*1.1+ph)>.90; o[m&e,:3]=c[1 if ph else 3]
    for x,y,s in((60,110,7),(92,160,9),(40,140,5)): o[em(w,h,x+math.sin(a+1)*3,y+math.sin(a+2)*5,s*.6,s)]=0
    return o if sg<0 else o[:,::-1].copy()
def sword(w=110,h=330,t=0.,sky=False):
    """the great blade, point down, with the night in it and the hole that turns"""
    o=cv(w,h); c0=w/2; B=pal(sky)[0]; L=(-.7,-.6); Y,X=grid(o)
    form(o,pm(w,h,[(c0-5,-10),(c0+5,-10),(c0+4,70),(c0-4,70)],False),PLT,4,L,1.6,.5); m=pm(w,h,[(c0-24,84),(c0+24,84),(c0+21,236),(c0+13,280),(c0,322),(c0-13,280),(c0-21,236)],False); form(o,m,B[1:],8,L,1.6,.55,.08,3); q=pm(w,h,[(c0-17,92),(c0+17,92),(c0+14,234),(c0+8,272),(c0,300),(c0-8,272),(c0-14,234)],False)
    v=.36+.26*np.sin((X-c0)*.16+Y*.055-t*6.283)+(fbm(h,w,16,3)-.5)*.9; o[q,:3]=ramp_at(VIO[:5],v,bayer(h,w),.9)[q]; r=rnd(6); [q[y,x] and o.__setitem__((y,x),(*VIO[5].astype(int),255)) for x,y in zip(r.randint(int(c0)-15,int(c0)+15,60),r.randint(92,290,60))]
    form(o,pm(w,h,[(c0-52,64),(c0-40,82),(c0-18,90),(c0,100),(c0+18,90),(c0+40,82),(c0+52,64),(c0+34,70),(c0+14,66),(c0-14,66),(c0-34,70)]),B,9,L,1.7,.52,.08,5); form(o,pm(w,h,[(c0,62),(c0+10,78),(c0,96),(c0-10,78)],False),VIO[1:],7,L,1.6,.62)
    x,y=c0,168; d=np.hypot((X-x)/22.,(Y-y)/15.); an=np.arctan2((Y-y)/15.,(X-x)/22.); g=(d<1.9)&(np.sin(an*2+d*5-t*12.566)>.1)&(bayer(h,w)<2.1-d); o[g&q]=(*VIO[4].astype(int),255); ink(o,(d<1.12)&(d>.8),VIO[5]); ink(o,d<=.8,C('04020a')[0]); return o
def glass(w,h,hz,seed,crack=0,cols=None,cx=None):
    """the floor that is not there: night above and below, rings of light in it"""
    Y,X=np.mgrid[0:h,0:w]; cx=cx or w/2; N=cols or C('05030f','0e0826','1e1048','38207a','6a3cb8'); v=np.where(Y<hz,.10+.42*np.clip(fbm(h,w,60,seed)*1.6-.45,0,1)+.12*(Y/hz),0); d=np.maximum(Y-hz,0)+7.; u=(X-cx)/d; rr=np.hypot((X-cx)/3.1,(Y-hz-46)*1.); fl=Y>=hz; v=np.where(fl,.10+.40*np.clip(1-rr/110.,0,1)+(np.abs((rr%22)-11)<1.1)*.20+(fbm(h,w,40,seed+3)-.5)*.25,v); o=sky(w,h,N,.9,np.clip(v,0,1)); stars(o,110,seed,[HAR[3],HAR[4],VIO[4]],h-2); m=np.abs(Y-hz)<1; o[m,:3]=np.where((np.abs(X-cx)[m]<150)[:,None],VIO[3],VIO[1]); return o
def rays(w,h,cx,cy,cols,n=26,k=.28,to='e0a8ff',dens=.42):
    Y,X=np.mgrid[0:h,0:w]; an=np.arctan2(Y-cy,X-cx); d=np.hypot((X-cx)/230.,(Y-cy)/150.); o=sky(w,h,cols,.9,np.clip(1.02-d,0,1)); q=(np.sin(an*n+np.sin(d*9))>.2)&(bayer(h,w)<dens); o[q,:3]=lerp(o[q,:3],H(to),k); return o
if __name__=='__main__':
    L=[]
    for y_,m,p in((0,0,0),(0,1.,.3),(1,1.,.6)):
        q=rays(330,250,165,86,C('07040f','170a34','35147c','6a2cc4','b060ff','f0c8ff')); k=K_(330,250,165,86,1.12); over(k.o,cape(p,-1,y_),0,20) ; over(k.o,cape(p,1,y_),160,20); halo_ring(k,.1+p,y_); hair(k,p,y_); body(k,y_); head(k,1.,m,y_); over(q,k.o); L.append(q)
    s=cv(330,250); s[:]=(10,8,24,255); over(s,sword(t=.2),0,-60); k=K_(330,250,220,70,1.75); head(k); over(s,k.o); L.append(s); a=np.concatenate([np.concatenate(L[:2],1),np.concatenate(L[2:],1)]); Image.fromarray(a[...,:3]).resize((1320,1000),0).save('/tmp/k4/vp.png')
