"""The King of the Volcano as maps of colour numbers, in the style of Gorath and the Magma Knight: a little broader than the drawing, few tones, dark lines between the plates, no eyes.
The drawing is ConceptArt/Volcano_king.png. king_rig.py takes the maps apart and moves them."""
import os,math,numpy as np,cv2
from PIL import Image
from scipy import ndimage as ndi
import volcano_king as V0
SRC=V0.SRC; S=8; hx=lambda s:[int(s[i:i+2],16) for i in(0,2,4)]
ST=[hx(c) for c in('211a35','3a3050','584c6c','7d7090','a89ab2','d6cad2')]; RK=[hx(c) for c in('1b1530','2c2442','443859','635474','8a7a98','8a7a98')]; RD=[hx(c) for c in('35142a','5a1c30','8a2a30','b8432f','da6a38')]; FI=[hx(c) for c in('c8401e','f07a2a','ffb545','fff0b0')]
PAL=np.array([[0,0,0]]+ST+RK+RD+FI,np.uint8); A0,K0,R0,F0=1,7,13,18; NC=len(PAL)
def tone(L,m,sig,ps,med,lines=(82,88)):
    """a few clean tones: light against what is around it, small spots swept away"""
    w=cv2.GaussianBlur(m.astype(np.float32),(0,0),sig); b=cv2.GaussianBlur(np.where(m,L,0).astype(np.float32),(0,0),sig)/np.maximum(w,.05); g=cv2.GaussianBlur(L.astype(np.float32),(0,0),2.2); v=(g-b)*1.0+b*.42; t=np.percentile(v[m],ps); o=cv2.medianBlur(np.digitize(v,t).astype(np.uint8),med)
    f=cv2.GaussianBlur(np.where(m,L,b).astype(np.float32),(0,0),1.6); e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)); bh=cv2.morphologyEx(f,cv2.MORPH_CLOSE,e)-f; th=f-cv2.morphologyEx(f,cv2.MORPH_OPEN,e); n=len(ps)
    dk=ndi.binary_opening(m&(bh>np.percentile(bh[m],lines[0])),iterations=1); lt=ndi.binary_opening(m&(th>np.percentile(th[m],lines[1])),iterations=1); o[lt]=np.minimum(o[lt]+1,n-1 if n<5 else n); o[dk]=np.where(o[dk]>2,1,0); return o
