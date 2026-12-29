"""Vorath, straight from the owner's drawing (ConceptArt/Undead_star_boss.png), in the pixels of the ogres (approved 2026-12-28: "good enough"). The drawing becomes a big map of colour numbers
(8 x 8 points for one pixel of the picture); star_rig.py moves the parts of that map, and only the finished picture is made small. So the colours never flicker."""
import os,sys,math,ctypes,subprocess,tempfile,numpy as np,cv2; from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE+'/../art_pipeline'); _c=os.getcwd(); os.chdir(HERE+'/../art_pipeline'); from px import lab,Pal,to_labc; os.chdir(_c)
import star_boss_maps as V
S=8; WIDE=1.18; TALL=94
def lift(I,g):
    L=lab(I); l=L[...,0]; L[...,0]=np.clip(l+g*np.exp(-((l-34)/20)**2)+np.clip(l-55,0,99)*.10-2,0,100); L[...,1:]*=1.06; return (np.clip(cv2.cvtColor(L.astype(np.float32),cv2.COLOR_LAB2RGB),0,1)*255).astype(np.uint8)
def load():
    a=np.array(Image.open(V.SRC).convert('RGB')); m=np.array(Image.open(V.MASK))>0; cls,sc=V.load(TALL,WIDE); H,W=cls.shape
    I=lift(cv2.pyrMeanShiftFiltering(cv2.bilateralFilter(a,9,34,7),6,16),9); I=cv2.resize(I,(W*2,H*2),interpolation=cv2.INTER_AREA)[::2,::2]; M=cv2.resize(m.astype(np.uint8),(W,H),interpolation=0)>0
    P=Pal(I[::2,::2],M[::2,::2],26); return np.where(M,P.idx(I)+1,0).astype(np.uint8),cls,sc,P.rgb
hx=lambda s:[int(s[i:i+2],16) for i in(0,2,4)]
SRC,CLS,SC,_rgb=load(); K=len(_rgb)
# extra colours: the mask, the ring, the light behind the sword
CC=dict(zip('0bcdepqw',range(K+1,K+9))); RING,RINGW=K+9,K+10; G0=K+11; DARK=K+15
PAL1=np.array([[0,0,0]]+[list(c) for c in _rgb]+[hx(c) for c in('120d26','5e5684','9088b0','c4bcd8','f2ecfc','7a2cd8','c060ff','ffe8ff','c678ff','f8e2ff','6a2cc8','a24cf0','d48cff','fbe6ff','0a0818')],np.uint8); NC=len(PAL1)
def sky(p):
    """the second half: he is the sky himself. What was steel goes dark violet, what was cloth burns"""
    L=lab(p[None].astype(np.uint8))[0]; l=L[:,0]; t=np.clip((l-6)/74.,0,1); st=np.abs(L[:,1])<16
    ramp=np.array([hx(c) for c in('0b0720','1d0f48','3a1a80','6a2cc8','a24cf0','d890ff','fff0ff')],float); x=t*(len(ramp)-1)*np.where(st,.82,1.18); x=np.clip(x,0,len(ramp)-1); i=np.minimum(x.astype(int),len(ramp)-2); return (ramp[i]+(ramp[i+1]-ramp[i])*(x-i)[:,None]).round().astype(np.uint8)
PAL2=PAL1.copy(); PAL2[1:K+1]=sky(PAL1[1:K+1]); teal=(PAL1[:,1]>150)&(PAL1[:,0]<130); PAL2[teal]=hx('ffd8ff'); PAL2[CC['b']]=hx('4a22a0'); PAL2[CC['c']]=hx('7a3ad8'); PAL2[CC['d']]=hx('b878ff'); PAL2[CC['p']]=hx('ffb8ff'); PAL2[CC['q']]=hx('ffffff')
PAL=np.concatenate([PAL1,PAL2]).astype(np.uint8); PAL[NC]=0         # number n + NC = the same thing in the second half
_L=to_labc(PAL1.astype(np.float32)); SIM=np.clip(1-np.sqrt(((_L[:,None]-_L[None])**2).sum(2))/14.,0,1).astype(np.float32); FAR=(np.sqrt(((_L[:,None]-_L[None])**2).sum(2))>9).astype(np.uint8)
C_='''#include <string.h>
void vote(int W,int H,int S,int N,const unsigned char*a,const float*g,const float*sim,const unsigned char*far,float cover,unsigned char*o){unsigned char*q=o+W*H;
for(int y=0;y<H;y++)for(int x=0;x<W;x++){float c[64]={0},t=0;int L[64],n=0;for(int j=0;j<S;j++)for(int i=0;i<S;i++){int k=a[(y*S+j)*W*S+x*S+i];if(k){if(c[k]==0)L[n++]=k;c[k]+=g[j*S+i];t+=g[j*S+i];}}
if(t<=cover){q[y*W+x]=0;continue;}float b=-1;int bk=0;for(int u=0;u<n;u++){float v=0;for(int w=0;w<n;w++)v+=c[L[w]]*sim[L[w]*N+L[u]];if(v>b){b=v;bk=L[u];}}q[y*W+x]=bk;}
memcpy(o,q,W*H);for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){int k=q[y*W+x];if(!k||k>KK)continue;int near=0,cnt[64]={0},m=0,mk=0;for(int j=-1;j<2;j++)for(int i=-1;i<2;i++)if(i||j){int z=q[(y+j)*W+x+i];if(z){near+=!far[k*N+z];if(++cnt[z]>m){m=cnt[z];mk=z;}}}if(!near&&m)o[y*W+x]=mk;else if(!m)o[y*W+x]=0;}}'''
_d=tempfile.mkdtemp(); open(_d+'/v.c','w').write(C_.replace('KK',str(K))); subprocess.check_call(['gcc','-O3','-march=native','-shared','-fPIC','-o',_d+'/v.so',_d+'/v.c']); LIB=ctypes.CDLL(_d+'/v.so'); _g=np.exp(-((np.arange(S)-(S-1)/2)/(S*.42))**2); _g=np.outer(_g,_g); _g=(_g/_g.sum()).astype(np.float32); PT=lambda a:a.ctypes.data_as(ctypes.c_void_p)
def small(a,cover=.46):
    h,w=a.shape[0]//S,a.shape[1]//S; o=np.zeros((2*h,w),np.uint8); a=np.ascontiguousarray(a); LIB.vote(w,h,S,NC,PT(a),PT(_g),PT(SIM),PT(FAR),ctypes.c_float(cover),PT(o)); return o[:h].copy()
def rgba(b): o=np.zeros((*b.shape,4),np.uint8); o[...,:3]=PAL[b]; o[...,3]=(b>0)*255; return o
FC=("....e....d......","...dd...ed...e..","...ddc..ed..ed..","..cdddeeeeddee..",".bcddeeeeeeeedd.",".bcddddeeeeeddd.",".b000dddeedd000.",".bcq000dded000d.",".bcpwq00dd0qwpc.",".bbcppc0cd0ppcc.","..bbccc000ccccb.","..b0ccccccccc0b.","..b00000000000b.","..c0d0d0d0d0d0b.","..cc00000000000.","...c0d0d0d0d0cb.","...bcd00000dcc..","....bcdddddcc...","......bcccb.....")
MASK_=np.array([[CC.get(c,0) for c in r] for r in FC],np.uint8).repeat(S,0).repeat(S,1)
