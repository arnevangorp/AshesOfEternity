"""Vorath as a puppet, cut out of the owner's drawing (star_look.py). Every part turns around its own joint at a large size, only the finished picture is made small. His arms are hidden in the
drawing, so they are made of the plates of his own legs. A pose is a handful of numbers; check() says what is wrong with one."""
import math,numpy as np,cv2
from scipy import ndimage as ndi
import star_look as V
S=V.S; SC=V.SC; pad_=lambda a:np.pad(a,((0,120),(0,60))); SRC,CLS=pad_(V.SRC),pad_(V.CLS); SH=SRC.shape; import star_boss_maps as VB; A0,C0,H0,T0,CG=VB.A0,VB.C0,VB.H0,VB.T0,VB.G0; G0=V.G0; Q=lambda x,y:np.array((x*SC[0],y*SC[1])); P=lambda *a:[tuple(Q(a[i],a[i+1])) for i in range(0,len(a),2)]
W,H=340,226; OX,OY=155,172; BW,BH=W*S,H*S; GX,GY=Q(600,1190)
def pm(p,sh=None): m=np.zeros(sh or SH,np.uint8); cv2.fillPoly(m,[np.round(np.array(p,float)).astype(np.int32)],1); return m>0
def cut(p,only=None): k=pm(p)&(SRC>0); k=k if only is None else k&only; return np.where(k,SRC,0).astype(np.uint8)
def biggest(o,n=1): lb,c=ndi.label(o>0); s=np.array(ndi.sum(o>0,lb,range(1,c+1))); o=o.copy(); o[~np.isin(lb,1+np.argsort(s)[::-1][:n])]=0; f=ndi.binary_fill_holes(o>0)&(o==0); o[f&(SRC>0)]=SRC[f&(SRC>0)]; return o
cl=(CLS>=C0)&(CLS<H0); T={}
T['cape']=cut(P(0,440,340,395,420,330,600,330,640,470,560,620,500,760,450,960,350,1130,0,1140),cl); T['back']=cut(P(470,820,750,820,935,985,840,1060,745,1110,480,1112),cl)
T['thl']=cut(P(405,735,600,735,592,860,540,930,400,930),~cl); T['shl']=biggest(cut(P(395,820,560,820,545,960,500,1225,330,1225,350,1090),~cl)); T['thr']=cut(P(720,690,870,690,868,900,730,900),~cl); T['shr']=biggest(cut(P(735,840,870,840,862,960,955,1180,705,1180,720,950),~cl))
T['skirt']=biggest(cut(P(470,440,700,440,705,700,650,775,415,775,465,640),(CLS<C0)|(CLS>=T0))); T['skirtr']=biggest(cut(P(765,455,815,560,890,830,780,770,770,620),CLS<C0)); T['tab']=biggest(cut(P(682,460,780,460,778,760,735,830,690,800),None)); T['tabl']=cut(P(640,740,735,740,735,1000,640,960),cl)
T['torso']=biggest(cut(P(555,225,745,232,800,300,800,475,590,475,550,400),(CLS<C0)|((CLS>=CG)&(CLS<H0)))); T['pl']=biggest(cut(P(368,185,615,195,612,330,580,470,520,440,470,370,370,320))); T['pr']=biggest(cut(P(735,240,835,300,835,395,745,400)))
T['open']=biggest(cut(P(135,190,280,190,300,330,215,330)),2); T['fist']=biggest(cut(P(938,255,1034,255,1034,355,938,355))); T['hair']=cut(P(290,85,590,85,600,215,540,240,400,310,290,310),(CLS>=H0)&(CLS<T0))
def ngon(o,p,c): cv2.fillPoly(o,[np.round(np.array(p,float)).astype(np.int32)],int(c))
T['mask']=V.MASK_; MJ=(T['mask'].shape[1]/2-4,T['mask'].shape[0]-20)
T['sword']=biggest(cut(P(850,440,846,370,900,372,962,372,962,212,955,180,960,140,1015,140,1022,212,1012,372,1070,372,1140,374,1140,500,1064,470,1050,1000,998,1170,948,1000,924,480))); GRIP=tuple(Q(985,310)); TIP=float(Q(0,1165)[1])
TONE=[1+int(np.argmin(((V.PAL1[1:V.K+1].astype(int)-V.hx(c))**2).sum(1))) for c in('100c26','2a2850','46427a','6a62a0','9a8ec0','d0c4e4')]
def limb(L,w0,w1,n,cuff=0.):
    """an arm of steel, laid flat: from (0,0) to (L,0). n plates that lie over each other like on his boots, light from above; cuff = a wide edge at the wrist"""
    hh=int(max(w0,w1))+26; X,Y=np.meshgrid(np.arange(int(L)+50)-25.,np.arange(2*hh)-float(hh)); t=np.clip(X/L,0,1); w=w0+(w1-w0)*t+np.sin(t*math.pi)*4; f=(X+10*(1-(Y/w)**2)+8)/(L+12)*n; k=np.clip(np.floor(f),0,n-1); u=f-k; w=w*(1.05-.13*u)
    if cuff: q=X>L-26; w=np.where(q,w1+cuff,w); u=np.where(q,(X-L+26)/40.,u)
    v=(Y/w+1)/2; o=np.digitize(v,(.10,.30,.62,.86)); o=np.array((5,4,3,2,1))[o]; o=np.where(u<.20,np.minimum(o+1,5),o); o=np.where(u>.80,np.maximum(o-2,0),o); m=(np.abs(Y)<w)&(X>-14)&(X<L+14); a=np.where(m,np.array(TONE)[o],0).astype(np.uint8); d=ndi.binary_dilation(m,iterations=5)&~m; a[d]=TONE[0]; return a,(25.,float(hh))
