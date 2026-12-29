"""The Magma Knight in the pixels of the ogres (approved 2026-12-28). His body is the owner's own drawing (ConceptArt/Volacno/8e301a86), his wings are those of the owner's winged
guardian (e777) turned into fire, his sword is the owner's lava greatsword (Weapons/Volcano/99265c6c). Everything is first turned into a map of colour numbers at a large size;
the parts move there, and only the finished picture is made small. So the colours never flicker. Places are in the 1200-wide units of the drawing."""
import sys,os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H_,'..','art_pipeline')); _c=os.getcwd(); os.chdir(os.path.join(H_,'..','art_pipeline'))
import figs; from px import *; import numpy as np, cv2, math, ctypes, subprocess, tempfile
from PIL import Image; from scipy import ndimage as ndi
from paths import *
S=8; K=75*S/558.; GX,GY=405.,572.                       # GX,GY: the spot on the ground between his feet
W,H=250,158; OX,OY=125,126                              # size of a picture, and where that spot is in it
hx=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],np.uint8)
ST=[hx(c) for c in('241a2d','392a40','503e55','6b546d','87708a','a78f9e','cdb4b4')]; RD=[hx(c) for c in('35142a','531b2f','74262f','96322f','b8482f','da7038')]; FI=[hx(c) for c in('c8401e','f07a2a','ffb545','fff0b0')]
PAL=np.array([(0,0,0)]+ST+RD+FI,np.uint8); A0,R0,F0=1,8,14
C_='''void vote(int W,int H,int S,const unsigned char*a,const float*w,unsigned char*o){for(int y=0;y<H;y++)for(int x=0;x<W;x++){float c[32]={0};for(int j=0;j<S;j++)for(int i=0;i<S;i++){float d=(i-S*.5f+.5f)*(i-S*.5f+.5f)+(j-S*.5f+.5f)*(j-S*.5f+.5f);int k=a[(y*S+j)*W*S+x*S+i];c[k]+=w[k]/(1.f+d*.10f);}int b=0;for(int k=1;k<32;k++)if(c[k]>c[b])b=k;/* covered enough? */o[y*W+x]=b;}}'''
_d=tempfile.mkdtemp(); open(_d+'/v.c','w').write(C_); subprocess.check_call(['gcc','-O3','-march=native','-shared','-fPIC','-o',_d+'/v.so',_d+'/v.c']); LIB=ctypes.CDLL(_d+'/v.so'); WT=np.ones(32,np.float32); WT[F0:F0+4]=1.35
def small(a):
    o=np.zeros((H,W),np.uint8); a=np.ascontiguousarray(a); LIB.vote(W,H,S,a.ctypes.data_as(ctypes.c_void_p),WT.ctypes.data_as(ctypes.c_void_p),o.ctypes.data_as(ctypes.c_void_p)); return o
def rgba(o): q=np.zeros((*o.shape,4),np.uint8); q[...,:3]=PAL[o]; q[...,3]=(o>0)*255; return q
# --- the drawing as colour numbers -----------------------------------------------------
B0=(40.,0.); BW,BH=int(540*K),int(585*K)                                       # the sheet of parts: unit (40,0) is its corner
def P(*a): return [(a[i],a[i+1]) for i in range(0,len(a),2)]
def pm(p,sm=0):
    m=np.zeros((BH,BW),np.uint8); q=np.array([((x-B0[0])*K,(y-B0[1])*K) for x,y in p]); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],1,8,4); return m>0
