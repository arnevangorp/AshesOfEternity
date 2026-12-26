from paths import *
from px import *; from PIL import ImageDraw,ImageFont
OUT=CUT+'/items'
im=load('eb6c3'); L=lab(im)[...,0]; H,W=L.shape
reg=np.zeros((H,W),bool); reg[96:160,640:1062]=True; reg[148:268,455:1240]=True; reg[260:294,455:548]=True; reg[260:294,1140:1240]=True
reg[128:150,936:1062]=True; reg[96:132,936:1000]=False; reg[98:160,745:925]=True
bgL=cv2.GaussianBlur(cv2.erode(L,np.ones((41,41))),(0,0),15)
m=reg&(L>cv2.medianBlur(L.astype(np.uint8),5)*0+44); 
m2=np.zeros_like(m); m2[415:650,40:322]=L[415:650,40:322]>42
m=ndi.binary_dilation(m,np.ones((3,3)),5)&(reg|ndi.binary_dilation(reg,iterations=5)); m2=ndi.binary_dilation(m2,np.ones((3,3)),6)
keep=np.zeros_like(m); keep[254:400,775:905]=True; keep[0:128,700:996]=True; keep[98:160,745:925]=False
m&=~keep
out=cv2.inpaint(im,(m|m2).astype(np.uint8),9,cv2.INPAINT_TELEA)
# pixel-cluster grain so the repaired sky does not look smoother than the art around it
rs=np.random.RandomState(4); g=cv2.resize(rs.normal(0,1,(H//4+1,W//7+1)).astype(np.float32),(W,H),interpolation=0)
mm=m|m2; o=out.astype(np.float32); o[mm]+=(np.where(g>1.1,5,np.where(g<-1.1,-4,0))[...,None]*np.array([1,.9,1.15]))[mm]; out=np.clip(o,0,255).astype(np.uint8)
S=8; tw,th=640,360; big=cv2.resize(out,(tw*S,th*S),interpolation=0); full=np.ones(big.shape[:2],bool); p=Pal(big,full,110); r=down(p.idx(big).astype(np.int32),full,S,p,.1)
Image.fromarray(r[...,:3]).save(f'{OUT}/menu_background.png')
# title lettering
def letters(t,size,sp):
    ft=ImageFont.truetype(FONTS+'/cinzel-latin-700-normal.ttf',size); w=int(sum(ft.getlength(c)+sp for c in t)); I=Image.new('L',(w+8,size+14)); d=ImageDraw.Draw(I); d.fontmode='1'; x=3
    for c in t: d.text((x,0),c,font=ft,fill=255); x+=ft.getlength(c)+sp
    a=np.asarray(I)>0; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; return a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
def paint(a,seed):
    h,w=a.shape; o=np.zeros((h+3,w+3,4),np.uint8); rs=np.random.RandomState(seed); cols=np.array([(244,240,250),(228,220,240),(206,194,226),(178,164,206)])
    P=np.pad(a,((0,3),(0,3))); sh=np.zeros_like(P); sh[1:,1:]|=P[:-1,:-1]; sh[2:,1:]|=P[:-2,:-1]; o[sh]=(38,30,58,255)
    spk=np.kron(rs.rand((h+3)//2+1,(w+3)//2+1),np.ones((2,2)))[:h+3,:w+3]
    for y in range(h):
        for x in np.where(a[y])[0]:
            k=y/h*2.4+(spk[y,x]>.86)*.9+(0 if x==0 or a[y,x-1] else -.8); o[y,x,:3]=cols[int(np.clip(k,0,3))]; o[y,x,3]=255
    return o
t1=paint(letters('ASHES OF',17,2),1); t2=paint(letters('ETERNITY',46,1),2)
T=Image.new('RGBA',(320,90)); 
def cx(i,y): im_=Image.fromarray(i); T.alpha_composite(im_,((320-im_.width)//2,y))
cx(t1,0); cx(t2,17)
d=ImageDraw.Draw(T); w1=t1.shape[1]//2
for s in(-1,1):
    a=160+s*(w1+10); b=160+s*(w1+52); d.line([(a+s*4,7),(b,7)],fill=(200,190,220,255)); 
    for i,j in((0,0),(1,0),(-1,0),(0,1),(0,-1),(2,0),(-2,0)): T.putpixel((a+i,7+j),(236,230,246,255))
T=T.crop(T.getbbox()); T.save(f'{OUT}/title.png'); print(T.size)
P=Image.open(f'{OUT}/menu_background.png').convert('RGBA'); P.alpha_composite(T,(322-T.width//2,40)); P.resize((1280,720),0).convert('RGB').save(VIEW+'/m.png')