UA,LA=112.,116.
T['ua']=limb(UA,40.,34.,3); T['la']=limb(LA,36.,30.,3,14.)
kn=biggest(cut(P(455,790,560,742,596,828,530,885,470,860),CLS<C0)); T['elbow']=kn; KC=Q(526,820)
# where the joints are in the drawing
J=dict(pel=Q(690,470),sl=Q(470,300),sr=Q(785,345),neck=Q(612,235),hl=Q(520,745),kl=Q(480,850),fl=Q(420,1190),hr=Q(790,730),kr=Q(795,870),fr=Q(820,1165)); 
REST=dict(root=(0,0),lean=0.,head=0.,hip=0.,tw=0.,A=Q(215,300),B=Q(985,310),sw=90.,fl=Q(420,1190),fr=Q(820,1165),wind=0.,ph=0.,hand=1.,two=0.,knee=0.,halo=0.,scale=1.08)
def two(a,c,l1,l2,way):
    a,c=np.array(a,float),np.array(c,float); d=c-a; l=np.hypot(*d); mx=(l1+l2)*.995
    if l>mx: c=a+d*mx/l; d=c-a; l=mx
    l=max(l,abs(l1-l2)+2); k=(l1*l1-l2*l2+l*l)/(2*l); h=math.sqrt(max(0,l1*l1-k*k)); u=d/max(1e-6,np.hypot(*d)); n=np.array((-u[1],u[0]))*way; return a+u*k+n*h,c