PAUL1=P(178,228,192,180,208,136,240,106,262,96,300,92,362,122,378,138,378,166,345,172,318,186,272,212,232,232,224,246); PAUL2=P(443,166,443,135,432,120,440,106,490,98,520,135,524,216,505,212,488,186,470,166)
UA1=P(290,176,334,172,334,205,322,235,300,248,268,250,252,226,262,205); FA1=P(238,228,250,230,282,240,304,248,307,285,290,300,290,320,300,335,298,370,242,370,238,318,246,296)
UA2=P(456,176,494,170,504,205,504,240,494,256,470,262,455,236); FA2=P(462,256,478,250,498,248,500,234,516,228,526,245,526,268,534,300,542,318,542,370,494,370,494,322,500,300,468,278)
LEG1=P(300,398,316,384,350,370,366,386,378,406,372,428,366,462,350,492,336,520,338,575,240,575,250,545,258,512,284,490,284,460,279,442,284,416); LEG2=P(452,404,474,372,500,392,504,430,494,466,494,488,508,516,524,532,556,560,556,575,426,575,430,512,446,506,424,462,432,436,452,430)
HEAD=P(306,18,460,18,460,96,424,104,418,132,398,132,360,124,350,96,306,96); CROWN=P(349,0,419,0,419,48,413,59,356,59,349,48); LOIN=P(396,284,412,290,430,308,446,288,452,284,452,430,440,470,396,450)
CAPE=[P(262,175,340,166,300,205,246,240,236,300,214,360,240,366,270,372,322,440,285,490,250,545,0,600,0,100,150,150,205,170),P(322,436,350,460,358,470,430,470,436,520,400,545,330,520),P(492,374,560,370,560,520,500,510,486,440)]
INNER=[(P(232,170,500,150,506,300,512,420,520,470,508,488,498,474,486,492,470,480,452,494,430,478,412,512,396,500,380,518,364,494,340,506,318,484,296,502,272,488,250,506,238,480,214,470,206,400,214,320),1),(P(262,210,300,210,296,330,290,488,272,480,262,380),0),(P(330,240,420,200,440,300,430,470,410,490,400,400,380,480,352,470,350,340),0),(P(462,250,500,240,508,440,490,480,470,470),0)]
def load_parts():
    im=load('8e30'); f=1200./im.shape[1]; figs.F['q']=(*figs.F['magma_knight'][:3],134,44,*figs.F['magma_knight'][5:]); m=comps(figs.matte(im,figs.F['q'][5],close=figs.F['q'][6]),110); M=np.array([[f*K,0,-B0[0]*K],[0,f*K,-B0[1]*K]]); I=cv2.warpAffine(im,M,(BW,BH),flags=cv2.INTER_AREA); m=cv2.warpAffine(m.astype(np.uint8),M,(BW,BH),flags=0)>0
    x=cv2.bilateralFilter(I,9,28,7); x=cv2.GaussianBlur(x,(0,0),1.6); L=cv2.cvtColor(x.astype(np.float32)/255,cv2.COLOR_RGB2LAB)[...,0]; c=I.astype(int); on=m&~pm(CROWN)&(np.mgrid[0:BH,0:BW][1]<(560-B0[0])*K)
    cape=np.zeros_like(on); [cape.__ior__(pm(p)) for p in CAPE]; [cape.__iand__(~pm(p)) for p in(LEG1,LEG2,FA1,FA2)]; drape=pm(P(262,95,300,92,345,118,405,135,395,150,350,138,300,120,262,124,240,150,238,166,345,166,335,185,280,212,224,248,170,230))|pm(P(446,104,490,98,490,112,470,128,466,140,520,170,524,216,500,205,474,170,446,166)); red=on&(cape|drape|pm(LOIN)); hot=(c[...,0]-c[...,2]>105)&(c[...,1]>105)|(c[...,0]>235)&(c[...,1]>150)&(c[...,2]<120); fire=on&~red&hot; arm=on&~red&~fire; o=np.zeros((BH,BW),np.uint8)
    def q(M_,b,n,ps): t=np.percentile(L[M_],ps); o[M_]=b+np.digitize(L[M_],t)
    q(arm,A0,7,(13,34,58,78,92,98.5)); q(red&(cape|drape),R0,6,(12,32,56,79,94)); q(red&pm(LOIN),R0,6,(10,30,62,90,99)); g=c[...,1]; o[fire]=F0+np.digitize(g[fire],(120,165,215))
    Y=np.arange(BH)[:,None]/K*np.ones((1,BW)); h=on&(pm(P(300,18,346,18,362,92,300,98))|pm(P(429,18,462,18,462,98,415,92))); [o.__setitem__(h&(Y>=a)&(Y<b),F0+i) for i,(a,b) in enumerate(((74,99),(58,74),(42,58),(0,42)))]
    T={}; left=o.copy(); 
    def take(n,p): k=pm(p); q=np.where(k,left,0).astype(np.uint8); left[k]=0; T[n]=q
    take('head',HEAD); take('paul1',PAUL1); take('paul2',PAUL2); take('fa1',FA1); take('fa2',FA2); take('ua1',UA1); take('ua2',UA2); take('leg1',LEG1); take('leg2',LEG2); cp=np.zeros((BH,BW),np.uint8)
    for p,t in INNER: cp[pm(p)]=R0+t
    for x0,x1 in((224,232),(306,314),(442,450)): cp[pm(P(x0+8,250,x1+8,250,x1,470,x0-6,470))&(cp>0)]=R0
    k=cape&(left>0); cp[k]=left[k]; left[k]=0
    cp=np.where(ndi.binary_fill_holes(cp>0)&(cp==0),R0+1,cp).astype(np.uint8); T['cape']=cp; T['loin']=np.where(pm(LOIN)&(left>=R0)&(left<F0),left,0).astype(np.uint8)
    lp=pm(LOIN); b=left.copy(); b[lp&(b>=R0)&(b<F0)]=0; b=np.where(ndi.binary_fill_holes(b>0)&(b==0),A0,b); lb,n=ndi.label(b>0); s=ndi.sum(b>0,lb,range(1,n+1)); b[~np.isin(lb,1+np.where(np.array(s)>1500)[0])]=0; T['body']=b.astype(np.uint8)
    for n in('head','paul1','paul2','fa1','fa2','ua1','ua2','leg1','leg2'):
        a=T[n]; lb,k=ndi.label(a>0); s=np.array(ndi.sum(a>0,lb,range(1,k+1))); a[lb!=1+int(s.argmax())]=0; f_=ndi.binary_fill_holes(a>0)&(a==0); a[f_]=A0
    return T
