"""Shared pixel helpers: cut a figure from concept art, downsample to real game pixels."""
from paths import *
import numpy as np, cv2, glob, os
from PIL import Image
from scipy import ndimage as ndi
ROOT=CONCEPT
def load(key):
    f=glob.glob(f'{ROOT}/**/{key}*.png',recursive=True)[0]
    return np.asarray(Image.open(f).convert('RGB')).copy()
def lab(rgb): return cv2.cvtColor(rgb.astype(np.float32)/255.,cv2.COLOR_RGB2LAB)
def matte(rgb,thr=7.5,shadow=True,close=17,hole=500):
    """mask of non-background. bg is a near-flat colour: model as heavy median of border-connected area."""
    L=lab(rgb); H,W=L.shape[:2]
    bg=np.concatenate([L[:12].reshape(-1,3),L[-12:].reshape(-1,3)]).mean(0) if True else 0
    d=np.sqrt(((L-bg)**2).sum(2))
    m=d>thr
    if shadow: # concept ground shadow: darker than bg, same hue, near figure base
        dl=L[...,0]-bg[0]; dc=np.sqrt(((L[...,1:]-bg[1:])**2).sum(2))
        yy=np.arange(H)[:,None]
        m&=~((dl<-3)&(dl>-16)&(dc<8)&(yy>H*0.85))
    m=ndi.binary_opening(m,np.ones((3,3)))
    if close:
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(close,close))
        p=np.pad(m.astype(np.uint8),close); p=cv2.morphologyEx(p,cv2.MORPH_CLOSE,k)[close:-close,close:-close]>0
        # only bridge into dark pixels, never into flat background far from the figure
        m=m|p
        inv,n=ndi.label(~m); a=ndi.sum(~m,inv,range(1,n+1)); small=np.zeros(n+1,bool); small[1:]=a<hole; m=m|small[inv]
    return m
def comps(m,minarea=60):
    lb,n=ndi.label(m,np.ones((3,3))); a=ndi.sum(m,lb,range(1,n+1))
    keep=np.zeros(n+1,bool); keep[1:]=a>=minarea
    return keep[lb]
def kmeans(px,k,seed=1):
    px=px.astype(np.float32)
    if len(px)>60000: px=px[np.random.RandomState(seed).choice(len(px),60000,False)]
    cv2.setRNGSeed(seed)
    _,_,c=cv2.kmeans(px,k,None,(3,30,0.5),2,cv2.KMEANS_PP_CENTERS); return c
def to_labc(c): return lab(c[None].astype(np.float32))[0]
class Pal:
    def __init__(s,rgb,mask,k=28):
        L=lab(rgb)[mask]; c=kmeans(L,k); s.L=c
        s.rgb=(np.clip(cv2.cvtColor(c[None].astype(np.float32),cv2.COLOR_LAB2RGB)[0],0,1)*255).round().astype(np.uint8)
    def idx(s,rgb):
        L=lab(rgb); sh=L.shape[:2]; L=L.reshape(-1,3); out=np.empty(len(L),np.int32)
        for i in range(0,len(L),200000):
            out[i:i+200000]=((L[i:i+200000,None]-s.L[None])**2).sum(2).argmin(1)
        return out.reshape(sh)
def down(idx,mask,S,pal,cover=0.5):
    """dominant-colour downsample by integer S with centre weighting."""
    H,W=idx.shape; h,w=H//S,W//S
    g=np.exp(-((np.arange(S)-(S-1)/2)/(S*0.42))**2); wgt=np.outer(g,g); wgt/=wgt.sum()
    i=idx[:h*S,:w*S].reshape(h,S,w,S).transpose(0,2,1,3).reshape(h*w,-1); m=mask[:h*S,:w*S].reshape(h,S,w,S).transpose(0,2,1,3).reshape(h*w,-1)
    ww=np.where(m,wgt.ravel()[None],0); K=len(pal.rgb); acc=np.zeros((h*w,K),np.float32)
    r=np.repeat(np.arange(h*w),S*S); acc=np.bincount(r*K+i.ravel(),weights=ww.ravel(),minlength=h*w*K).reshape(h*w,K).astype(np.float32)
    # merge support of similar colours so noise does not split votes
    D=np.sqrt(((pal.L[:,None]-pal.L[None])**2).sum(2)); sim=np.clip(1-D/14,0,1); vote=acc@sim*(acc>0)
    best=vote.argmax(1); a=ww.sum(1)>cover
    out=np.zeros((h*w,4),np.uint8); out[:,:3]=pal.rgb[best]; out[:,3]=np.where(a,255,0); out[~a]=0
    return out.reshape(h,w,4)
def sheet_view(ims,path,z=6,bg=(58,56,78),cols=None):
    ims=[Image.fromarray(i) if isinstance(i,np.ndarray) else i for i in ims]
    cols=cols or len(ims); rows=-(-len(ims)//cols); W=max(i.width for i in ims)+4; H=max(i.height for i in ims)+4
    S=Image.new('RGBA',(W*cols,H*rows),bg+(255,))
    for k,i in enumerate(ims): S.alpha_composite(i,(k%cols*W+2,k//cols*H+H-2-i.height))
    S=S.resize((S.width*z,S.height*z),0); S.convert('RGB').save(path); return S.size
