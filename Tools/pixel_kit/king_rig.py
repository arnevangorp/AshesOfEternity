"""The King of the Volcano as a puppet, cut out of the owner's own fighting pose (volcano_king_maps.py makes it into maps of colour numbers). Every part turns around its own joint at a large size and
only the finished picture is made small, so the pixels stay clean. A pose is a handful of numbers; between two poses everything runs along smooth curves."""
import math,numpy as np,cv2
from scipy import ndimage as ndi
import volcano_king_maps as V
S=V.S; OB=[V.hx(c) for c in('160f20','271b34','3f2a48','5e3d58','86606e')]; O0=22; V.PAL=np.concatenate([V.PAL,np.array(OB,np.uint8)]); V.NC=len(V.PAL); V.WT=np.concatenate([V.WT,np.ones(5)]); A0,K0,R0,F0=V.A0,V.K0,V.R0,V.F0
SRC=V.load()['fight']; SRC=np.pad(SRC,((0,60),(0,60))); SH=SRC.shape
W,H=232,150; OX,OY=96,140; BW,BH=W*S,H*S; GX,GY=375.,866.          # the spot on the ground between his feet, in his picture
P=lambda *a:[(a[i],a[i+1]) for i in range(0,len(a),2)]
def pm(p): m=np.zeros(SH,np.uint8); cv2.fillPoly(m,[np.round(np.array(p,float)).astype(np.int32)],1); return m>0
HEAD=P(372,335,392,312,404,296,420,268,520,268,520,292,452,300,474,345,472,372,484,400,470,440,440,455,405,448,400,418,398,405,392,372); SCARF=P(466,360,495,372,496,400,482,440,440,455,404,446,402,416,425,424,455,418,470,390)
ROCK=P(120,390,180,330,300,270,330,300,362,328,372,350,378,400,392,440,360,470,300,484,262,490,215,505,190,482,160,460,120,440); FISTA=P(84,520,98,475,140,466,180,470,206,484,212,505,236,520,236,552,212,592,150,606,96,588)
ARMB=P(472,350,520,356,545,390,545,450,530,470,575,480,700,480,700,580,600,580,500,560,462,512,498,470,500,420,488,372); OPEN=P(500,468,575,476,700,480,700,585,560,570,498,556); FOREB=P(500,468,548,466,582,492,584,562,498,556)
LOIN=P(374,600,470,600,486,680,482,740,450,790,425,785,400,760,330,815,315,800,345,740,384,690,388,640); TAIL=P(200,640,195,630,150,655,60,680,60,790,30,790,40,755,110,742,150,700,190,672)
LEGA=P(204,632,250,600,350,585,362,640,330,720,300,740,250,775,200,880,80,880,90,820,140,760,150,700,205,690); SHINA=P(80,880,90,820,140,760,146,705,190,690,232,690,262,745,240,770,205,790,205,880); LEGB=P(455,596,520,590,575,616,630,640,690,660,690,880,490,880,498,740,500,700,470,690,455,650); SHINB=P(490,880,494,745,502,712,560,690,600,690,640,655,690,655,690,880)
PLA=P(200,642,240,590,300,570,366,572,366,612,330,622,270,625,205,650); PLB=P(430,575,500,568,575,612,560,624,500,618,440,604)
def cut(m,p,only=None):
    k=pm(p)&(m>0); k=k if only is None else k&only; o=np.where(k,m,0).astype(np.uint8); return o