def load_wing():
    im=load('e777'); f=1400./im.shape[1]; p=np.array(P(452,90,490,98,488,150,494,178,470,196,468,238,446,285,420,292,396,332,374,432,352,432,341,350,326,340,312,268),float)/f; m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[p.astype(np.int32)],1); on=(m>0)&(np.abs(im.astype(int)-im[5,5].astype(int)).sum(2)>70); on=ndi.binary_fill_holes(on); lb,n=ndi.label(on); s=ndi.sum(on,lb,range(1,n+1)); on=lb==1+int(np.argmax(s)); k=.92; ox,oy=300,80; sz=(int(210*k*K*f/f*1.),int(370*k*K)); M=np.array([[f*k*K,0,-ox*k*K],[0,f*k*K,-oy*k*K]]); I=cv2.warpAffine(im,M,sz,flags=cv2.INTER_AREA); on=cv2.warpAffine(on.astype(np.uint8),M,sz,flags=0)>0
    L=cv2.cvtColor(cv2.GaussianBlur(cv2.bilateralFilter(I,9,28,7),(0,0),1.3).astype(np.float32)/255,cv2.COLOR_RGB2LAB)[...,0]; c=I.astype(int); gold=on&(c[...,0]-c[...,2]>62); Y,X=np.mgrid[0:sz[1],0:sz[0]]; x=X/(k*K)+ox; y=Y/(k*K)+oy; g=np.clip(.62*(488-x)/170+.55*(y-100)/300,0,1.2); t=np.digitize(L,np.percentile(L[on&~gold],(14,40,72))); o=np.zeros(sz[::-1],np.uint8)
    LAD=[[1,1,2,3],[1,R0,R0+1,2],[R0,R0+1,R0+2,R0+3],[R0+1,R0+3,R0+4,F0],[R0+3,F0,F0+1,F0+1],[F0,F0+1,F0+2,F0+2],[F0+1,F0+2,F0+2,F0+3]]; z=np.clip((g*5.9+.45*np.sin(x*.21+y*.05)).astype(int),0,6); o[on]=np.array(LAD)[z[on],t[on]]; o[gold]=np.where(g[gold]<.5,A0+4,F0+1); return o,((486-ox)*k*K,(190-oy)*k*K)