ang=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); dist=lambda a,b:float(np.hypot(*(np.array(a)-b)))
def rot(p,c,a): s,k=math.sin(math.radians(a)),math.cos(math.radians(a)); x,y=p[0]-c[0],p[1]-c[1]; return np.array((c[0]+x*k-y*s,c[1]+x*s+y*k))
def solve(p):
    q={**REST,**p}; r=dict(q=q); hip=q['hip']; ll=(dist(J['hl'],J['kl']),dist(J['kl'],J['fl'])); lr=(dist(J['hr'],J['kr']),dist(J['kr'],J['fr']))
    for h,f,l in((J['hl'],q['fl'],ll),(J['hr'],q['fr'],lr)): m=sum(l)*.985; dx=f[0]-h[0]; hip=max(hip,f[1]-math.sqrt(max(0.,m*m-dx*dx))-h[1])
    pel=J['pel']+(0,hip); up=lambda pt:rot(np.array(pt)+(0,hip),pel,q['lean']); tw=q['tw']; r.update(hip=hip,pel=pel,up=up); r['sl']=up(J['sl']+np.array((90*max(0,tw),6*abs(tw)))); r['sr']=up(J['sr']+np.array((-70*max(0,tw)+26*max(0,-tw),0)))
    for k,s,h in(('l',r['sl'],q['A']),('r',r['sr'],q['B'])):
        h=np.array(h,float); d=h-s; l=max(1e-6,np.hypot(*d)); h=s+d/l*max(l,80.); u=(h-s)/np.hypot(*(h-s)); back=-1. if k=='l' else math.tanh((u[0]+.3)*4)
        def bend(h): el={w:two(s,h,UA,LA,w) for w in(1,-1)}; score=lambda e:(e[1]-s[1])+(e[0]-s[0])*back*.55; return el,math.tanh((score(el[1][0])-score(el[-1][0]))/110.)
        # while the elbow swings from one side to the other it points at you: the arm looks shorter, but never like a stump
        for _ in range(3): el,w=bend(h); l=np.hypot(*(h-s)); m=80+72*(1-min(1.,abs(w))**2); h=s+(h-s)/l*max(l,m)
        el,w=bend(h); r['h'+k]=el[1][1]; r['e'+k]=(el[1][0]+el[-1][0])/2+(el[1][0]-el[-1][0])/2*w
    for k,h,f,l,way in(('l',J['hl'],q['fl'],ll,1-2*min(1.,max(0.,q['knee']))),('r',J['hr'],q['fr'],lr,-1)): h=h+(0,hip); a,b=two(h,f,l[0],l[1],1),two(h,f,l[0],l[1],-1); r['k'+k]=(a[0]+b[0])/2+(a[0]-b[0])/2*way; r['f'+k]=a[1]; r['p'+k]=h
    return r
def tip(p):
    """grip and point of the sword in small pixels"""
    r=solve(p); q=r['q']; o=np.array((OX*S-GX+q['root'][0],OY*S-GY+q['root'][1])); g=grip(r)+o; a=math.radians(q['sw']); return tuple(g/S),tuple((g+np.array((math.cos(a),math.sin(a)))*(TIP-GRIP[1])*q['scale'])/S)