def biggest(o): lb,n=ndi.label(o>0); s=ndi.sum(o>0,lb,range(1,n+1)); o=o.copy(); o[lb!=1+int(np.argmax(s))]=0; return o
red=(SRC>=R0)&(SRC<F0); T={}
T['loin']=biggest(cut(SRC,LOIN,ndi.binary_dilation(red,iterations=3))); T['tail']=biggest(cut(SRC,TAIL)); T['head']=biggest(np.where(pm(HEAD)|pm(SCARF),SRC,0).astype(np.uint8)); T['rock']=biggest(cut(SRC,ROCK)); T['fist']=biggest(cut(SRC,FISTA)); T['open']=biggest(cut(SRC,OPEN)); T['fore']=biggest(cut(SRC,FOREB)); la=pm(LEGA)&~red; lb_=pm(LEGB)&~red; T['shina']=biggest(cut(SRC,SHINA,~red)); T['thia']=biggest(np.where(la&~pm(SHINA),SRC,0).astype(np.uint8)); T['shinb']=biggest(cut(SRC,SHINB,~red)); T['thib']=biggest(np.where(lb_&~pm(SHINB),SRC,0).astype(np.uint8))
b=SRC.copy(); taken=pm(ROCK)|pm(FISTA)|pm(ARMB)|((pm(LEGA)|pm(LEGB))&~pm(PLA)&~pm(PLB))|(pm(LOIN)&(np.arange(SH[0])[:,None]>606))|pm(TAIL); core=pm(P(286,452,304,410,338,384,388,376,400,420,470,440,500,372,512,430,500,470,470,512,440,540,442,572,470,590,474,612,370,622,300,612,300,560,290,520,262,480)); keep=(b>0)&~taken; b=np.where(keep,b,0); b=np.where(core&(b==0),A0,b).astype(np.uint8); b[pm(HEAD)&(b>0)&~core]=0; T['body']=biggest(b)
def pauldron(): o=np.zeros(SH,np.uint8); k=cut(SRC,P(480,350,520,356,548,392,545,452,520,470,498,440,496,390)); return biggest(k)
T['paul']=pauldron()
def limb(o,p,q,w0,w1,bands=2):
    """a piece of armoured arm between two points, lit from above"""
    p,q=np.array(p,float),np.array(q,float); d=q-p; l=max(1.,np.hypot(*d)); u=d/l; n=np.array((-u[1],u[0])); n=n if n[1]<0 else -n; poly=lambda a,b_,k0=0.,k1=1.:np.round(np.array([p+u*l*k0+n*w0*a,p+u*l*k1+n*w1*a,p+u*l*k1+n*w1*b_,p+u*l*k0+n*w0*b_])).astype(np.int32)
    for a,b_,t in((1.,-1.,0),(.86,-.80,1),(.80,-.34,2),(.72,.20,3),(.62,.40,4)): cv2.fillPoly(o,[poly(a,b_)],int(A0+t))
    cv2.circle(o,tuple(np.round(p).astype(int)),int(w0),A0+0,-1); cv2.circle(o,tuple(np.round(p+n*w0*.12).astype(int)),int(w0*.78),A0+2,-1); cv2.circle(o,tuple(np.round(p+n*w0*.34).astype(int)),int(w0*.40),A0+3,-1)
    for i in range(bands): k=(i+1)/(bands+1.); cv2.fillPoly(o,[poly(1.,-1.,k-.045,k+.045)],A0); cv2.fillPoly(o,[poly(.8,.1,k+.05,k+.11)],A0+4)
def rockarm(L,w0,w1,seed,crack):
    """a piece of the arm of rock, as thick as the stones on his shoulder: stones that lie over each other, and fire between them. Lies flat: joint at (90,120), the next one at (90+L,120)"""
    r=np.random.RandomState(seed); o=np.zeros((240,L+190),np.uint8); n=int(L/26)+2
    def stone(x,y,a,b,t):
        k=8; an=np.linspace(0,2*math.pi,k,endpoint=False)+r.rand()*.5; q=[(x+math.cos(v)*a*(.84+r.rand()*.24),y+math.sin(v)*b*(.84+r.rand()*.24)) for v in an]; f=lambda c,m,c2:cv2.fillPoly(o,[np.round(np.array([(c[0]+(u-c[0])*m,c[1]+(v-c[1])*m) for u,v in q])).astype(np.int32)],int(c2))
        f((x,y),1.,K0); f((x-1,y-3),.84,K0+t); f((x-a*.10,y-b*.26),.52,K0+min(4,t+1)); r.rand()<.6 and f((x-a*.22,y-b*.44),.24,K0+4)
    for i in range(n):                                                   # below, above, middle: thick all the way round
        k=i/(n-1.); x=90+L*k; w=w0+(w1-w0)*k; stone(x+r.randint(-4,5),120+w*.50,27,w*.54,1); stone(x+r.randint(-4,5),120-w*.50,27,w*.54,2)
    for i in range(n-1): k=(i+.5)/(n-1.); x=90+L*k; w=w0+(w1-w0)*k; stone(x,120+r.randint(-6,7),30,w*.60,2)
    for c,w in((F0,11),(F0+2,6)): cv2.polylines(o,[np.array([(90+L*a,120+b) for a,b in crack],np.int32)],False,int(c),w)
    return o
