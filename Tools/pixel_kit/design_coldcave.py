"""The cold cave behind the rock in the castle of the King of the Volcano. Water from far away comes down here; it is ice cold. At the end stands the axe."""
import os; os.environ.setdefault('PLACE','52x36x1.9')
from plan import *; import castle as CA, water_axe as WX
from camp_kit import cascade
ICE=[H(c) for c in('16203a','22355a','34557f','527fa6','80b0c8','b4dbe4','ecfaf8')]; NIGHT=H('0a0f20')
def crystal(h=40,seed=1,glow=True):
    r=rnd(seed); w=int(h*.9)//2*2; o=cv(w,h+4); n=3+seed%2
    for i in np.argsort([abs(k-n/2+.5) for k in range(n)])[::-1]:
        x=w/2+(i-n/2+.5)*w*.24; hh=h*(1-.24*abs(i-n/2+.5))*(.85+r.rand()*.2); ln=(i-n/2+.5)*h*.13; b=h+2; ww=w*.13
        F_=[((x-ww,b),(x+ln-ww,b-hh*.74),(x+ln,b-hh),(x+ln,b)),((x,b),(x+ln,b-hh),(x+ln+ww,b-hh*.74),(x+ww,b))]
        for q,c in zip(F_,(ICE[5],ICE[3])): m=F.pm(w,h+4,q,False); o[m]=(*c,255)
        line(o,(x+ln,b-hh),(x,b),ICE[6],1); line(o,(x+ln-ww+1,b-hh*.7),(x-ww+1,b),ICE[6],1)
    return o
def pedestal():
    o=cv(84,46); rect(o,8,20,76,44,ICE[2]); rect(o,8,20,76,24,ICE[4]); rect(o,4,38,80,46,ICE[1]); rect(o,4,38,80,40,ICE[3]); rect(o,14,8,70,22,ICE[3]); rect(o,14,8,70,12,ICE[5]); rect(o,14,8,70,9,ICE[6]); rect(o,62,12,70,22,ICE[2]); rect(o,14,12,18,22,ICE[5]); r=rnd(2)
    for i in range(12): x=r.randint(8,74); L=r.randint(3,11); rect(o,x,22,x+2,22+L,ICE[5]); rect(o,x,22,x+1,22+L,ICE[6])
    return o
