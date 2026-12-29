"""The one who gave Dray his power, as maps of colour numbers. After ConceptArt/Undead_star_boss.png, in the recipe of Gorath, the Magma Knight and the King of the Volcano: a little broader
than the drawing, few tones, dark lines between the plates. star_rig.py takes the map apart and moves it."""
import os,numpy as np,cv2
from PIL import Image
from scipy import ndimage as ndi
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=f'{HERE}/../../ConceptArt/Undead_star_boss.png'; MASK=f'{HERE}/star_parts/mask.png'; S=8; hx=lambda s:[int(s[i:i+2],16) for i in(0,2,4)]
ST=[hx(c) for c in('17142e','2b284a','46426c','6c6694','9b94b8','d2cae0')]; CL=[hx(c) for c in('160f2e','2c1a4c','4c2670','743494','a04cb4')]; GL=[hx(c) for c in('6a2cc8','a24cf0','d48cff','fbe6ff')]; HA=[hx(c) for c in('544e86','8c88c4','bcb8e8','ecebff')]; TE=[hx(c) for c in('1c8a98','4fe0dc','d8fffa')]
PAL=np.array([[0,0,0]]+ST+CL+GL+HA+TE,np.uint8); A0,C0,G0,H0,T0=1,7,12,16,20; NC=len(PAL)
P=lambda *a:[(a[i],a[i+1]) for i in range(0,len(a),2)]
HAIR=P(300,95,560,95,590,130,566,190,530,215,440,230,400,300,300,300); MASKF=P(574,112,660,100,668,222,610,222,570,176); BLADE=P(925,470,1068,470,1052,1000,998,1165,950,1000); HALO=P(450,0,750,0,750,190,668,190,660,100,574,108,540,130,450,140)
CLOTH=(P(0,470,300,410,370,270,600,270,600,430,540,560,470,740,430,960,340,1125,0,1135),P(680,455,780,455,775,760,735,1000,630,950),P(490,880,745,880,745,1110,490,1110),P(815,740,935,985,840,1045,800,820),P(755,330,835,330,835,392,755,392))
def make_mask():
    """cuts him out of the drawing, once; the result is kept beside the tools"""
    a=np.array(Image.open(SRC).convert('RGB')); h,w=a.shape[:2]; f=np.load('/tmp/k4/bossmask0.npy'); pm=lambda p:cv2.fillPoly(np.zeros((h,w),np.uint8),[np.array(p,np.int32)],1)>0
    r,g,b=[a[...,i].astype(int) for i in range(3)]; f|=pm(P(236,280,262,262,300,300,372,318,380,410,330,440,300,370,240,330))&~((b-r>45)&(r<40)); hair=pm(P(296,90,560,90,540,240,430,250,380,330,300,330))&(b>150)&(r>95)&(b-r<95); f|=ndi.binary_closing(hair,iterations=2)
    f&=~pm(P(150,1085,200,1085,200,1120,150,1120)); f&=~((np.mgrid[0:h,0:w][1]>1032)&(np.mgrid[0:h,0:w][0]>830)&(np.mgrid[0:h,0:w][0]<990)&(r<70)); f&=~(pm(P(955,200,972,200,972,262,955,262))|pm(P(1003,200,1020,200,1020,262,1003,262))); lb,n=ndi.label(f); s=np.array(ndi.sum(f,lb,range(1,n+1))); f=np.isin(lb,1+np.where(s>60)[0]); os.makedirs(os.path.dirname(MASK),exist_ok=True); Image.fromarray((f*255).astype(np.uint8)).save(MASK)
def tone(L,m,sig,ps,med,lines=(84,89)):
    w=cv2.GaussianBlur(m.astype(np.float32),(0,0),sig); b=cv2.GaussianBlur(np.where(m,L,0).astype(np.float32),(0,0),sig)/np.maximum(w,.05); g=cv2.GaussianBlur(L.astype(np.float32),(0,0),2.2); v=(g-b)+b*.5; t=np.percentile(v[m],ps); o=cv2.medianBlur(np.digitize(v,t).astype(np.uint8),med); n=len(ps)
    f=cv2.GaussianBlur(np.where(m,L,b).astype(np.float32),(0,0),1.6); e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)); bh=cv2.morphologyEx(f,cv2.MORPH_CLOSE,e)-f; th=f-cv2.morphologyEx(f,cv2.MORPH_OPEN,e); dk=ndi.binary_opening(m&(bh>np.percentile(bh[m],lines[0])),iterations=1); lt=ndi.binary_opening(m&(th>np.percentile(th[m],lines[1])),iterations=1); o[lt]=np.minimum(o[lt]+1,n); o[dk]=np.where(o[dk]>2,1,0); return o