def load_sword():
    im=np.array(Image.open(H_+'/../../ConceptArt/Weapons/Volcano/99265c6c-1ae4-4553-a9a6-77f0e9ba5b76.png').convert('RGB')); w=im.shape[1]; im=im[:,w*55//100:w*78//100]; m=np.abs(im.astype(int)-im[5,5].astype(int)).sum(2)>26; m=ndi.binary_closing(m,iterations=3); lb,n=ndi.label(m); m=ndi.binary_fill_holes(lb==1+int(np.argmax(ndi.sum(m,lb,range(1,n+1))))); ys,xs=np.where(m); im,m=im[ys.min():ys.max()+1,xs.min():xs.max()+1],m[ys.min():ys.max()+1,xs.min():xs.max()+1]; f=66.*S/m.shape[0]; I=cv2.resize(im,None,fx=f*1.12,fy=f,interpolation=cv2.INTER_AREA); m=cv2.resize(m.astype(np.uint8),I.shape[1::-1],interpolation=0)>0; c=I.astype(int); L=cv2.cvtColor(cv2.GaussianBlur(I,(0,0),1.2).astype(np.float32)/255,cv2.COLOR_RGB2LAB)[...,0]; hot=ndi.binary_dilation(m&(c[...,0]-c[...,2]>60),iterations=1)&m; o=np.zeros(m.shape,np.uint8); st=m&~hot; o[st]=A0+np.digitize(L[st],np.percentile(L[st],(10,40,74,92,99))); o[hot]=F0+np.digitize(L[hot],np.percentile(L[hot],(22,55,85))); return o
T=load_parts(); WING,WROOT=load_wing(); SW=load_sword(); os.chdir(_c)
TR={n:np.where(ndi.grey_dilation(np.where(a>=F0,a,0),size=(5,5))>0,np.clip(ndi.grey_dilation(np.where(a>=F0,a,0),size=(5,5))+1,0,F0+3),a).astype(np.uint8)*(a>0) for n,a in T.items() if n in('body','fa1','fa2','ua1','ua2','leg1','leg2')}
BOX={}
def bbox(a):
    k=id(a)
    if k not in BOX: ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; BOX[k]=(xs[0],ys[0],xs[-1]+1,ys[-1]+1)
    return BOX[k]
def stamp(out,a,M,fl=None):
    """M: from pixels of the part to pixels of the picture"""
    x0,y0,x1,y1=bbox(a); q=np.array([(x0,y0,1),(x1,y0,1),(x0,y1,1),(x1,y1,1)],float)@M.T; X0,Y0=np.maximum(0,np.floor(q.min(0)).astype(int)-1); X1,Y1=np.minimum((out.shape[1],out.shape[0]),np.ceil(q.max(0)).astype(int)+2)
    if X1<=X0 or Y1<=Y0: return
    N=M.copy(); N[:,2]-=(X0,Y0); b=cv2.warpAffine(a,N,(int(X1-X0),int(Y1-Y0)),flags=0); r=out[Y0:Y1,X0:X1]; np.copyto(r,b,where=b>0)
def aff(p,q,rot=0.,sx=1.,sy=1.): c,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot)); A=np.array([[c*sx,-s_*sy],[s_*sx,c*sy]]); return np.hstack([A,(np.array(q,float)-A@np.array(p,float))[:,None]])
def mul(A,B): return np.vstack([A,(0,0,1)])[:2].astype(float)@np.vstack([B,(0,0,1)])
U2S=np.array([[K,0,-B0[0]*K],[0,K,-B0[1]*K]]); S2U=np.array([[1/K,0,B0[0]],[0,1/K,B0[1]]]); U2O=np.array([[K,0,OX*S-GX*K],[0,K,OY*S-GY*K]]); app=lambda M,p:M@np.array((p[0],p[1],1.))
HIP,NECK=(405.,330.),(405.,150.); SH1,EL1,HA1=(305.,182.),(272.,248.),(264.,342.); SH2,EL2,HA2=(480.,180.),(491.,250.),(518.,342.); KN1,AN1,KN2,AN2=(336.,398.),(300.,528.),(478.,394.),(480.,520.); TH1,TH2=(352.,322.),(462.,322.)
REST=dict(x=0.,y=4.,rot=0.,head=0.,hx=-143.,hy=190.,az=-72.,el=-58.,two=0.,h2x=113.,h2y=190.,f1x=0.,f1y=0.,f2x=0.,f2y=0.,sq=1.,sw=0.,lift=0.,wave=0.,amp=9.,open=.55,flap=0.,rage=0.,hot=0.,jump=0.,tilt=0.,sword=1.,capek=1.,burn=0.)
def udir(p): a,e=math.radians(p['az']),math.radians(p['el']); return np.array((math.cos(e)*math.sin(a),-math.sin(e)*.95+math.cos(e)*math.cos(a)*.45)), math.cos(e)*math.cos(a)
def ik2(a,b,l1,l2,side):
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.hypot(*d); mx=(l1+l2)*1.06
    if L>mx: b=a+d*mx/L; d=b-a; L=mx
    k=max(1.,L/((l1+l2)*.999)); l1,l2=l1*k,l2*k; u=d/max(L,1e-6); x=(l1*l1-l2*l2+L*L)/(2*max(L,1e-6)); x=min(max(x,-l1),l1); h=math.sqrt(max(0.,l1*l1-x*x)); return a+u*x+np.array((-u[1],u[0]))*h*side,b