def picture(p,sky=False,trail=None,sword=True):
    r=solve(p); q=r['q']; o=np.zeros((BH,BW),np.uint8); over=np.zeros((BH,BW),np.uint8); late=[0]; tx,ty=OX*S-GX+q['root'][0],OY*S-GY+q['root'][1]; L=q['lean']; tw=q['tw']; up=r['up']; pel=r['pel']; ph=q['ph']
    def put(part,M):
        M=np.array(M,np.float64); M[0,2]+=tx; M[1,2]+=ty; a=cv2.warpAffine(part,M,(BW,BH),flags=cv2.INTER_NEAREST); m=a>0; o[m]=a[m]; over[m]=late[0]
    def turn(c,to,a,k=1.): t=math.radians(a); s,z=math.sin(t)*k,math.cos(t)*k; return [[z,-s,to[0]-(c[0]*z-c[1]*s)],[s,z,to[1]-(c[0]*s+c[1]*z)]]
    def cloth(part,top,amp,span=300.,ax=.8):
        h,w=part.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); t=np.clip((Y-top)/span,0,1); d=np.sin(ph-t*3.6+X*.004)*amp*t; return cv2.remap(part,X+(d*ax+q['wind']*70*t**1.4).astype(np.float32),Y+(d*.5+abs(q['wind'])*46*t**1.5).astype(np.float32),cv2.INTER_NEAREST)
    def lay(part,a,b,L_,k=1.):
        """a piece of armour from a to b: as long as it has to be, always equally thick"""
        o_,(cx,cy)=part; d=np.array(b)-a; l=max(1.,np.hypot(*d)); u=d/l; kx=l/L_; put(o_,[[u[0]*kx,-u[1]*k,a[0]-u[0]*kx*cx+u[1]*k*cy],[u[1]*kx,u[0]*k,a[1]-u[1]*kx*cx-u[0]*k*cy]])
    # ring over his head
    c=up(J['neck']+np.array((14,-138)))+(tx,ty); R=104
    cv2.ellipse(o,(int(c[0]),int(c[1])),(R,int(R*.92)),q['halo'],205,335,int(V.RING),8)
    for a,l in((270,32),(206,22),(334,22)):
        t=math.radians(a+q['halo']); x,y=c[0]+math.cos(t)*R,c[1]+math.sin(t)*R*.92; ngon(o,[(x-5,y-l),(x+5,y-l),(x+5,y+l),(x-5,y+l)],V.RINGW); ngon(o,[(x-13,y-4),(x+13,y-4),(x+13,y+4),(x-13,y+4)],V.RINGW)
    if trail: streak(o,trail)
    put(cloth(T['cape'],Q(0,430)[1],34,430.),turn(J['pel'],pel,L*.7)); put(cloth(T['back'],Q(0,840)[1],18,200.),turn(J['pel'],pel,L*.3))
    def arm(k,hand):
        s,e,h=r['s'+k],r['e'+k],r['h'+k]; f=ang(e,h); lay(T['ua'],s,e,UA); lay(T['la'],e,h,LA); w=(np.array(h)-e)/max(1.,np.hypot(*(np.array(h)-e))); d=np.array(e)-s; b=np.array((d[1],-d[0]))/max(1.,np.hypot(*d)); side=1 if (w@b)<0 else -1
        put(T['elbow'],turn(KC,np.array(e)+b*side*6,math.degrees(math.atan2(b[1]*side,b[0]*side))+60,.62)); hand(np.array(h)+w*12,f)
    def openhand(h,a): put(T['open'],turn(Q(240,300),h,a+126,1.25))
    def fist(h,a): put(T['fist'],turn(Q(985,305),h,q['sw']-90,1.22))
    sg=grip(r)
    def sw(): sword and put(T['sword'],turn(GRIP,sg,q['sw']-90,q['scale']))
    behind=tw<-.25
    if behind: arm('r',lambda h,a:(sw(),fist(h,a)))
    for k in('r','l'): put(T['th'+k],turn(J['h'+k],r['p'+k],ang(r['p'+k],r['k'+k])-ang(J['h'+k],J['k'+k]))); put(T['sh'+k],turn(J['k'+k],r['k'+k],ang(r['k'+k],r['f'+k])-ang(J['k'+k],J['f'+k])))
    put(cloth(T['tabl'],Q(0,740)[1],14,180.),turn(J['pel'],pel,L*.3)); put(T['skirtr'],turn(J['pel'],pel,L*.6)); put(T['torso'],turn(J['pel'],pel,L)); put(T['skirt'],turn(J['pel'],pel,L*.6)); put(cloth(T['tab'],Q(0,480)[1],10,230.),turn(J['pel'],pel,L*.4))
    n=up(J['neck']+np.array((40*max(0,tw),0))); ha=L*.4+q['head']; hx=T['hair']; hh,hw=hx.shape; Y,X=np.mgrid[0:hh,0:hw].astype(np.float32); t=np.clip((Q(580,0)[0]-X)/230.,0,1); hx=cv2.remap(hx,(X-q['wind']*20*t).astype(np.float32),(Y+np.sin(ph*1.1-t*3.2)*17*t).astype(np.float32),cv2.INTER_NEAREST)
    put(hx,turn(Q(588,190),n+np.array((4,-58)),ha,1.12)); late[0]=1
    if q['two']<.5: arm('l',openhand)
    put(T['pl'],turn(J['sl'],r['sl'],L+tw*8))
    if tw>.4: over[:]=0
    if not behind: arm('r',lambda h,a:(sw(),fist(h,a)))
    put(T['pr'],turn(J['sr'],r['sr'],L))
    if q['two']>=.5: arm('l',lambda h,a:put(T['fist'],turn(Q(985,305),h,q['sw']-90,1.18)))
    f=V.small(o); face(f,over,n+(tx,ty),ha); return np.where(f>0,f+(V.NC if sky else 0),0).astype(np.uint8)