def load(tall=94,wide=1.12,med=17):
    """the big map (S x S points for one pixel), and the scale from the drawing to it"""
    a=np.array(Image.open(SRC).convert('RGB')); m=np.array(Image.open(MASK))>0; y0,y1=100,1215; k=tall*S/(y1-y0); W,H=int(a.shape[1]*k*wide),int(a.shape[0]*k); I=cv2.resize(cv2.bilateralFilter(a,7,30,5),(W,H),interpolation=cv2.INTER_AREA); M=cv2.resize(m.astype(np.uint8),(W,H),interpolation=cv2.INTER_NEAREST)>0; sc=(k*wide,k)
    pm=lambda p:cv2.fillPoly(np.zeros((H,W),np.uint8),[np.round(np.array(p,float)*np.array(sc)).astype(np.int32)],1)>0
    r,g,b=[cv2.GaussianBlur(I,(0,0),1.6)[...,i].astype(int) for i in range(3)]; L=cv2.cvtColor(cv2.bilateralFilter(I,9,26,7).astype(np.float32)/255,cv2.COLOR_RGB2LAB)[...,0]; big=lambda q,n:(lambda lb,c:np.isin(lb,1+np.where(np.array(ndi.sum(q,lb,range(1,c+1)))>n)[0]))(*ndi.label(q))
    teal=M&(g>140)&(b>140)&(g-r>50); hair=M&pm(HAIR)&(b>105)&~teal; blade=M&pm(BLADE); halo=M&pm(HALO)&~hair; glow=M&~hair&(b>165)&(r-g>58)&(b-g>90); zone=np.zeros((H,W),bool)
    for p_ in CLOTH: zone|=pm(p_)
    glow&=zone|blade|halo|pm(P(660,230,720,230,720,300,660,300))|pm(P(940,140,1040,140,1040,470,940,470)); cloak=M&zone&~hair&~glow&~blade&(r-g>20)&(b-g>34); cloak=big(ndi.binary_closing(ndi.binary_opening(cloak,iterations=2),iterations=3),500)&M&~hair; void=M&~hair&~glow&~cloak&(r+g+b<120)&zone; void=big(ndi.binary_opening(void,iterations=2),900)
    o=np.zeros((H,W),np.uint8); st=M; t=tone(L,st,30,(20,48,74,91,97.8),med,(86,93)); o[st]=A0+t[st]; q=void; o[q]=C0+(L[q]>np.percentile(L[q],62)); t=tone(L,cloak,24,(22,54,82),med); o[cloak]=C0+1+t[cloak]; t=tone(L,glow,18,(30,72,94),7); o[glow]=G0+t[glow]; 
    if hair.any(): t=tone(L,hair,16,(20,52,84),7); o[hair]=H0+t[hair]
    q=blade&~glow; o[q]=C0+1+(L[q]>np.percentile(L[q],55))+(L[q]>np.percentile(L[q],88)); hole=M&(np.hypot((np.mgrid[0:H,0:W][1]/sc[0]-993),(np.mgrid[0:H,0:W][0]/sc[1]-646))<25); o[hole]=C0; q=halo&(o<H0); o[q]=np.where(L[q]>62,G0+2,G0+1); q=teal&(L>50); o[teal]=T0; o[q]=T0+1; o[teal&(L>86)]=T0+2
    f=M&pm(MASKF); t=np.digitize(L,(24,40,58,74)); o[f]=A0+1+t[f]; mouth=f&(r+g+b<130); o[mouth]=A0; eye=f&(b>150)&(r-g>40); o[ndi.binary_dilation(eye,iterations=2)&f]=G0+1; o[eye&(L>62)]=G0+3; return o,sc
WT=np.ones(NC); WT[G0:G0+4]=1.25; WT[A0]=1.10; WT[H0:]=1.2; WT[T0:]=1.6; yy,xx=np.mgrid[0:S,0:S]; CW=1/(1+((xx-S/2+.5)**2+(yy-S/2+.5)**2)*.10)
def small(o,cover=.45):
    h,w=o.shape[0]//S,o.shape[1]//S; q=o[:h*S,:w*S].reshape(h,S,w,S).transpose(0,2,1,3).reshape(h*w,-1); acc=np.zeros((h*w,max(NC,int(o.max())+1)),np.float32); cw=CW.reshape(-1); wt=np.ones(acc.shape[1]); wt[:NC]=WT
    for k in np.unique(o): acc[:,k]=((q==k)*cw).sum(1)*wt[k]
    acc[:,0]=0; b=np.where((q>0).sum(1)>=S*S*cover,acc.argmax(1),0).reshape(h,w); n=ndi.convolve((b>0).astype(int),[[0,1,0],[1,0,1],[0,1,0]],mode='constant'); b[n==0]=0; return b.astype(np.uint8)
def rgba(b,pal=None): p=PAL if pal is None else pal; o=np.zeros((*b.shape,4),np.uint8); o[...,:3]=p[b]; o[...,3]=(b>0)*255; return o
if __name__=='__main__':
    os.path.exists(MASK) or make_mask(); W=Image.new('RGB',(1500,620),(40,40,70)); x=4
    for kw in(dict(tall=92,wide=1.10,med=9),dict(tall=100,wide=1.16,med=13)): o,_=load(**kw); im=Image.fromarray(rgba(small(o))); im=im.crop(im.getbbox()); im=im.resize((im.width*5,im.height*5),0); W.paste(im,(x,10),im); x+=im.width+20
    W.save('/tmp/k4/star.png')
