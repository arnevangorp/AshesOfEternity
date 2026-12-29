"""The King of the Volcano in the pixels of the ogres (1 pixel = 2 game pixels). His body is the owner's own drawing (ConceptArt/Volcano_king.png, 2026-12-28): from the front, the side,
the back, and ready to fight. The drawing becomes a map of colour numbers at a large size and only the finished picture is made small. molten() is the second half of the fight:
the lava of the mountain has gone into him."""
import os,math,numpy as np,cv2
from PIL import Image
from scipy import ndimage as ndi
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=next(p for p in(f'{HERE}/../../ConceptArt/Volcano_king.png','/tmp/k4/king.png') if os.path.exists(p))
S=8; TALL=96; hx=lambda s:[int(s[i:i+2],16) for i in(0,2,4)]
ST=[hx(c) for c in('1f1826','34263a','4b3a4e','665064','85697a','a88a92','d0aea8')]          # his armour and the rock
RD=[hx(c) for c in('3a1426','5c1c2c','822833','a83a3c','cc5a48')]                             # the cloth
FI=[hx(c) for c in('b8361c','ee6a22','ffab3e','fff0a8')]                                      # lava, dark to white
OB=[hx(c) for c in('140f1a','231826','38232f','573440','7c4a4a')]                             # burnt black, second half
PAL=np.array([[0,0,0]]+ST+RD+FI+OB,np.uint8); A0,R0,F0,O0=1,8,13,17; NC=len(PAL)
PAN=dict(front=(30,432),side=(480,712),back=(750,1150),fight=(1176,1740)); PAD=60
ROCK=dict(front=[(0,20),(16,20),(27,28),(30,46),(18,54),(0,58)],side=[(33,20),(50,24),(50,60),(36,54),(38,44)],back=[(27,22),(60,22),(60,62),(44,52),(34,48),(27,40)],fight=[(0,20),(36,16),(42,36),(44,52),(34,56),(6,56),(0,50)])
HOT=dict(fight=[(66,62,13),(14,60,13),(12,42,12)])       # where the lava sits, small pixels
EYES=dict(front=[(35,29,2.),(38,29,2.)],side=[(14,29,2.)],back=[],fight=[(49,38,2.),(53,38,2.)])      # in small pixels: x, y, how wide
def load():
    a=np.array(Image.open(SRC).convert('RGB')); d=np.abs(a.astype(int)-a[5,5]).sum(2); out={}; k=TALL*S/722.
    for n,(x0,x1) in PAN.items():
        im=a[10:770,x0:x1]; m=d[10:770,x0:x1]>17; m=ndi.binary_closing(m,iterations=3); m=ndi.binary_opening(m,iterations=1); lb,c=ndi.label(m); s=ndi.sum(m,lb,range(1,c+1)); m=lb==1+int(np.argmax(s)); m=ndi.binary_fill_holes(m)
        hole=ndi.binary_opening(d[10:770,x0:x1]<9,iterations=5)&m; lb,c=ndi.label(hole); s=np.array(ndi.sum(hole,lb,range(1,c+1))) if c else []; big=[i+1 for i,v in enumerate(s) if v>500]; m&=~ndi.binary_dilation(np.isin(lb,big),iterations=2) if big else True
        f=lambda z,i:cv2.resize(np.pad(z,((PAD*2,8),(PAD,PAD))+(((0,0),) if z.ndim==3 else ()),mode='edge' if z.ndim==3 else 'constant'),None,fx=k,fy=k,interpolation=i); im=f(im,cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); m=f(m.astype(np.uint8),0)>0; h=(m.shape[0]+S-1)//S*S; w=(m.shape[1]+S-1)//S*S; im=np.pad(im,((0,h-m.shape[0]),(0,w-m.shape[1]),(0,0)),mode='edge'); m=np.pad(m,((0,h-m.shape[0]),(0,w-m.shape[1])))
        g=cv2.GaussianBlur(cv2.bilateralFilter(im,9,30,7),(0,0),2.4); L=cv2.cvtColor(g.astype(np.float32)/255,cv2.COLOR_RGB2LAB)[...,0]; c=im.astype(int); r,gr,b=c[...,0],c[...,1],c[...,2]; hot=m&(r>196)&(gr>92)&(r-b>104); lb,cn=ndi.label(ndi.binary_dilation(hot,iterations=2)); sz=np.array(ndi.sum(hot,lb,range(1,cn+1))); yy=np.array(ndi.center_of_mass(hot,lb,range(1,cn+1)))[:,0]/S; hot=np.isin(lb,1+np.where((sz>46)&(yy>31)&(yy<103))[0])&m; q=cv2.GaussianBlur(im,(0,0),2.).astype(int); red=m&(q[...,0]-q[...,1]>44)&(q[...,0]-q[...,2]>32)&(q[...,1]<92); red=ndi.binary_opening(red,iterations=3); red=ndi.binary_closing(red,iterations=6)&m; lb,cn=ndi.label(red); s=np.array(ndi.sum(red,lb,range(1,cn+1))); red=np.isin(lb,1+np.where(s>900)[0]); hot&=~ndi.binary_erosion(red,iterations=4); arm=m&~hot&~red; o=np.zeros(m.shape,np.uint8)
        t=lambda M,b0,ps:o.__setitem__(M,b0+np.digitize(L[M],np.percentile(L[M],ps))); rock=arm&poly(m.shape,[(x*S,y*S) for x,y in ROCK[n]]); t(arm&~rock,A0,(12,36,62,84,95,99.2)); t(rock,A0,(22,58,86,97,99.8,99.9)); t(red,R0,(14,42,74,95)); o[hot]=F0+np.digitize(gr[hot],(92,128,182)); [o.__setitem__((slice(int((y-1)*S),int((y+2)*S)),slice(int((x-.4)*S),int((x+w+.4)*S))),A0) for x,y,w in EYES[n]]; [o.__setitem__((slice(int(y*S),int((y+1)*S)),slice(int(x*S),int((x+w)*S))),F0+2) for x,y,w in EYES[n]]; out[n]=o
    return out