RU,RL=100,112; T['rup']=rockarm(RU,42,44,3,((.1,-8),(.4,6),(.7,-10),(1.,2))); T['rlow']=rockarm(RL,42,54,8,((0.,4),(.25,-14),(.5,4),(.72,-6),(.95,18)))
f_=T['fist']; k_=np.zeros_like(f_); m_=(f_>=A0)&(f_<A0+6); k_[m_]=K0+np.minimum(4,f_[m_]-A0); k_[(f_>=K0)]=f_[f_>=K0]; T['rfist']=k_      # the same fist, but of stone
for c_,w_ in((F0,9),(F0+2,5)): cv2.polylines(T['rfist'],[np.array([(112,480),(134,506),(126,530),(150,556)],np.int32)],False,int(c_),w_)
HANDS={}
def LUT(pairs): t=np.arange(256,dtype=np.uint8); [t.__setitem__(a,b_) for a,b_ in pairs]; return t
DARK=LUT([(A0+i,O0+min(4,i)) for i in range(6)]+[(K0+i,O0+min(4,i)) for i in range(6)]+[(R0,R0+1),(R0+1,R0+2),(R0+2,F0),(R0+3,F0+1),(R0+4,F0+2)]); LAVA=LUT([(A0,O0+1),(A0+1,F0),(A0+2,F0),(A0+3,F0+1),(A0+4,F0+2),(A0+5,F0+3)]+[(K0,O0),(K0+1,O0+1),(K0+2,F0),(K0+3,F0+1),(K0+4,F0+2),(K0+5,F0+3)]+[(F0,F0+2),(F0+1,F0+2),(F0+2,F0+3)])
FALL=dict(root=(0,0),lean=0.,head=0.,tw=0.,A=(150,545),B=(620,525),rA=0.,rB=0.,fA=(150,862),fB=(585,860),hip=0.,wind=0.,open=0.,ph=0.,sA=1.,sB=1.,spin=0.,sq=1.,knee=0.)
SA,SB=(268,428),(508,428); HIPA,HIPB=(292,612),(478,618); KA,KB=(212,722),(618,690); FA,FB=(150,862),(585,860); PEL=(385,600)
def rot(p,c,a): s,k=math.sin(math.radians(a)),math.cos(math.radians(a)); x,y=p[0]-c[0],p[1]-c[1]; return(c[0]+x*k-y*s,c[1]+x*s+y*k)
def two(a,c,l1,l2,way):
    """shoulder and hand are known: where is the elbow"""
    a,c=np.array(a,float),np.array(c,float); d=c-a; l=np.hypot(*d); mx=(l1+l2)*.995; 
    if l>mx: c=a+d*mx/l; d=c-a; l=mx
    l=max(l,abs(l1-l2)+2); k=(l1*l1-l2*l2+l*l)/(2*l); h=math.sqrt(max(0,l1*l1-k*k)); u=d/max(1e-6,np.hypot(*d)); n=np.array((-u[1],u[0]))*way; return a+u*k+n*h,c
