"""The shadow of the old Death: cut from the owner's own picture (ConceptArt/Cloak_of_death.png) and read point by point at the size of the ogres, like The Unclaimed. No black lines, few tones."""
import numpy as np,math,cv2,functools; from PIL import Image
from unclaimed_cut import R,stroke as _st; import unclaimed_cut as U
P_='/home/claude/proj/ConceptArt/Cloak_of_death.png'; K=2.5; W,H,GY,CX=304,192,164,152
SH=R('0b0918 141029 1f1940 2f2660 473a88 6b5bb4 a596dc'); PALE=R('2f2660 5a4c96 9384c8 cfc4ee ffffff')
@functools.lru_cache(1)
def cut():
    a=np.array(Image.open(P_).convert('RGB')); a=cv2.resize(a,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); e=(255*(a/255.)**.55).astype(np.uint8); m=np.full(a.shape[:2],cv2.GC_BGD,np.uint8)
    out=[(836,132),(880,160),(905,212),(932,246),(944,320),(952,400),(956,466),(940,480),(950,600),(966,706),(930,722),(880,748),(740,748),(740,700),(700,684),(600,706),(480,700),(400,680),(200,640),(100,580),(0,540),(0,270),(70,270),(110,320),(170,390),(220,450),(290,500),(390,520),(470,505),(530,470),(470,425),(530,400),(540,370),(620,345),(690,315),(745,285),(752,235),(795,205),(805,160)]
    inn=[(836,160),(862,185),(880,235),(910,260),(915,330),(900,480),(920,690),(850,730),(765,730),(765,560),(700,560),(600,610),(500,610),(380,590),(260,560),(160,500),(90,440),(60,360),(140,420),(210,480),(300,540),(400,560),(520,550),(620,500),(700,420),(760,330),(775,260),(812,220)]
    cv2.fillPoly(m,[np.array(out,np.int32)],cv2.GC_PR_FGD); cv2.fillPoly(m,[np.array(inn,np.int32)],cv2.GC_FGD); cv2.grabCut(e,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); k=((m==1)|(m==3)).astype(np.uint8)
    L=e@np.array([.3,.55,.15]); Y,X=np.mgrid[0:k.shape[0],0:k.shape[1]]; k[(Y>612)&(X<735)&(L>96)]=0; k[(Y>655+18*np.sin(X/17.)+14*np.sin(X/7.3))&(X<740)]=0; k[(L>104)&(Y>612)]=0; r=np.random.RandomState(4).rand(60)*34; k[X<30+r[(Y//13)%60]+np.abs(Y-420)*.12]=0; k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(k); k=(l==1+s[1:,4].argmax()).astype(np.uint8); l_=cv2.GaussianBlur(L.astype(np.float32),(0,0),2.); w=k.astype(np.float32); mu=cv2.GaussianBlur(l_*w,(0,0),55)/np.maximum(cv2.GaussianBlur(w,(0,0),55),1e-3); v=l_-mu; sd=np.sqrt(cv2.GaussianBlur(v*v*w,(0,0),70)/np.maximum(cv2.GaussianBlur(w,(0,0),70),1e-3)); v=np.clip(92+v/np.maximum(sd,4)*30,0,255); hood=((X-838)/34.)**2+((Y-228)/48.)**2<1; v[hood]=40; e=np.repeat(v[...,None],3,2).astype(np.uint8); return e,k
BODY=[(836,120),(890,150),(960,250),(970,480),(980,748),(735,748),(745,560),(742,420),(745,240),(790,190)]
CAPE=[(0,200),(760,200),(800,300),(790,470),(765,560),(760,748),(0,748)]
ARM=[(898,310),(938,310),(958,475),(918,480),(905,420)]
def piece(o,poly,at,to,p=5.8,rot=0.,flip=False,ramp=SH,sx=1.,lo=30,hi=150,gam=1.,dark=0.,wave=0.,ph=0.,wx=0.):
    a,k=cut(); pm=np.zeros(k.shape,np.uint8); cv2.fillPoly(pm,[np.array(poly,np.int32)],1); k=pm&k; y,x=np.mgrid[0:o.shape[0],0:o.shape[1]]; q=5; f=(np.arange(q)+.5)/q-.5; t=math.radians(rot); C=[];M=[]
    for v in f:
        for u in f:
            X,Y=x+u-to[0],y+v-to[1]; X,Y=X*math.cos(t)+Y*math.sin(t),-X*math.sin(t)+Y*math.cos(t); X=(X/sx)*(-1 if flip else 1)
            if wave: Y=Y+wave*np.sin(X*.055+ph)*np.clip(-X/60.,0,1.4)
            i,j=np.round(at[0]+X*p).astype(int),np.round(at[1]+Y*p).astype(int); ok=(i>=0)&(i<k.shape[1])&(j>=0)&(j<k.shape[0]); i,j=i*ok,j*ok; C.append(a[j,i]); M.append(k[j,i]*ok)
    L=np.array(C).astype(float)@np.array([.3,.55,.15]); M=np.array(M)>0; on=M.mean(0)>=.5; L[~M]=np.nan; import warnings; warnings.simplefilter('ignore'); l=np.nan_to_num(np.nanmedian(L,0)); g=np.clip((l-lo)/(hi-lo),0,1)**gam-dark; i=np.clip(g*len(ramp),0,len(ramp)-1).astype(int); o[on,:3]=ramp[i][on]; o[on,3]=255; return on
def edge(o,c=PALE[2],a=.6):
    """the light of the moon on its rim: only there, above and to the left"""
    m=o[...,3]>0; r=m&~np.roll(m,1,0); o[r,:3]=(o[r,:3]*(1-a)+np.array(c)*a).astype(np.uint8)
def scythe(o,a,b,size=1.,flip=1,glow=True):
    """the shadow of his scythe: pole from a (below) to b (top), hooked blade like in the picture"""
    U.HH,U.W=o.shape[:2]; a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.hypot(*(b-a)); n=np.array([-d[1],d[0]])*flip; m=_st(o,[tuple(a+(b-a)*t+n*1.5*math.sin(t*3.14)) for t in np.linspace(0,1,12)],2.4,2.4,SH[2:],3.,3)
    t=b+d*2; bl=[t-n*2,t+n*7*size+d*5*size,t+n*17*size+d*5*size,t+n*27*size-d*2*size,t+n*33*size-d*12*size]; _st(o,[tuple(v) for v in bl],7*size,1.,PALE[1:],2.4,5); _st(o,[tuple(b-d*2-n*3),tuple(b-d*2+n*4)],3,2,PALE,2,1)
    U.HH,U.W=128,176
REST=dict(cape=0.,ph=0.,rot=0.,hand=None,eyes=1,sink=0,lean=0,rise=0,kneel=0,cx=1.,sc=((CX+20,GY),(CX+34,64)),scs=1.,scf=1,cf=1.)
def picture(**k):
    P={**REST,**k}; o=np.zeros((H,W,4),np.uint8); cx=CX
    GR=GY; GY_=GY-int(P['rise'])+int(P['kneel']*20); piece(o,CAPE,(790,330),(cx-6,GY_-70),5.8,sx=P['cx'],rot=P['rot'],wave=3.+P['cape'],ph=P['ph'],lo=48,hi=190)
    if P['sc'] and not P['hand']: scythe(o,*P['sc'],P['scs'],P['scf'])
    piece(o,BODY,(850,742),(cx+P['lean'],GY_),5.8,rot=P['lean']*.6,lo=48,hi=178)
    if P['hand']:                                   # an arm that is lifted: his own sleeve, turned
        (x0,y0),(x1,y1)=(cx+9+P['lean'],GY_-76),P['hand']; U.HH,U.W=H,W; _st(o,[(x0,y0),((x0*2+x1)/3+1,(y0*2+y1)/3+4),((x0+x1*2)/3+1,(y0+y1*2)/3+3),(x1,y1)],17,9,SH[:5],2.0,4); d=(x1-x0,y1-y0); L_=math.hypot(*d); piece(o,ARM,(925,318),(x0+d[0]*.38,y0+d[1]*.38),155/(L_*.66),math.degrees(math.atan2(-d[0],d[1])),lo=48,hi=178,sx=1.5); _st(o,[(x1-3,y1+1),(x1,y1),(x1+4,y1-1)],5,4,PALE[1:4],2.2,2); U.HH,U.W=128,176; P['sc'] and scythe(o,*P['sc'],P['scs'],P['scf'])
    edge(o)
    if P['eyes']:
        hx,hy=cx+P['lean']*1.9-1,GY_-91
        for x,w in((hx-4,3),(hx+2,3)): x=int(x); o[hy:hy+1,x:x+w]=(*PALE[3],255); o[hy+1:hy+2,x+(x<hx):x+w-1+(x<hx)]=(*PALE[2],255)
    if P['kneel']: o[GY+1:]=0
    if P['sink']: k_=int(P['sink']); o=np.roll(o,k_,0); o[:k_]=0; o[GY+1:]=0
    return o