WT=np.ones(NC); WT[F0:F0+4]=1.7
def small(o,cover=.45):
    h,w=o.shape[0]//S,o.shape[1]//S; q=o[:h*S,:w*S].reshape(h,S,w,S).transpose(0,2,1,3).reshape(h*w,-1); acc=np.zeros((h*w,NC),np.float32)
    for k in np.unique(o): acc[:,k]=(q==k).sum(1)*WT[k]
    acc[:,0]=0; b=np.where((q>0).sum(1)>=S*S*cover,acc.argmax(1),0).reshape(h,w); n=ndi.convolve((b>0).astype(int),[[0,1,0],[1,0,1],[0,1,0]],mode='constant'); b[n==0]=0; return b.astype(np.uint8)
def rgba(b): o=np.zeros((*b.shape,4),np.uint8); o[...,:3]=PAL[b]; o[...,3]=(b>0)*255; return o
def poly(sh,p): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[np.round(np.array(p,float)).astype(np.int32)],1); return m>0
def noise(sh,sc,seed): r=np.random.RandomState(seed); q=r.rand(sh[0]//sc+3,sh[1]//sc+3).astype(np.float32); return cv2.resize(q,(sh[1]+sc,sh[0]+sc),interpolation=cv2.INTER_CUBIC)[:sh[0],:sh[1]]
def flame(fl,x,y,w,h,ph,lean=0.):
    """one tongue of fire from (x,y) up: wide below, a point above, in four hard colours. fl: a layer of its own, the hottest colour wins"""
    for c,f in((0,1.),(1,.74),(2,.48),(3,.24)):
        L_=[];R_=[]
        for i in range(17):
            t=i/16.; s=math.sin(ph+t*5.2)*w*.22*t; ww=w*.5*(.25+.75*f)*(1-t)**.7*(1+.30*math.sin(t*3.1)); yy=y-h*(.16+.84*f)*t; xx=x+lean*t*t*h+s; L_.append((xx-ww,yy)); R_.append((xx+ww,yy))
        m=poly(fl.shape,L_+R_[::-1]); fl[m&(fl<F0+c)]=F0+c
def molten(o,view,ph=0.):
    """arms, shoulders and feet are lava now, his armour is burnt black, the cloth burns, and the fire makes a crown"""
    H,W=o.shape; on=o>0; ys,xs=np.where(on); y0,y1=ys.min(),ys.max(); u=(y1-y0)/96.; Y,X=np.mgrid[0:H,0:W]; arm=(o>=A0)&(o<R0); red=(o>=R0)&(o<F0); hot=(o>=F0)&(o<O0); z=np.zeros_like(o); tone=o.astype(int)-A0
    v=(Y-y0)/float(y1-y0); hands=HOT.get(view,()); cx={'front':.49,'back':.47,'side':.45,'fight':.62}[view]; bx=xs.min()+(xs.max()-xs.min())*cx; hw=(xs.max()-xs.min())*.5; e=np.abs(X-bx)/hw
    heat=np.clip((e-.36)*2.0,0,1.1)*(v<.62)*(v>.09)+np.clip((v-.70)*2.6,0,.9); heat=np.maximum(heat,np.max([np.clip(1.25-np.hypot(X/S-a,Y/S-b)/r,0,1.) for a,b,r in hands],0)) if hands else heat; heat+=(noise(o.shape,40,3)-.5)*.75; heat=cv2.GaussianBlur(heat.astype(np.float32),(0,0),6)
    z[arm]=O0+np.clip(tone[arm]-1,0,4)                                  # black plates
    grow=cv2.distanceTransform((~hot).astype(np.uint8),cv2.DIST_L2,5); near=arm&(grow<2.+heat*13+0*u); z[near]=F0+np.clip(1+(1-grow[near]/(3.+heat[near]*14))*2.4,0,3).astype(int)
    lava=arm&(heat>.52)&(tone>=3); z[lava]=F0+np.clip((tone[lava]-3)+(heat[lava]>.8),0,3); edge=arm&(heat>.46)&~lava&(tone==2)&(z>=O0); z[edge]=F0
    z[hot]=np.clip(o[hot]+1+(grow[hot]<0),F0+1,F0+3); g=np.clip((v-.45)*2.6+(noise(o.shape,26,9)-.5)*.9,0,1.2); rt=o.astype(int)-R0; z[red]=np.where(g[red]>.62,F0+np.clip(rt[red]-1,0,3),np.where(g[red]>.34,np.where(rt[red]>=2,F0+np.clip(rt[red]-2,0,2),R0+rt[red]),R0+np.clip(rt[red],0,4)))
    # fire behind him: the crown, the shoulders, the ends of the cloth
    ex=dict(front=.52,side=.40,back=.47,fight=.605)[view]; hxp=xs.min()+(xs.max()-xs.min())*ex; hy=y0+13*u; fl=np.zeros_like(z)
    for i,(dx,w,h) in enumerate(((-7.5,5.,17),(-4.,6.,24),(0,7.5,32),(4.,6.,25),(7.5,5.,18))): flame(fl,hxp+dx*u,hy,w*u,h*u,ph+i*1.7,dx*.022)
    col=[int(np.argmax(on[:,x])) if on[:,x].any() else None for x in range(W)]
    for i,x in enumerate(np.linspace(xs.min()+3*u,xs.max()-3*u,15 if view!='side' else 7)):
        t=col[int(x)]
        if t is None or abs(x-hxp)<8*u or (t-y0)/float(y1-y0)>.50: continue
        flame(fl,x,t+4*u,(6.5+2.*math.sin(i*2.1))*u,(13+5*math.sin(i*1.3+ph))*u,ph+i*.9,.10*math.sin(i))
    return np.where(z>0,z,fl)
KING=load(); 
if __name__=='__main__':
    import sys; P1={n:small(KING[n]) for n in KING}; P2={n:small(molten(KING[n],n)) for n in KING}
    ims=[rgba(b) for P in(P1,P2) for b in P.values()]; w=sum(i.shape[1] for i in ims[:4]); h=max(i.shape[0] for i in ims); o=Image.new('RGBA',(w,h*2),(74,60,84,255)); x=0
    for i,im in enumerate(ims):
        if i==4: x=0
        o.alpha_composite(Image.fromarray(im),(x,(i//4+1)*h-im.shape[0])); x+=im.shape[1]
    o.convert('RGB').resize((o.width*5,o.height*5),0).save('/tmp/k4/king_all.png'); print(o.size)