ang=lambda a,b_:math.degrees(math.atan2(b_[1]-a[1],b_[0]-a[0]))
UA,LA=112.,118.                                                        # upper arm, lower arm
def bend(a,b_,c): u=np.array(a)-b_; v=np.array(c)-b_; return math.degrees(math.acos(float(np.clip(u@v/(np.hypot(*u)*np.hypot(*v)+1e-6),-1,1))))
def solve(p):
    """where every joint is. The body keeps to what a body can do: an elbow hangs down or points back, never up behind him; an arm is never folded flat; the hips sink until both feet
    reach the floor; the knees point outward when he stands and forward when he runs"""
    q=dict(FALL,**p); hip=q['hip']; L=q['lean']; r={}
    def leg(h,f,rest,way):
        l1=np.hypot(rest[1][0]-rest[0][0],rest[1][1]-rest[0][1]); l2=np.hypot(rest[2][0]-rest[1][0],rest[2][1]-rest[1][1]); a,b=two(h,f,l1,l2,1),two(h,f,l1,l2,-1); return ((a[0]+b[0])/2+(a[0]-b[0])/2*way,a[1]),l1,l2
    for h,f,rest in((HIPA,q['fA'],(HIPA,KA,FA)),(HIPB,q['fB'],(HIPB,KB,FB))):           # low enough for both legs
        l=(np.hypot(rest[1][0]-rest[0][0],rest[1][1]-rest[0][1])+np.hypot(rest[2][0]-rest[1][0],rest[2][1]-rest[1][1]))*.985; dx=f[0]-h[0]; need=math.sqrt(max(0.,l*l-dx*dx)); hip=max(hip,f[1]-need-h[1])
    pel=(PEL[0],PEL[1]+hip); up=lambda pt:rot((pt[0],pt[1]+hip),pel,L); tw=q['tw']; r.update(q=q,hip=hip,pel=pel,up=up)
    r['sa']=np.array(up((SA[0]+125*max(0,tw)+40*min(0,tw),SA[1]+10*abs(tw)))); r['sb']=np.array(up((SB[0]-80*max(0,tw)-22*min(0,tw),SB[1])))
    for k,s,h in(('a',r['sa'],q['A']),('b',r['sb'],q['B'])):
        h=np.array(h,float); d=h-s; l=np.hypot(*d); h=s+d/max(l,1e-6)*max(l,86.)                 # not folded flat
        u=(h-s)/max(1e-6,np.hypot(*(h-s))); el={w:two(s,h,UA,LA,w) for w in(1,-1)}
        # down or back when the hand is in front or below; in front of him when the hand is over his head or behind his back
        score=lambda e:(e[1]-s[1])*1.0-(e[0]-s[0])*(.55 if u[1]>-.35 else -.35)
        w=math.tanh((score(el[1][0])-score(el[-1][0]))/170.); r['h'+k]=el[1][1]; r['e'+k]=(el[1][0]+el[-1][0])/2+(el[1][0]-el[-1][0])/2*w      # half way it points at us: the arm turns around, it does not jump
    (r['ka'],r['fa']),r['la1'],r['la2']=leg((HIPA[0],HIPA[1]+hip),q['fA'],(HIPA,KA,FA),1-2*min(1.,max(0.,q['knee']))); (r['kb'],r['fb']),r['lb1'],r['lb2']=leg((HIPB[0],HIPB[1]+hip),q['fB'],(HIPB,KB,FB),-1)
    return r
def hands(p): r=solve(p); q=r['q']; return {k:((r['h'+k][0]+(r['h'+k][0]-r['e'+k][0])*.28+OX*S-GX+q['root'][0])/S,(r['h'+k][1]+(r['h'+k][1]-r['e'+k][1])*.28+OY*S-GY+q['root'][1])/S) for k in'ab'}
def check(p):
    """angles that a body does not make. Empty = fine"""
    r=solve(p); o=[]
    for k in'ab':
        a=bend(r['s'+k],r['e'+k],r['h'+k]); a<38 and o.append(f'elbow {k} folded {a:.0f}'); r['e'+k][1]<r['s'+k][1]-46 and r['h'+k][1]>r['s'+k][1]-10 and o.append(f'elbow {k} above the shoulder')
        r['h'+k][0]<r['s'+k][0]-150 and r['h'+k][1]<r['s'+k][1]+30 and o.append(f'arm {k} straight behind him')
    for k,h in(('a',HIPA),('b',HIPB)): a=bend((h[0],h[1]+r['hip']),r['k'+k],r['f'+k]); a<42 and o.append(f'knee {k} folded {a:.0f}'); r['k'+k][1]>874 and o.append(f'knee {k} in the floor'); q=r['q']['f'+k.upper()]; np.hypot(q[0]-r['f'+k][0],q[1]-r['f'+k][1])>6 and o.append(f'foot {k} off')
    abs(r['q']['lean'])>40 and o.append('bent too far'); return o
