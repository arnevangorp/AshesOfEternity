"""original test-room art, drawn in the palette of the home-screen concept"""
from paths import *
import numpy as np, math, json
from PIL import Image
from scipy import ndimage as ndi
import cv2
from px import lab, sheet_view
OUT=CUT+'/items'; W,H=1120,720; rs=np.random.RandomState(11)
STONE=np.array([(24,21,36),(34,30,48),(44,39,60),(54,48,72),(65,58,85),(78,70,98),(94,84,114),(116,103,133),(146,130,158),(186,170,188)],np.uint8)
GRASS=np.array([(28,30,42),(38,42,52),(49,56,62),(62,72,70),(80,90,78),(104,110,86),(134,132,98)],np.uint8)
def noise(h,w,s,seed):
    r=np.random.RandomState(seed); a=r.rand(h//s+3,w//s+3).astype(np.float32); return cv2.resize(a,(w+2*s,h+2*s),interpolation=cv2.INTER_CUBIC)[s:s+h,s:s+w]
def fbm(h,w,s,seed): return (noise(h,w,s,seed)*.6+noise(h,w,max(2,s//2),seed+1)*.27+noise(h,w,max(2,s//4),seed+2)*.13)
def flags(h,w,rh,wmin,wmax,seed,tone):
    r=np.random.RandomState(seed); I=np.zeros((h,w),int); y=0; tn=noise(h,w,60,seed+9)
    while y<h:
        hh=rh+r.randint(-3,4); x=-r.randint(0,wmax)
        while x<w:
            ww=r.randint(wmin,wmax); a,b=max(0,x),min(w,x+ww); c,d=y,min(h,y+hh)
            if b>a and d>c:
                t=tone+int(round((tn[min(h-1,c),a]-.5)*2.4))+r.choice([-1,0,0,0,1]); I[c:d,a:b]=t
                I[c,a:b]=t+1; I[c:d,a]=np.maximum(I[c:d,a],t+1) if r.rand()<.6 else t
                if d-1>c: I[d-1,a:b]=t-2
                I[c:d,b-1]=t-2
                for (cy,cx) in((c,a),(c,b-1),(d-1,a),(d-1,b-1)):
                    if r.rand()<.5: I[cy,cx]=t-2
                if r.rand()<.2 and b-a>12 and d-c>9: # crack
                    px,py=a+r.randint(3,b-a-3),c+1
                    while py<d-1 and a<px<b-1:
                        I[py,px]=t-2; 
                        if px+1<b: I[py,px+1]=max(I[py,px+1],t)
                        py+=1; px+=r.choice([-1,0,0,1])
                for _ in range(r.randint(0,4)): # worn speckle clusters
                    sx,sy=r.randint(a,b),r.randint(c,d); I[sy:min(d-1,sy+r.randint(1,3)),sx:min(b-1,sx+r.randint(2,5))]=t+r.choice([-1,1])
            x+=ww
        y+=hh
    return I
F=flags(H,W,19,20,44,3,4)
yy,xx=np.mgrid[0:H,0:W]
# arena emblem: ring, crescent and four-pointed star, laid into the floor
cx,cy=720,420; e=np.hypot((xx-cx)/1.0,(yy-cy)/.70)
ring=(np.abs(e-176)<3)|(np.abs(e-162)<1.4)|(np.abs(e-96)<1.4)
u,v=(xx-cx),(yy-cy)/.70; star=(np.abs(u)**.62+np.abs(v)**.62)<(88**.62); core=(np.abs(u)**.62+np.abs(v)**.62)<(78**.62)
cres=(np.hypot(u,v)<62)&(np.hypot(u,v+20)>54)
tick=(e>162)&(e<176)&((np.degrees(np.arctan2(v,u))%15)<1.6)
wear=fbm(H,W,14,50)>.33
F=np.where(e<160,F-0,F); F=np.where((star&~core)&wear,np.maximum(F,6),F); F=np.where(core,F-1,F); F=np.where(cres&wear,7,F); F=np.where((ring|tick)&wear,7,F)
F=np.where(ndi.shift((ring).astype(float),(1,0),order=0)>0,np.where(ring&wear,F,np.minimum(F,2)),F)
rgb=STONE[np.clip(F,1,9)]
# overgrowth
g=fbm(H,W,64,77)+.28*np.clip((np.abs(xx-W/2)/(W/2))**3,0,1)+.22*np.clip(((yy-130)/(H-130))**6,0,1)-.25*np.exp(-(e/190)**4)
G=g>.66; G=ndi.binary_opening(G,np.ones((3,3))); G=ndi.binary_fill_holes(G); tex=fbm(H,W,7,90); gi=np.clip((2.0+(tex-.5)*7).round(),1,4).astype(int)
edge=G&~ndi.binary_erosion(G,np.ones((3,3)),2); gi=np.where(edge&(rs.rand(H,W)<.8),np.minimum(gi+1,4),gi)
rgb=np.where(G[...,None],GRASS[gi],rgb); low=ndi.binary_dilation(G,np.array([[0,0,0],[0,1,0],[0,1,0]]),1)&~G; rgb[low]=STONE[1]
tuft=np.argwhere(ndi.binary_erosion(G,np.ones((3,3)),3)&(rs.rand(H,W)<.006))
for y,x in tuft:
    for dx,l in((-1,2),(0,4),(1,3)): 
        if 0<x+dx<W: rgb[max(0,y-l):y,x+dx]=GRASS[4 if dx else 5]
moss=(~G)&(F<=2)&(fbm(H,W,30,120)>.52); rgb[moss]=GRASS[2]
fl=np.argwhere(ndi.binary_erosion(G,np.ones((3,3)),2)&(rs.rand(H,W)<.0007))
for y,x in fl:
    c=[(226,214,240),(178,156,214),(206,190,232)][rs.randint(3)]
    if 2<x<W-2 and 2<y<H-2: rgb[y,x-1:x+2]=c; rgb[y-1,x]=c; rgb[y+1,x]=c; rgb[y,x]=(230,190,130)
for _ in range(130): # fallen petals
    y,x=rs.randint(130,H-10),rs.randint(30,W-30); rgb[y,x:x+2]=(168,150,192); 
# shade toward walls
sh=np.zeros((H,W)); sh+=np.clip((165-yy)/50,0,1)*1.6
def dark(a,k): return (a*(1-k)+np.array([20,17,34])*k)
q=np.clip(np.floor(sh*3)/3*.32,0,.6)[...,None]; rgb=dark(rgb.astype(float),q).astype(np.uint8)
# back wall -------------------------------------------------------------
WT=114; sky=np.zeros((WT+8,W,3),np.uint8); ramp=np.array([(30,27,48),(38,34,60),(50,44,76),(66,58,96),(86,76,120)],np.uint8); m=fbm(WT+8,W,46,200)+np.linspace(-.2,.35,WT+8)[:,None]; sky[:]=ramp[np.clip((m*5-1).astype(int),0,4)]
wall=STONE[np.clip(flags(WT,W,13,18,36,5,5),1,9)]
top=np.full(W,34); x=0
while x<W: w=rs.randint(16,60); top[x:x+w]=rs.choice([20,26,32,38,46,30]); x+=w
top[560:880]=np.minimum(top[560:880],24)
wy=np.arange(WT)[:,None]; wm=wy>=top[None]; cap=(wy>=top[None])&(wy<top[None]+3); wall[cap]=STONE[8]; cap2=(wy==top[None]+3); wall[cap2]=STONE[3]
base=sky[:WT].copy(); base[wm]=wall[wm]
for ax in(110,300,470,720,970): # gothic arches
    big=ax==720; aw,ah=(34,72) if big else (20,50); by=WT-8
    X=np.abs(np.arange(W)-ax)[None]; Y=wy; arch=(X<aw)&(Y<by)&(Y>by-ah)&((Y>by-ah*.55)|(np.hypot((X+aw*.35)/(aw*1.35),(Y-(by-ah*.55))/(ah*.45))<1)); rim=ndi.binary_dilation(arch,np.ones((3,3)),4)&~arch&(Y<WT-2); base[rim]=STONE[7]; r2=ndi.binary_dilation(arch,np.ones((3,3)),1)&~arch&(Y<WT-2); base[r2]=STONE[2]
    gl=fbm(WT,W,18,300+ax)*.5+(Y/by)*.75; vio=np.array([(40,30,66),(62,46,98),(92,70,138),(136,108,184),(188,164,224)],np.uint8); base[arch]=vio[np.clip((gl*4.2-.9).astype(int),0,4)][arch]
    mull=arch&((X<1)|((Y-(by-ah*.55)).astype(int)%18==0)); base[mull]=STONE[2]
base[WT-5:WT]=STONE[2]; base[WT-7:WT-5]=STONE[7]
iv=(fbm(WT,W,22,400)-np.linspace(0,.35,WT)[:,None]>.52)&wm; it=fbm(WT,W,5,410); base[iv]=GRASS[np.clip((it*6).astype(int),1,4)][iv]; bl=iv&(rs.rand(WT,W)<.02); base[ndi.binary_dilation(bl,np.ones((2,2)))]=(196,176,224)
rgb[:WT]=base; rgb[WT:WT+6]=dark(rgb[WT:WT+6].astype(float),.45).astype(np.uint8)
# side and front parapets, then mist
def para(x0,x1,y0,y1,seed):
    t=STONE[np.clip(flags(y1-y0,x1-x0,16,14,30,seed,6),2,9)]; rgb[y0:y1,x0:x1]=t
para(18,34,WT,H-22,21); para(W-34,W-18,WT,H-22,22); para(18,W-18,H-34,H-20,23); rgb[H-20:H-8,18:W-18]=STONE[np.clip(flags(12,W-36,12,16,30,24,3),1,9)]
rgb[WT:H-34,34:37]=STONE[1]; 
void=np.zeros((H,W),bool); void[WT:,:18]=void[WT:,W-18:]=True; void[H-8:]=True; vm=ramp[np.clip((fbm(H,W,30,500)*4.5-1).astype(int),0,3)]; rgb[void]=vm[void]
Image.fromarray(rgb).save(f'{OUT}/room_floor.png')
# low broken wall between rest area and arena -> separate y-sorted sprites
def low_wall(w,h,seed):
    t=STONE[np.clip(flags(h,w,12,14,28,seed,5),1,9)]; o=np.zeros((h+10,w,4),np.uint8); r=np.random.RandomState(seed); tp=np.zeros(w,int); x=0
    while x<w: k=r.randint(8,20); tp[x:x+k]=r.choice([0,3,6,2]); x+=k
    for x in range(w): o[10+tp[x]:h+10,x,:3]=t[tp[x]:,x]; o[tp[x]:10+tp[x],x,:3]=STONE[7]; o[tp[x],x,:3]=STONE[9]; o[tp[x]+9,x,:3]=STONE[3]; o[tp[x]:,x,3]=255
    return o
Image.fromarray(low_wall(96,20,31)).save(f'{OUT}/prop_low_wall_a.png'); Image.fromarray(low_wall(60,16,32)).save(f'{OUT}/prop_low_wall_b.png')
# props lifted from the home-screen concept at game density --------------------
bg=np.asarray(Image.open(f'{OUT}/menu_background.png').convert('RGB'))
def crop(n,poly):
    m=np.zeros(bg.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(poly,np.int32)],1); ys,xs=np.where(m); a=np.dstack([bg,m*255])[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8); a[a[...,3]==0]=0; Image.fromarray(a).save(f'{OUT}/{n}.png'); return a
props=[crop('prop_pillar',[(110,248),(124,245),(157,246),(159,257),(154,262),(153,299),(155,311),(113,311),(113,262),(110,259)]),crop('prop_post_a',[(202,297),(205,296),(219,297),(222,300),(222,333),(202,333)]),crop('prop_post_b',[(167,282),(179,281),(185,286),(185,309),(167,310)])]
Lb=lab(bg)[...,0]
def lily(n,b,t=60):
    x0,y0,x1,y1=b; m=Lb[y0:y1,x0:x1]>t; m=ndi.binary_closing(m,np.ones((3,3))); lb,k=ndi.label(m,np.ones((3,3))); s=ndi.sum(m,lb,range(1,k+1)); m=lb==1+int(np.argmax(s)); h,w=m.shape; o=np.zeros((h+7,w,4),np.uint8); o[:h][m]=np.dstack([bg[y0:y1,x0:x1],np.full((h,w),255,np.uint8)])[m]
    c=w//2
    for y in range(h//2,h+7):
        if o[y,c,3]==0: o[y,c]=(*GRASS[3],255)
        if y>h: 
            for s_ in(-1,1): 
                xk=c+s_*(h+8-y); 
                if 0<=xk<w: o[y,xk]=(*GRASS[4],255)
    ys=np.where(o[...,3].any(1))[0]; o=o[ys[0]:]; Image.fromarray(o).save(f'{OUT}/{n}.png'); return o
props+=[lily('prop_lily_a',(32,263,55,280)),lily('prop_lily_b',(57,281,70,294)),lily('prop_lily_c',(95,289,112,303)),lily('prop_lily_d',(106,336,132,356))]
# brazier, shrine, dummy, pedestal: small original props
def canvas(w,h): return np.zeros((h,w,4),np.uint8)
def rect(o,x0,y0,x1,y1,c): o[y0:y1,x0:x1,:3]=c; o[y0:y1,x0:x1,3]=255
S_=STONE
b=canvas(24,30); rect(b,9,12,15,26,S_[4]); rect(b,9,12,11,26,S_[6]); rect(b,5,25,19,29,S_[5]); rect(b,5,25,19,26,S_[8]); rect(b,3,6,21,13,S_[5]); rect(b,2,5,22,8,S_[7]); rect(b,2,5,22,6,S_[9]); rect(b,4,12,20,13,S_[2]); rect(b,5,6,19,7,(90,40,44)); Image.fromarray(b).save(f'{OUT}/prop_brazier.png')
p=canvas(26,20); rect(p,4,6,22,18,S_[5]); rect(p,4,6,7,18,S_[6]); rect(p,2,3,24,7,S_[7]); rect(p,2,3,24,4,S_[9]); rect(p,2,17,24,20,S_[6]); rect(p,2,17,24,18,S_[8]); rect(p,4,7,22,8,S_[2]); Image.fromarray(p).save(f'{OUT}/prop_pedestal.png')
s=canvas(44,46); Y,X=np.mgrid[0:46,0:44]; bowl=((X-22)/20.)**2+((Y-30)/9.)**2<1; s[bowl]=(*S_[5],255); wt=((X-22)/16.)**2+((Y-28)/6.)**2<1; s[wt]=(70,122,140,255); wt2=((X-20)/10.)**2+((Y-27)/3.)**2<1; s[wt2]=(122,178,190,255); rim=bowl&~(((X-22)/18.)**2+((Y-29)/7.6)**2<1); s[rim]=(*S_[8],255); low_=(((X-22)/20.)**2+((Y-34)/9.)**2<1)&~bowl; s[low_]=(*S_[3],255)
l=props[-1]; s2=s.copy(); hh,ww=l.shape[:2]; oy,ox=max(0,27-hh),22-ww//2; mm=l[...,3]>0; s2[oy:oy+hh,ox:ox+ww][mm]=l[mm]; Image.fromarray(s2).save(f'{OUT}/prop_shrine.png')
props+=[b,p,s2,low_wall(96,20,31)]
# training dummy frames: idle, hit-left, hit-right, slumped
def dummy(l,slump=0):
    o=canvas(48,60); C=[(70,50,52),(98,72,68),(134,102,88),(176,142,114)]; 
    for y in range(60):
        k=l*(1-y/56.); dx=int(round(k)); yy_=y+(slump*8 if y<40 else 0)
        def r(x0,x1,c):
            if yy_<60: o[yy_,x0+dx:x1+dx,:3]=c; o[yy_,x0+dx:x1+dx,3]=255
        if 40<=y<56: r(22,26,C[0]); r(22,23,C[2])
        if 54<=y<58: r(15,33,C[1])
        if 20<=y<42: r(16,32,C[2]); r(16,18,C[3]); r(29,32,C[1])
        if y in(26,34): r(16,32,(110,60,72))
        if 22<=y<26: r(6,42,C[1]); 
        if y==22: r(6,42,C[3])
        if 7<=y<20: w=[4,6,7,8,8,8,8,8,8,7,7,6,4][y-7]; r(24-w,24+w,(188,168,150)); r(24-w,24-w+2,(212,196,176)); r(24+w-3,24+w,(150,128,122))
        if y in(12,13) : r(19,21,C[0]); r(27,29,C[0])
        if y==16: r(21,27,C[1])
    return o
D=[dummy(0),dummy(0),dummy(5),dummy(-3),dummy(4,1),dummy(4,1)]; Image.fromarray(np.concatenate(D,1)).save(f'{OUT}/dummy.png'); props+=D[:3]+[D[4]]
print(sheet_view(props,VIEW+'/pr.png',5,cols=8))
R=Image.fromarray(rgb); R.save(VIEW+'/room.png')