def bone(out,a,p0,p1,q0,q1,B=None):
    """a piece that ran from p0 to p1 now runs from q0 to q1"""
    d0,d1=np.array(p1)-p0,np.array(q1)-q0; r=math.degrees(math.atan2(d1[1],d1[0])-math.atan2(d0[1],d0[0])); k=np.hypot(*d1)/np.hypot(*d0); th=math.atan2(d0[1],d0[0]); R=lambda t:np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]]); A=R(math.radians(r))@R(th)@np.diag((k,1.))@R(-th); M=np.hstack([A,(np.array(q0)-A@np.array(p0))[:,None]]); stamp(out,a,mul(mul(U2O,M),S2U))
def solve(p):
    """where everything is, in units of the drawing"""
    J=p['jump']; Bm=mul(aff(HIP,(HIP[0]+p['x'],HIP[1]+p['y']-J),p['rot'],1.,p['sq']),np.eye(3)[:2]); nk=app(Bm,NECK); sh1,sh2=app(Bm,SH1),app(Bm,SH2); u,front=udir(p); h=nk+np.array((p['hx'],p['hy'])); l=lambda a,b:math.hypot(a[0]-b[0],a[1]-b[1]); el1,h1=ik2(sh1,h,l(SH1,EL1),l(EL1,HA1),1.); un=u/max(.05,np.hypot(*u)); h2=(1-p['two'])*(nk+np.array((p['h2x'],p['h2y'])))+p['two']*(h1-un*26*max(.5,np.hypot(*u))); el2,h2=ik2(sh2,h2,l(SH2,EL2),l(EL2,HA2),-1.); return dict(B=Bm,nk=nk,sh1=sh1,sh2=sh2,el1=el1,el2=el2,h1=h1,h2=h2,u=u,front=front)
def cape_warp(p):
    a=T['cape']; Y,X=np.mgrid[0:BH,0:BW].astype(np.float32); x=X/K+B0[0]; y=Y/K+B0[1]; t=np.clip((y-150)/400,0,1.2); w=np.clip((420-x)/300,.25,1.); dx=t**1.25*p['sw']*(.6+.4*w)+p['amp']*t*np.sin(p['wave']-t*4.6+x*.014)*(.5+w); dy=-t**1.3*(abs(p['sw'])*.28*w+p['lift']*w)+p['amp']*.45*t*np.cos(p['wave']-t*4+x*.018); return cv2.remap(a,((x-dx-B0[0])*K).astype(np.float32),((y-dy-B0[1])*K).astype(np.float32),0,borderMode=cv2.BORDER_CONSTANT)
def burning(c,k,ph):
    """the cape catches fire from below, with a bright edge that climbs up"""
    Y,X=np.mgrid[0:BH,0:BW].astype(np.float32); x=X/K+B0[0]; y=Y/K+B0[1]; h=(570-y)/410+.07*np.sin(x*.09+ph*2)+.05*np.sin(x*.23-ph*3); d=k*1.15-h; on=c>0; o=c.copy(); t=np.clip((d*9).astype(int),0,3); hot=on&(d>0); o[hot]=(F0+3-t)[hot]; dk=hot&(t==3)&(c<=R0+1); o[dk]=R0+3
    return o