def picture(p,molten=False,trail=None):
    """one picture of him. p: numbers that differ from FALL. trail: hands a moment ago, for the streak behind a fast fist"""
    r=solve(p); q=r['q']; hip,pel,up=r['hip'],r['pel'],r['up']; o=np.zeros((BH,BW),np.uint8); rx,ry=q['root']; tx,ty=OX*S-GX+rx,OY*S-GY+ry; L=q['lean']; tw=q['tw']; HANDS.update(hands(p))
    def put(part,M,lut=None):
        M=np.array(M,np.float64); M[0,2]+=tx; M[1,2]+=ty; a=cv2.warpAffine(part,M,(BW,BH),flags=cv2.INTER_NEAREST); a=lut[a] if lut is not None else a; m=a>0; o[m]=a[m]
    def turn(c,to,a,k=1.): t=math.radians(a); s,z=math.sin(t)*k,math.cos(t)*k; return [[z,-s,to[0]-(c[0]*z-c[1]*s)],[s,z,to[1]-(c[0]*s+c[1]*z)]]
    dk,lv=(DARK,LAVA) if molten else (None,None); sa,sb=r['sa'],r['sb']
    if trail: streak(o,trail,molten)
    def arm(k,ro,opn,z_):
        s,e,c=r['s'+k],r['e'+k],r['h'+k]; z=np.zeros((BH,BW),np.uint8); f=lambda v:(v[0]+tx,v[1]+ty); limb(z,f(s),f(e+(c-e)*.16),42,38,1); z=lv[z] if molten else z; m=z>0; o[m]=z[m]; a=ang(e,c)
        if opn: put(T['open'],turn((512,520),e,a-3,1.),lv)
        else: put(T['fore'],turn((508,518),e,a-6,1.30),lv); put(T['fist'],turn((158,512),e+(c-e)*.84,a-112+ro,1.02*z_),lv)
    def rockarm_():
        """the arm of rock: stones on the shoulder that turn with it, upper arm, elbow, lower arm and a fist as big as his head"""
        s,e,c=r['sa'],r['ea'],r['ha']; a,u=ang(e,c),ang(s,e); l=np.hypot(*(e-s))/RU; put(T['rup'],turn((90,120),s,u,max(.7,l)),lv)
        put(T['rfist'],turn((158,512),e+(c-e)*1.02,a-112+q['rA'],1.34*q['sA']),lv); put(T['rlow'],turn((90,120),e,a,max(.75,np.hypot(*(c-e))/RL*.98)),lv)
        d=((u-100+180)%360-180); d=max(-105.,min(60.,d)); put(T['rock'],turn((262,424),s,L*.6+d*.42,.90),lv)
    def leg(k,h,rest,th,sh): kn,ft=r['k'+k],r['f'+k]; put(T[th],turn(rest[0],h,ang(h,kn)-ang(rest[0],rest[1])),dk); put(T[sh],turn(rest[1],kn,ang(kn,ft)-ang(rest[1],rest[2])),dk)
    def cloth(part,top,amp):
        ph=q['ph']; h,w=part.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); t=np.clip((Y-top)/200.,0,1); dx=np.sin(ph-t*3.4)*amp*t+q['wind']*46*t**1.5; dy=-abs(q['wind'])*22*t**1.6; return cv2.remap(part,X+dx.astype(np.float32),Y-dy.astype(np.float32),cv2.INTER_NEAREST)
    Y,X=np.mgrid[0:SH[0],0:SH[1]].astype(np.float32); t=np.clip((205-X)/170.,0,1); ta=cv2.remap(T['tail'],X,(Y+np.sin(q['ph']-t*3.)*20*t+q['wind']*50*t).astype(np.float32),cv2.INTER_NEAREST); put(ta,turn(PEL,pel,L*.5),dk)
    if tw>=-.2: arm('b',q['rB'],q['open']>.5,q['sB'])
    put(T['paul'],turn(SB,sb,L),dk); leg('b',(HIPB[0],HIPB[1]+hip),(HIPB,KB,FB),'thib','shinb'); leg('a',(HIPA[0],HIPA[1]+hip),(HIPA,KA,FA),'thia','shina')
    hd=lambda:put(T['head'],turn((432,430),up((432+max(0,tw)*26,430)),L*.55+q['head']),dk)
    put(T['body'],turn(PEL,pel,L),dk); put(cloth(T['loin'],605,15),turn(PEL,pel,L*.35),dk); hd()
    if tw<-.2: arm('b',q['rB'],q['open']>.5,q['sB'])
    rockarm_(); tw>.25 and hd()
    if molten: fire(o,up((432,330)),(tx,ty),q['ph'],[sa+(-60,-90),sa+(10,-120),sb+(20,-50)])
    return V.small(o)