SLIT=dict(front=[(218,100,6.4,1.7),(218,122,1.2,4)],side=[(55,102,5.4,1.7)],back=[],fight=[(327,180,6.6,1.7),(326,202,1.2,4)])
def load(tall=82,wide=1.20,legs=.85,med=13,ps=(18,44,75,91,97.8)):
    a=np.array(Image.open(SRC).convert('RGB')); d=np.abs(a.astype(int)-a[5,5]).sum(2); out={}
    for n,(x0,x1) in V0.PAN.items():
        im=a[10:770,x0:x1]; dd=d[10:770,x0:x1]; m=dd>17; m=ndi.binary_closing(m,iterations=3); m=ndi.binary_opening(m,iterations=1); lb,c=ndi.label(m); s=ndi.sum(m,lb,range(1,c+1)); m=lb==1+int(np.argmax(s)); m=ndi.binary_fill_holes(m); hole=ndi.binary_opening(dd<9,iterations=5)&m; lb,c=ndi.label(hole); s=np.array(ndi.sum(hole,lb,range(1,c+1))) if c else []; big=[i+1 for i,v in enumerate(s) if v>500]; m&=~ndi.binary_dilation(np.isin(lb,big),iterations=2) if big else True
        ys=np.where(m.any(1))[0]; y0,y1=ys[0],ys[-1]; full=722.
        # chunkier: a little wider, the legs a little shorter
        hip=(y0+(y1-y0)*(.50 if n!='fight' else .44)); H_=int(tall*S*(y1-y0)/full); 
        def yy(t): u=t*(1); h1=(hip-y0); h2=(y1-hip)*legs; tot=h1+h2; p=u*tot; return y0+(p if p<h1 else h1+(p-h1)/legs)
        k=tall*S/full*(1./(.5+.5*legs)); hh=int(((hip-y0)+(y1-hip)*legs)*k); pt=40; ph=S*3; mapy=np.array([yy(i/hh) for i in range(hh)],np.float32); ww=int(im.shape[1]*k*wide); mx,my=np.meshgrid((np.arange(ww)/(k*wide)).astype(np.float32),mapy); I=cv2.remap(cv2.GaussianBlur(im,(0,0),.7),mx,my,cv2.INTER_LINEAR); M=cv2.remap(m.astype(np.uint8),mx,my,cv2.INTER_NEAREST)>0
        P=lambda z:np.pad(z,((S*34,S-(hh+S*34)%S),(S*4,S*4+(S-(ww+S*8)%S)%S))+(((0,0),) if z.ndim==3 else ())); I,M=P(I),P(M)
        c=I.astype(int); r,g,b=c[...,0],c[...,1],c[...,2]; L=cv2.cvtColor(cv2.bilateralFilter(I,9,28,7).astype(np.float32)/255,cv2.COLOR_RGB2LAB)[...,0]; q=cv2.GaussianBlur(I,(0,0),2.4).astype(int); red=M&(q[...,0]-q[...,1]>42)&(q[...,0]-q[...,2]>30)&(q[...,1]<92); red=ndi.binary_closing(ndi.binary_opening(red,iterations=4),iterations=8)&M; lb,cn=ndi.label(red); s=np.array(ndi.sum(red,lb,range(1,cn+1))); red=np.isin(lb,1+np.where(s>1900)[0])
        hot=M&~ndi.binary_erosion(red,iterations=4)&(r>190)&(g>88)&(r-b>98); lb,cn=ndi.label(ndi.binary_dilation(hot,iterations=2)); sz=np.array(ndi.sum(hot,lb,range(1,cn+1))); cy=np.array(ndi.center_of_mass(hot,lb,range(1,cn+1)))[:,0]; hx_=S*34; hot=np.isin(lb,1+np.where((sz>40)&(cy>hx_+S*15)&(cy<hx_+hh-S*9))[0])&M
        sc=(k*wide,k); poly=lambda p:V0.poly(M.shape,[(S*4+x*S/(96*S/722.)*k*wide-V0.PAD*k*wide*0,0) for x,y in p]); rock=np.zeros_like(M)
        rp=dict(front=[(0,60),(150,60),(212,140),(226,205),(150,262),(0,290)],side=[(330-215,60),(330,60),(330,320),(240,270),(200,200)],back=[(200,60),(420,60),(420,330),(330,262),(222,205),(190,150)],fight=[(60,80),(262,60),(306,170),(320,262),(250,290),(60,300)])[n]
        pts=[]
        for x,y in rp: Y_=y-0; yv=np.interp(Y_,mapy,np.arange(hh)); pts.append((S*4+x*k*wide,S*34+yv))
        rock=V0.poly(M.shape,pts)&M&~red
        o=np.zeros(M.shape,np.uint8); arm=M&~red; ta=tone(L,arm,26,ps,med); tr=tone(L,rock,22,(24,60,86,97,99.9),med) if rock.any() else ta; o[arm]=A0+ta[arm]; o[rock]=K0+tr[rock]; tc=tone(L,red,24,(20,52,80,96),med); o[red]=R0+tc[red]; hd=ndi.binary_dilation(hot,iterations=2)&M; o[hd]=F0+1; o[hot]=F0+2; core=ndi.binary_erosion(hot,iterations=2); o[core]=F0+3
        for (ex,ey,ew,eh) in SLIT[n]: # the visor: dark, nobody sees what is in it
            X_=S*4+ex*k*wide; Y_=S*34+np.interp(ey,mapy,np.arange(hh)); q_=V0.poly(M.shape,[(X_-ew*S/2,Y_-eh*S/2),(X_+ew*S/2,Y_-eh*S/2),(X_+ew*S/2,Y_+eh*S/2),(X_-ew*S/2,Y_+eh*S/2)])&M; o[q_]=A0
        out[n]=o
    return out
WT=np.ones(NC); WT[F0:]=1.5; WT[A0]=1.12; WT[K0]=1.1
yy,xx=np.mgrid[0:S,0:S]; CW=1/(1+((xx-S/2+.5)**2+(yy-S/2+.5)**2)*.10)
def small(o,cover=.45):
    h,w=o.shape[0]//S,o.shape[1]//S; q=o[:h*S,:w*S].reshape(h,S,w,S).transpose(0,2,1,3).reshape(h*w,-1); acc=np.zeros((h*w,NC),np.float32); cw=CW.reshape(-1)
    for k in np.unique(o): acc[:,k]=((q==k)*cw).sum(1)*WT[k]
    acc[:,0]=0; b=np.where((q>0).sum(1)>=S*S*cover,acc.argmax(1),0).reshape(h,w); n=ndi.convolve((b>0).astype(int),[[0,1,0],[1,0,1],[0,1,0]],mode='constant'); b[n==0]=0; return b.astype(np.uint8)
def rgba(b): o=np.zeros((*b.shape,4),np.uint8); o[...,:3]=PAL[b]; o[...,3]=(b>0)*255; return o
if __name__=='__main__':
    ref=Image.open('/tmp/k4/cmp.png').convert('RGB'); ref=ref.resize((ref.width//4,ref.height//4),0); g=ref.crop((2,70,68,164)); mk=ref.crop((205,50,280,140)); o=Image.new('RGB',(520,2*130),(122,100,112)); o.paste(g,(4,30)); o.paste(mk,(72,34)); x=150
    for i,kw in enumerate((dict(tall=80,wide=1.18,legs=.86,med=13),dict(tall=82,wide=1.22,legs=.84,med=15,ps=(22,50,80,94,99)))):
        K=load(**kw); x=150
        for n in K: im=Image.fromarray(rgba(small(K[n]))); im=im.crop(im.getbbox()); o.paste(im,(x,i*130+124-im.height),im); x+=im.width+8
    o.resize((520*4,260*4),0).save('/tmp/k4/vk2.png')