FACE=V.MASK_[::S,::S]
def face(f,over,n,a):
    """the mask is put in at the end, pixel by pixel: its teeth have to stay clear. When he bows his head the rows move, they do not turn"""
    c=cv2.resize(over.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); h,w=FACE.shape; x0,y0=int(round(n[0]/S))-w//2,int(round(n[1]/S))-h+3; k=math.tan(math.radians(max(-24.,min(24.,a))))
    for y in range(h):
        dx=int(round(-(y-h+3)*k))
        for x in range(w):
            X_,Y_=x0+x+dx,y0+y
            if FACE[y,x] and 0<=X_<W and 0<=Y_<H and c[Y_,X_]<.5: f[Y_,X_]=FACE[y,x]
def grip(r): e,h=np.array(r['er']),np.array(r['hr']); return h+(h-e)/max(1.,np.hypot(*(h-e)))*12
def check(p):
    """what is wrong with a pose: an arm or a leg that is too long, an elbow or knee that is where it cannot be, a foot that lost the ground"""
    r=solve(p); b=[]
    for k in'lr':
        for a,c,l,n in(('s','e',UA,'upper arm'),('e','h',LA,'lower arm')): d=dist(r[a+k],r[c+k])/l; (d<.60 or d>1.12) and b.append(f'{n} {k} {d:.2f}')
        t,s=dist(J['h'+k],J['k'+k]),dist(J['k'+k],J['f'+k])
        for a,c,l,n in(('p','k',t,'thigh'),('k','f',s,'shin')): d=dist(r[a+k],r[c+k])/l; (d<.86 or d>1.10) and b.append(f'{n} {k} {d:.2f}')
        if r['k'+k][1]>r['f'+k][1]-30: b.append(f'knee {k} under the foot')
    return b
def streak(o,tr):
    """tr = (grip, point) of the last moments, in small pixels: a sickle of light behind the blade, thin where it is old"""
    n=len(tr); G_=np.array([a for a,_ in tr],float)*S; T_=np.array([b for _,b in tr],float)*S; u=np.linspace(0,1,n)[:,None]
    for w,a,c in((.50,0.,G0),(.38,.22,G0+1),(.23,.45,G0+2),(.10,.62,G0+3)):
        k=u[:,0]>=a; q=(u[k]-a)/(1-a); out=T_[k]; inn=T_[k]+(G_[k]-T_[k])*w*q**.8
        if k.sum()>1: ngon(o,np.concatenate([out,inn[::-1]]),c)
if __name__=='__main__':
    from PIL import Image; I=[]
    a=Q(*(600,300)); ps=[({},0),(dict(tw=.2,A=Q(640,560),B=Q(880,520),sw=-62,lean=4,hip=26),0),(dict(tw=-.4,B=Q(560,210),A=Q(700,420),sw=-150,lean=-9,hip=40,wind=-.4),0),(dict(tw=.9,B=Q(1010,640),A=Q(400,460),sw=30,lean=16,hip=70,wind=.9),0),(dict(A=Q(330,170),B=Q(960,420),sw=70,lean=-6,head=-8),0),(dict(B=Q(860,150),A=Q(800,240),sw=-92,two=1,lean=-8,hip=10),0),(dict(B=Q(960,700),A=Q(900,660),two=1,sw=82,lean=18,hip=90,wind=.6),0),({},1),(dict(tw=.9,B=Q(1010,640),A=Q(400,460),sw=30,lean=16,hip=70,wind=.9),1)]
    o=Image.new('RGB',(W*3,H*3),(40,40,70))
    for i,(p,s) in enumerate(ps): im=Image.fromarray(V.rgba(picture(p,s))); o.paste(im,(i%3*W,i//3*H),im)
    o.resize((W*6,H*6),0).save('/tmp/k4/srig.png')