def streak(o,tr,molten):
    """tr: {hand: [(x,y) from old to new]} in small pixels"""
    col=(F0,F0+1,F0+2) if molten else (A0+2,A0+4,A0+5)
    for L in tr.values():
        d=np.hypot(L[-1][0]-L[0][0],L[-1][1]-L[0][1])
        c0=((SA[0]+SB[0])/2-GX+OX*S)/S,(SA[1]-GY+OY*S)/S
        if d<16 or np.hypot(L[-1][0]-c0[0],L[-1][1]-c0[1])<np.hypot(L[0][0]-c0[0],L[0][1]-c0[1])-2: continue      # only on the way out
        for f,c in zip((1.,.64,.30),col):
            for i in range(len(L)-1):
                for k in range(14): t=k/14.; u=(i+t)/(len(L)-1); w=5.3*f*u**1.4; w>.6 and cv2.circle(o,(int((L[i][0]+(L[i+1][0]-L[i][0])*t)*S),int((L[i][1]+(L[i+1][1]-L[i][1])*t)*S)),int(w*S),int(c),-1)
def fire(o,h,t,ph,more):
    fl=np.zeros_like(o); hx_,hy=h[0]+t[0]-8,h[1]+t[1]
    def tongue(x,y,w,hh,p,l):
        for c,f in((0,1.),(1,.74),(2,.48),(3,.24)):
            a=[];b_=[]
            for i in range(13): k=i/12.; s=math.sin(p+k*5.2)*w*.24*k; ww=w*.5*(.25+.75*f)*(1-k)**.7*(1+.3*math.sin(k*3.1)); yy=y-hh*(.16+.84*f)*k; xx=x+l*k*k*hh+s; a.append((xx-ww,yy)); b_.append((xx+ww,yy))
            m=np.zeros_like(o); cv2.fillPoly(m,[np.round(np.array(a+b_[::-1])).astype(np.int32)],1); fl[(m>0)&(fl<F0+c)]=F0+c
    for i,(dx,w,hh) in enumerate(((-62,42,120),(-34,50,170),(2,62,225),(36,50,180),(66,40,125))): tongue(hx_+dx,hy+40,w,hh*(1+.10*math.sin(ph*2+i*2)),ph*2+i*1.7,dx*.0026)
    for i,(x,y) in enumerate(more): tongue(x+t[0],y+t[1]+44,52,120+20*math.sin(ph*2+i*2.4),ph*2+i*2.1,-.10)
    m=(o==0)&(fl>0); o[m]=fl[m]
def show():
    from PIL import Image; ps=[({},0),(dict(A=(480,470),B=(560,440),tw=.2),0),(dict(A=(760,440),tw=1.,B=(470,470),lean=12,root=(20,0),wind=.6),0),(dict(B=(800,430),A=(330,500),tw=-.6,lean=9,wind=.6),0),(dict(hip=60,A=(560,800),tw=.9,lean=34,B=(420,470)),0),({},1),(dict(A=(760,440),tw=1.,B=(470,470),lean=12,ph=1.),1),(dict(A=(330,250),B=(560,250),tw=.0,lean=-6,ph=2.),1)]; o=Image.new('RGBA',(W*4,H*2),(122,100,112,255))
    for i,(p,m) in enumerate(ps): o.alpha_composite(Image.fromarray(V.rgba(picture(p,m))),(i%4*W,i//4*H))
    o.resize((W*8,H*4),0).convert('RGB').save('/tmp/k4/rig.png')
if __name__=='__main__': show()