def draw(p,trail=None):
    p={**REST,**p}; s=solve(p); out=np.zeros((H*S,W*S),np.uint8); B=s['B']; rg=p['rage']>.5; Q=lambda n:TR[n] if rg and n in TR else T[n]; BM=mul(mul(U2O,B),S2U)
    def sword():
        u=s['u']; L=max(.34,float(np.hypot(*u))); a=math.degrees(math.atan2(u[1],u[0]))+90; g=app(U2O,s['h1']); w=SW
        if p['hot']>.5: w=HOTSW
        M=aff((SW.shape[1]/2,SW.shape[0]*.80),g,a,1.,L); stamp(out,w,M)
    def smear():
        if not trail or len(trail)<2: return
        n=len(trail)-1; R1=SW.shape[0]*.80
        for i in range(n):
            (g0,u0),(g1,u1)=trail[i],trail[i+1]; g0,g1=app(U2O,g0),app(U2O,g1); k0,k1=i/n,(i+1)/n; lo=lambda k:R1*(.93-.62*k)
            for f0,f1,c in((0.,1.,0),(.42,1.,1),(.74,.96,2)):
                z=lambda k:lo(k)+(R1-lo(k))*f0; e=lambda k:lo(k)+(R1-lo(k))*f1; q=np.array([g0+u0*z(k0),g0+u0*e(k0),g1+u1*e(k1),g1+u1*z(k1)]); cv2.fillPoly(out,[np.round(q*16).astype(np.int32)],int(F0+min(3,int(k1*2.4)+c)),8,4)
    if rg and p['open']>-.5:
        for sd in(-1,1):
            o=p['open']; r=app(B,(405+sd*46,168)); rot=-24+44*o+p['flap']; sc=.92+.74*o; M=mul(aff(WROOT,app(U2O,r),rot if sd<0 else -rot,sc*(.58+.62*o)*(1 if sd<0 else -1),sc),np.eye(3)[:2]) if sd<0 else mul(aff((0,0),app(U2O,r),-rot),np.hstack([np.diag((-sc*(.58+.62*o),sc)),np.array([[WROOT[0]*sc*(.58+.62*o)],[-WROOT[1]*sc]])])); stamp(out,WING,M)
    elif p['capek']>.02:
        c=cape_warp(p); c=burning(c,p['burn'],p['wave']) if p['burn']>0 else c; M=mul(mul(U2O,mul(aff((405,150),app(B,(405,150)),p['rot']*.3,1.,p['capek']),np.eye(3)[:2])),S2U); BOX.pop(id(c),None); stamp(out,c,M); BOX.pop(id(c),None); g=int((OY+1)*S); 
        if p['jump']<=0: out[g:]=0
    if s['front']<-.25 and p['sword']: smear(); sword()
    for t_,kn,an,f,leg,hp,sd in((1,KN1,AN1,('f1x','f1y'),'leg1',TH1,1.),(2,KN2,AN2,('f2x','f2y'),'leg2',TH2,-1.)):
        h_=np.array(hp)+(p['x'],p['y']-p['jump']); a_=np.array(an)+(p[f[0]],p[f[1]]-p['jump']); l1,l2=np.hypot(kn[0]-hp[0],kn[1]-hp[1]),np.hypot(an[0]-kn[0],an[1]-kn[1]); k_,a2=ik2(h_,a_,l1,l2,sd); a2=a_ if True else a2; q0,q1=app(U2O,h_),app(U2O,k_); d=q1-q0; n_=np.array((-d[1],d[0]))/max(1,np.hypot(*d)); 
        for w_,c in((25,A0),(19,A0+1),(9,A0+2)): cv2.fillPoly(out,[np.round(np.array([q0-n_*w_*K,q0+n_*w_*K,q1+n_*w_*.8*K,q1-n_*w_*.8*K])*16).astype(np.int32)],int(c),8,4)
        bone(out,Q(leg),kn,an,k_,a_)
    def arm(i,front):
        a,b,c=(SH1,EL1,HA1) if i==1 else (SH2,EL2,HA2); bone(out,Q(f'ua{i}'),a,b,s[f'sh{i}'],s[f'el{i}']); 
    def fore(i): b,c=(EL1,HA1) if i==1 else (EL2,HA2); bone(out,Q(f'fa{i}'),b,c,s[f'el{i}'],s[f'h{i}'])
    arm(1,0); arm(2,0); stamp(out,Q('body'),BM); l_=T['loin']; stamp(out,l_,mul(mul(mul(U2O,B),aff((425,285),(425,285),p['tilt']-p['rot']*.8)),S2U)); hb=mul(B,aff((390,128),(390,128),p['head'])); 
    low=s['h1'][1]>s['nk'][1]-10
    stamp(out,T['head'],mul(mul(U2O,hb),S2U))
    if not low: [stamp(out,T[n],mul(mul(mul(U2O,B),aff(pv,pv,r)),S2U)) for n,pv,r in(('paul1',(362,150),np.clip((190-p['hy'])*.10,0,28)),('paul2',(452,146),-np.clip((190-(p['h2y'] if p['two']<.5 else p['hy']))*.08,0,22)))]
    if s['front']>=-.25 and p['sword'] and p['two']>.5: smear(); sword()
    fore(2)
    if s['front']>=-.25 and p['sword'] and p['two']<=.5: smear(); sword()
    fore(1)
    if low: [stamp(out,T[n],mul(mul(mul(U2O,B),aff(pv,pv,r)),S2U)) for n,pv,r in(('paul1',(362,150),np.clip((190-p['hy'])*.10,0,28)),('paul2',(452,146),-np.clip((190-(p['h2y'] if p['two']<.5 else p['hy']))*.08,0,22)))]
    return out