CRYSTALS=((470,300,52,1),(494,316,34,2),(430,262,40,3),(120,300,46,4),(98,326,30,5),(330,500,44,2),(300,508,28,3),(560,372,34,1),(700,366,42,5),(724,376,26,2),(470,470,30,4))
def make(out='/home/claude/v/k3.png',with_things=True,with_axe=True):
    s=Place(3); o=s.o; o[...,:3]=NIGHT; Y,X=np.mgrid[0:Hh,0:W]; K=lambda p:[(x,y) for x,y in p]
    m=np.zeros((Hh,W),np.uint8); q=smooth([(832,392),(740,400),(660,380),(600,390),(540,420),(470,400)]); cv2.polylines(m,[q.round().astype(np.int32)],False,1,74); cv2.ellipse(m,(300,360),(208,138),0,0,360,1,-1); cv2.ellipse(m,(300,270),(150,90),0,0,360,1,-1); cv2.ellipse(m,(640,388),(80,56),0,0,360,1,-1)
    n=F.fbm(Hh,W,16,5); fl=cv2.GaussianBlur(m.astype(np.float32),(0,0),9)+(n-.5)*.42>.5; fl=ndi.binary_opening(fl,iterations=6); lb,c=ndi.label(fl); fl=lb==1+int(np.argmax(ndi.sum(fl,lb,range(1,c+1)))); B=F.bayer(Hh,W)
    # the wall: pillars of the same rock, but with ice on them
    fd=np.zeros((Hh,W),int); hgt=(72+np.repeat(rnd(4).randint(-14,16,W//9+2),9)[:W])
    for k in range(1,96): z=np.zeros_like(fl); z[:-k]=fl[k:]; q=z&~fl&(fd==0)&(k<=hgt[None,:]); fd[q]=k
    face=fd>0; col=(X%9); tone_=np.repeat(rnd(9).randint(0,2,W//9+2),9)[:W][None,:]*np.ones((Hh,1),int); R_=[H(c) for c in('151a30','20284a','303c66','48598a','6a80ac')]
    t=np.where(col<3,3,np.where(col<7,2,1))-(tone_==0); o[face,:3]=np.array(R_)[np.clip(t,0,4)][face]; e=face&~np.roll(face,1,0); 
    for k,cc in((0,6),(1,5),(2,5),(3,4)): o[np.roll(e,k,0)&face,:3]=ICE[cc]
    fr=face&(rnd(3).rand(Hh,W)<np.clip(.36-(hgt[None,:]-fd)/70.,0,1)); o[fr,:3]=ICE[5]; r=rnd(7)
    for x in range(20,W-10,6):                                            # icicles
        ys=np.where(e[:,x])[0]
        for y in ys: L=r.randint(4,26); [rect(o,x-max(0,2-i*3//L),y+3+i,x+max(1,2-i*3//L),y+4+i,ICE[5] if i<L*.6 else ICE[6]) for i in range(L)]
    solid=~fl&~face; dist=ndi.distance_transform_edt(solid); mm=solid&(dist<46); v=np.clip(1-dist/46.,0,1); o[mm,:3]=np.array([H('0a0f20'),H('121a34'),H('1a2547'),H('26345e')])[np.clip((v*3.4+B-.5).astype(int),0,3)][mm]
    edge=solid&(dist<3); o[edge,:3]=ICE[4]
    # floor: frozen stone, with snow blown against the sides
    pav=half('assets/environment/ash/terrain_path.png'); tile=None
    a=ndi.distance_transform_edt(fl); c1=F.fbm(Hh,W,34,11); c2=F.fbm(Hh,W,7,13); v=.46+(c1-.5)*.9+(c2-.5)*.30+np.clip((16-a)/22.,0,.6); FL=[H(c) for c in('2c3c66','3b527f','4f6f9b','6f95b8','9cc3d4','cfe8ec')]; o[fl,:3]=np.array(FL)[np.clip((v*4.6+(B-.5)*.8).astype(int),0,5)][fl]
    P_=[(r.rand()*W,r.rand()*Hh) for _ in range(150)]; from scipy.spatial import cKDTree; D,_=cKDTree(np.array(P_)*[1,1.5]).query(np.stack([X.ravel(),Y.ravel()*1.5],1),k=2); ck=((D[:,1]-D[:,0]).reshape(Hh,W)<1.5)&fl&(a>14); o[ck,:3]=(o[ck,:3]*.72).astype(np.uint8); hi=np.roll(ck,1,0)&fl&~ck; o[hi,:3]=np.clip(o[hi,:3]*1.12+6,0,255).astype(np.uint8)
    for k in range(1,9): z=np.zeros_like(fl); z[k:]=face[:-k]; q=z&fl&(B<1-k/9.); o[q,:3]=(o[q,:3]*.62).astype(np.uint8)
    # the water of the ogre island
    Vw=np.zeros((TH+1,TW+1),bool); g=lambda x,y:(x/16.,y/16.)
    for j in range(TH+1):
        for i in range(TW+1): x,y=i*16,j*16; Vw[j,i]=((x-196)/104.)**2+((y-360)/60.)**2<1 or (166<x<228 and 250<y<350)
    s.tiles('water',Vw); fall=cascade(56,(70,),4,0,14); fall[...,:3]=np.where(((fall[...,0].astype(int)>fall[...,1]+6))[...,None],(fall[...,:3]*np.array((.42,.72,.86))).astype(np.uint8),fall[...,:3]); s.dec.append((fall,196-fall.shape[1]/2,176))
    # the axe
    ped=pedestal(); ax=WX.axe()
    for x,y,h,k in CRYSTALS: with_things and s.put(crystal(h,k),x/SN,y/SN,0,.5); s.light(x/SN,(y-h/2)/SN,h*1.1,(120,210,240),.40)
    s.light(372/SN,262/SN,120,(170,230,250),.30); s.light(196/SN,250/SN,90,(130,200,230),.35); s.light(815/SN,380/SN,90,(255,150,80),.55)
    def air(o):
        d=np.abs(X-372-(260-Y)*.16); q=(Y<306)&(Y>60)&(d<18+(Y-60)*.12); f=np.where(q,np.clip(.42-(d/(18+(Y-60)*.12))*.30,0,1)*np.clip((Y-60)/60.,0,1),0); f=np.floor(f*8+(B-.5)*.8)/8; f=np.clip(f,0,1)[...,None]; o[...,:3]=np.clip(o[...,:3]*(1-f)+np.array((206,240,250))*f,0,255).astype(np.uint8); q=rnd(21)
        for _ in range(170): x,y=q.randint(W-2),q.randint(Hh-2); fl[y,x] or face[y,x] if False else None; (fl[y,x] or face[y,x]) and o.__setitem__(np.s_[y:y+1+(q.rand()<.2),x:x+1+(q.rand()<.2),:3],(240,250,255))
        lit=np.clip(1-np.hypot(X-330,(Y-330)*1.15)/430.,.0,1); lit=np.maximum(lit,np.clip(1-np.hypot(X-800,Y-380)/170.,0,1)); k=np.floor(np.clip(.52+lit*.62,0,1)*8+(B-.5)*.7)/8; o[...,:3]=np.clip(o[...,:3]*k[...,None],0,255).astype(np.uint8)
    def relic(o): with_things and paste(o,ped,372-ped.shape[1]//2,316-ped.shape[0]); with_axe and paste(o,ax,372-26,306-ax.shape[0])
    s.low_shadows=True; s.top+=[air,relic]; s.hero=(640/SN,404/SN) if with_axe else None; b=s.preview(out); s.floor=fl; s.water=Vw; s.axepic=ax; s.pedpic=ped; return b if with_axe else s
if __name__=='__main__': make()