HOTSW=np.where(SW>=F0,F0+3,np.where(SW>0,np.clip(F0+(SW.astype(int)-A0)//2,F0,F0+2),0)).astype(np.uint8)
def tidy(o):
    """a pixel that stands all alone takes the colour of its neighbours"""
    n=np.stack([np.roll(o,s_,(0,1)) for s_ in((0,1),(0,-1),(1,0),(-1,0))]); on=o>0; lone=on&((n==o).sum(0)==0)&(o<F0); b=np.sort(n,0); r=np.where(b[1]==b[2],b[1],np.where(b[2]==b[3],b[2],np.where(b[0]==b[1],b[0],o))); o=np.where(lone&(r>0),r,o); gone=on&((n>0).sum(0)==0); o[gone]=0; return o.astype(np.uint8)
def picture(p,trail=None): return tidy(small(draw(p,trail)))
def trail_of(P_): return [(s['h1'],s['u']) for s in (solve({**REST,**p}) for p in P_)]
if __name__=='__main__':
    import time; t0=time.time(); side=dict(hx=-150,hy=60,az=-115,el=10,rot=-6,x=-14,y=18,h2x=70,h2y=120,f1x=-24,f2x=10,sw=30)
    cut=[dict(side,az=-115+i*30,hx=-150+i*34,hy=60+30*math.sin(i*.6),rot=-6+i*2,h2x=70+i*10,sw=30-i*22,x=-14+i*5) for i in range(7)]; L=[{},dict(rage=1,open=1.,hot=0)]
    I=[picture(p) for p in L]+[picture(cut[3],[tuple(z) for z in trail_of(cut[:4])]),picture(cut[6],[tuple(z) for z in trail_of(cut[2:])])]
    up=dict(hx=10,hy=-120,az=0,el=95,two=1,y=-4,rot=0); dn=dict(hx=0,hy=150,az=0,el=-25,two=1,y=46,f1x=-30,f2x=30,sw=0,lift=80); mid=[{k:up[k]+(dn.get(k,0)-up[k])*t for k in up}|dict(lift=60*t,f1x=-30*t,f2x=30*t) for t in(0,.25,.5,.75,1)]
    I+=[picture(up),picture(dn,[tuple(z) for z in trail_of(mid)]),picture(dict(rage=1,open=.15,y=52,two=1,hx=0,hy=90,az=0,el=-88,head=8,f1x=-20,f2x=20)),picture(dict(rage=1,open=.8,flap=14,jump=60,f1y=10,f2y=-14,hx=-120,hy=130,az=-60,el=-30))]
    print((time.time()-t0)/8); im=Image.new('RGBA',(W*4,H*2),(122,100,110,255)); [im.alpha_composite(Image.fromarray(rgba(o)),(i%2*W,i//2*H)) for i,o in enumerate([I[1],I[2],I[3],I[5]])]; im.crop((60,0,W*2-20,H*2)).resize(((W*2-80)*4,H*8),0).convert('RGB').save('/tmp/v3/m.png')
