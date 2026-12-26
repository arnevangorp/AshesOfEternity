"""The start screen, drawn by code in the style of the opening scene: layers, the name of the game, the traveler.
Writes Game/assets/ui/menu. Movement: Game/scripts/ui/menu_picture.gd."""
from build_opening import *
import ruins_kit as RK
from PIL import ImageFont,ImageDraw
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','ui','menu')
L={}
def shade(o,c,f): q=o[...,3]>0; o[q,:3]=lerp(o[q,:3],c,f).astype(np.uint8); return o
def sky_():
    w,h=360,200; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,[H(x) for x in('0c0a22','15123a','241d56','3a2d74','573f8c','7d58a0','ab78ac','d8a0b2')],.7,np.clip(Y/128.,0,1)); stars(o,170,6,[H('8f86c8'),H('c9c4f0'),H('ffffff')],90); mx,my=82,34; halo(o,mx,my,92,H('b8a4e0'),.5,7)
    over(o,cloudbank(w,h,7,[H(x) for x in('2b2360','443680','6a4f9a','9a78b8')],12,(7,16),52)); moon(o,mx,my,20,[H(x) for x in('a79ccc','cbc2e4','ebe4f6','fffdf8')],3,18,.2)
    # Death, hardly more than a cloud
    f=Fig(200,190,(110,206),1.12,True); D=[H('1b1748'),H('2a2360'),H('3f3380'),H('8d78c0')]
    f.poly([(-20,150),(-46,140),(-70,112),(-84,80),(-80,50),(40,50),(84,60),(80,96),(60,128),(30,146)],D[1])
    b=f.poly([(-30,118),(-24,136),(-24,152),(-16,170),(-2,180),(12,180),(24,170),(30,156),(29,142),(24,132),(34,118),(44,60),(-44,60),(-40,96)],D[1])
    for p,ww,q in(([(-14,130),(-22,96),(-30,60)],5,0),([(8,124),(6,90),(4,60)],5,0),([(24,120),(32,90),(38,60)],4,0),([(-22,146),(-14,166),(0,176)],2.4,2),([(-4,122),(-9,90),(-13,60)],2,2),([(17,118),(20,90),(24,60)],2,2),([(-30,132),(-58,112),(-70,70)],2,2),([(30,130),(56,112),(66,70)],2,2)): f.line(p,ww,ww,D[q],inside=b if ww>2.2 else None)
    f.poly([(2,172),(17,170),(25,158),(25,146),(17,135),(6,135),(-2,147),(-3,161)],D[0]); f.poly([(9,167),(20,165),(24,156),(23,147),(17,139),(11,138),(4,147),(4,158)],H('6a5a9c')); f.poly([(14,166),(21,163),(24,155),(23,147),(18,140),(15,147)],H('a896cc')); f.poly([(9,158),(14,160),(14,153),(9,152)],D[0]); f.poly([(17,160),(23,158),(22,153),(17,153)],D[0]); f.dot(12,157,H('e8e0ff'),2,1); f.dot(19,157,H('e8e0ff'),2,1)
    S=Fig(200,190,(110,206),1.12,True); scythe(S,(44,62),(-34,176),[H('5a4a8c'),H('332a68'),H('8d78c0')],[H('8d7cc4'),H('54468c'),H('d8ccf4')],1.25,1,3.4); P=cv(200,190); over(P,f.o); over(P,S.o)
    g=Fig(200,190,(110,206),1.12,True)
    for x,y in((-9,140),(16,103)): [g.line([(x-5,y+5-q*3.2),(x+4,y+7-q*3.2)],2.4,2,H('a896cc') if q%2==0 else H('6a5a9c')) for q in range(4)]
    over(P,g.o); rim(P,H('b09cdc'),0,1,.5); rim(P,H('b09cdc'),1,0,.35); y_=np.mgrid[0:190,0:200][0]; P[(bayer(190,200)<np.clip((y_-78)/46.,0,1))]=0; over(o,P,192,0)
    over(o,cloudbank(w,h,21,[H(x) for x in('443680','6a4f9a','9a74b0','c89cc0')],20,(7,18),112)); over(o,cloudbank(w,h,33,[H(x) for x in('573f8c','8a64a4','c08ab0','ecc0c0')],16,(5,13),128)); return o
def lands():
    w,h=380,150; o=cv(w,h); Y,X=np.mgrid[0:h,0:w]
    over(o,mountains(w,h,96,44,[H('3a2f74'),H('54438c'),H('a890cc')],31),0,0); o[:,:][(np.abs(X-190)<44)&(Y<70)]=0
    halo(o,190,80,120,H('b088b8'),.35,5,ry=44)
    def cliff(x0,x1,top,drop,c,seed):
        t=top+noise1(w,seed,((16,1),(6,.5)))*1.6; b=top+drop+noise1(w,seed+5,((12,1),(5,.7)))*5-np.clip(np.minimum(np.arange(w)-x0,x1-np.arange(w))/7.,0,1)*0; m=(X>=x0)&(X<=x1)&(Y>=t[None])&(Y<b[None]); v=.75-(Y-t[None])/(drop+4)+(fbm(h,w,7,seed,22)-.5)*1.1; o[m,:3]=ramp_at(c[:3],v,bayer(h,w),.6)[m]; o[m,3]=255; g=m&(Y<t[None]+3); o[g,:3]=c[3]; g=m&(Y<t[None]+1); o[g,:3]=c[4]; return t
    V=[H(x) for x in('1d1846','2e2660','4a3c80')]
    # the last city in the middle, with water falling from its rock
    cliff(134,250,86,40,V+[H('5a5a90'),H('9a9ac4')],3); C=[H('2a2258'),H('43367c'),H('7d68ac'),H('ffd8f0')]; RF=[H('221a4c'),H('382c6c'),H('6a5698')]
    for x,ww,t,k in((146,7,70,'spire'),(156,8,60,'spire'),(166,9,48,'spire'),(222,7,70,'spire'),(212,8,60,'spire'),(201,9,46,'spire'),(176,24,52,'flat')): tower(o,x,ww,t,90,C,k,3,True,RF)
    tower(o,184,9,30,56,C,'spire',5,True,RF); rose=em(w,h,188.5,64,6.5,6.5); ink(o,rose,H('8a4ab0')); ink(o,em(w,h,188.5,64,4.6,4.6),H('e08ae0')); ink(o,em(w,h,188.5,64,2.2,2.2),H('ffe4ff')); [ink(o,lm(w,h,[(188.5,64),(188.5+6*math.cos(a),64+6*math.sin(a))],1,1,False),H('54308a')) for a in np.arange(8)*math.pi/4]; halo(o,188,66,34,H('d890e8'),.45,5)
    for a in range(0,181,6): x,y=188+34*math.cos(math.radians(a)),64-40*math.sin(math.radians(a)); (a<52 or a>128) and ink(o,em(w,h,x,y,1.9,1.9),H('6a5698'))
    for x,ww,L_ in((166,3,30),(184,6,38),(207,4,28)): o[88:88+L_,x:x+ww,:3]=H('c4c8f0'); o[88:88+L_,x:x+ww,3]=255; o[90:88+L_:5,x:x+ww-1,:3]=H('f4f4ff'); ink(o,em(w,h,x+ww/2,88+L_,ww+3,2.6),H('d8dcf8'))
    # ogres: village, mill, keep
    cliff(40,122,98,22,V+[H('4c6480'),H('8aa49c')],8); R=lambda a,b,c_,d,q:o.__setitem__((slice(int(b),int(d)),slice(int(a),int(c_))),(*H(q).astype(int),255))
    for x in(62,76,106): R(x,91,x+9,99,'5a4478'); R(x+5,94,x+7,97,'ffc870'); [R(x-1+k//2,90-k,x+10-k//2,91-k,'8a5a86' if k<3 else 'b87a98') for k in range(5)]
    R(91,80,98,99,'6a5488'); R(91,80,93,99,'9a80b0'); R(90,78,99,80,'b87a98'); R(94,90,96,94,'ffc870'); [ink(o,lm(w,h,[(94.5,82),(94.5+13*math.cos(a),82+13*math.sin(a))],1.6,1.6,False),H('c8b4d8')) for a in(.5,2.07,3.64,5.21)]
    for x in(52,57,84,116,120): [R(x-3+k//2,99-k,x+4-k//2,100-k,'2c3c64' if k%3 else '46608a') for k in range(8)]
    # fire
    vol=pm(w,h,[(286,112),(310,80),(319,66),(330,66),(338,80),(366,112)],False); o[vol,:3]=ramp_at([H('241a4a'),H('3c2a62'),H('6a4680')],.6-(X-316)/60.+(fbm(h,w,8,9,20)-.5)*.6,bayer(h,w),.6)[vol]; o[vol,3]=255
    for p in([(323,66),(321,78),(327,90),(322,104)],[(328,67),(336,82),(346,96)],[(319,68),(312,84),(304,98)]): ink(o,lm(w,h,p,2.6,1.4),H('ff8a50')); ink(o,lm(w,h,p,1,1),H('ffe0a0'))
    R(319,65,331,67,'ffd890'); halo(o,325,66,34,H('ff7a50'),.55,5)
    # the crossing: arches in pale blue water, and gold behind it
    cliff(266,300,96,14,V+[H('b08a70'),H('ffdc9c')],12)
    for x,ww,t,k in((270,6,84,'spire'),(279,9,78,'dome'),(290,5,86,'dome')): tower(o,x,ww,t,98,[H('8a6480'),H('c8946c'),H('ffd48c'),H('fff4c8')],k,2,True,[H('a87a70'),H('e0a868'),H('ffe8a8')])
    halo(o,283,86,24,H('ffd890'),.3,4)
    sea=Y>=118; o[sea,:3]=ramp_at([H(x) for x in('2a2462','2c3c80','3c5ca0','6aa0c4','b4dce4')],np.clip(.78-np.abs(X-196)/230.-(Y-118)/70.+(noise2(h,w,18,4,3)-.5)*.6,0,1),bayer(h,w),.7)[sea]; o[sea,3]=255
    for i,x in enumerate(range(230,360,17)):
        R(x,100,x+4,126-(i%3),'4a5c98'); R(x,100,x+1,126-(i%3),'8aa8d0'); (i not in(3,)) and [R(x+4,100+max(0,int(6-math.sqrt(max(0,49-(k-6.5)**2)))) if 0 else 100,x+17,103,'5a70a8') for k in(0,)]
        if i!=3: [o.__setitem__((slice(103,103+int(3.5-3.4*math.sqrt(max(0,1-((k-6)/7.)**2)))+1),x+4+k),(*H('4a5c98').astype(int),255)) for k in range(13)]; R(x,98,x+17,100,'8aa8d0')
    for x in(246,280,331): R(x,92,x+2,98,'4a5c98'); ink(o,em(w,h,x+1,91,2.4,2.4),H('a8fff0')); halo(o,x+1,91,12,H('80e8e0'),.5,4)
    return o
def front():
    w,h=360,120; o=cv(w,h); Y,X=np.mgrid[0:h,0:w]; T=H('1c1640')
    def put(s,x,y,f=.42,flip=False): s=s.copy(); s=s[:,::-1] if flip else s; over(o,shade(s,T,f),x,y-s.shape[0])
    t=92+3*np.sin(np.arange(w)*.05)+noise1(w,5,((14,1),(5,.5))); m=Y>=t[None]; o[m,:3]=ramp_at([H(x) for x in('0e0b26','1a1540','2c2560','4c4486')],.7-(Y-t[None])/22.+(fbm(h,w,8,4)-.5)*.6,bayer(h,w),.6)[m]; o[m,3]=255
    # broken parapet
    x=-6; r=rnd(5)
    while x<w: 
        ww=r.randint(17,27); hh=r.randint(12,30) if not 150<x+ww/2<212 else r.randint(6,10); put(RK.blocks(1,int(x)+9,ww-8,hh) if 0 else stone_(ww,hh,int(x)+99),x,99+r.randint(0,3)); x+=ww-2
    for a,b,q in((330,96,1),(300,100,2),(112,101,3)): put(stone_(22,46-q*9,q*31),a,b,.34)
    for _ in range(120): a=r.randint(w); y=int(t[a])+r.randint(0,24); L_=r.randint(2,6); [o.__setitem__((max(0,y-k),a),(*H('4a6a80' if k>2 else '2c4060').astype(int),255)) for k in range(L_)]
    for i in range(52):
        a=r.choice([r.randint(0,100),r.randint(222,w-1)]); y=int(t[a])+r.randint(-3,24); lily(o,a,min(h-1,y),r.randint(7,16),[H('3f6a7c'),H('9a90c8'),H('e4dcf4'),H('fff2dc')],r.randint(999),2)
    return o
def stone_(w,h,seed):
    r=rnd(seed); o=cv(w+8,h+8); y=h+7; P=[H(x) for x in('463e63','625b84','867fa6','afa8c6','dcd6e8')]; q=[tuple(p.astype(int)) for p in P]; R=lambda a,b,c,d,k:o.__setitem__((slice(max(0,int(b)),int(d)),slice(max(0,int(a)),int(c))),(*q[k],255))
    for i in range(7): up=(i+1)//2; R(w+i,y-h-up,w+i+1,y-up,1)
    R(0,y-h,w,y,2); R(0,y-h,2,y,3); 
    for k in range(4): R(int(k*1.8),y-h-k-1,w+int(k*1.8),y-h-k,4)
    yy=y-h+r.randint(7,12)
    while yy<y-3: R(0,yy,w,yy+1,1); R(0,yy+1,w,yy+2,3); x=r.randint(4,max(5,w-4)); R(x,yy+2,x+1,min(y,yy+9),1); yy+=r.randint(8,12)
    for _ in range(w*h//60): a,b=r.randint(1,w-2),r.randint(y-h+2,y-1); o[b,a]=(*q[1 if r.rand()<.6 else 3],255)
    for _ in range(3): a=r.randint(0,w-4); [o.__setitem__((y-h-3+j,a+k),(*H(('a9b878','7b9d69','4f7360')[min(2,j)]).astype(int),255)) for k in range(4) for j in range(1+r.randint(4)) if y-h-3+j<h+8]
    return o
def arch():
    """the old arch at the left, with ivy and lilies: the menu stands in front of it"""
    w,h=104,200; o=cv(w,h); Y,X=np.mgrid[0:h,0:w]; T=H('1c1640')
    for y,x0,x1,sd in((200,-8,26,1),(168,-4,24,2),(138,-8,25,3),(108,-5,23,4),(80,-8,26,5),(52,-6,24,6)): s=stone_(x1-x0,34,sd*17); over(o,shade(s,T,.45),x0,y-s.shape[0])
    for i,(a,x,y,ww,hh) in enumerate(((0,6,34,26,26),(1,22,20,24,22),(2,42,10,24,19),(3,64,4,24,17))): s=stone_(ww,hh,i*13+70); over(o,shade(s,T,.42),x-4,y-6)
    r=rnd(12); LC=[H(x) for x in('1e3050','2e4c68','4c7484','86a898')]
    for x,y0,L_ in((14,40,60),(24,30,44),(34,34,30),(52,22,34),(70,16,24),(84,16,38),(8,96,50),(22,120,30)):
        px=x
        for k in range(L_):
            px+=r.uniform(-.5,.5); yy=y0+k; 0<=yy<h and 0<=int(px)<w and o.__setitem__((yy,int(px)),(*LC[0].astype(int),255))
            if k%3==0: sd=1 if r.rand()<.5 else -1; c=LC[r.randint(1,4)]; [0<=yy+j<h and 0<=int(px+sd*(1+i))<w and o.__setitem__((yy+j,int(px+sd*(1+i))),(*c.astype(int),255)) for i in range(3) for j in range(2 if i<2 else 1)]
        if r.rand()<.8: lily(o,min(w-6,max(5,int(px))),min(h-1,y0+L_+3),2,[LC[2],H('9a90c8'),H('e4dcf4'),H('fff2dc')],3,2)
    return o
def title():
    """the name of the game in pixels"""
    w,h=176,58; f1=ImageFont.truetype(FNT,14); f2=ImageFont.truetype(FNT,27); o=cv(w,h)
    def word(t,f,y,sp,cols):
        im=Image.new('L',(w*4,h*4),0); d=ImageDraw.Draw(im); ff=ImageFont.truetype(FNT,f.size*4); W_=sum(d.textlength(c,font=ff)+sp*4 for c in t)-sp*4; x=w*2-W_/2
        for c in t: d.text((x,y*4),c,font=ff,fill=255); x+=d.textlength(c,font=ff)+sp*4
        m=cv2.resize(np.array(im),(w,h),interpolation=cv2.INTER_AREA)>(104 if f.size>20 else 84); sh=np.roll(np.roll(m,1,0),1,1)&~m; ink(o,sh,H('1a1440')); ys=np.where(m.any(1))[0]; v=(np.mgrid[0:h,0:w][0]-ys[0])/max(1,ys[-1]-ys[0]); o[m,:3]=ramp_at(cols,v,bayer(h,w),.5)[m]; o[m,3]=255; e=m&~np.roll(m,1,0); o[e,:3]=H('ffffff'); return x
    P=[H(x) for x in('fffaf4','f4e8f0','d4c4e8','a894cc')]; word('ASHES OF',f1,1,1.4,P); word('ETERNITY',f2,12,1.2,P)
    y=47; 
    for s in(-1,1): 
        for k in range(8,54): o[y+int(1.4*math.sin(k*.16)),w//2+s*k]=(*H('c8a878' if k<44 else '8a7468').astype(int),255)
        for k in(18,30,42): [o.__setitem__((y-1-j+int(1.4*math.sin(k*.16)),w//2+s*(k+j)),(*H('e8d8b0').astype(int),255)) for j in range(3)]
    lily(o,w//2,y+5,4,[H('5a8a84'),H('9a90c8'),H('fffaff'),H('ffd890')],2,2)
    return o
if __name__=='__main__':
    FNT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art_pipeline','fonts','cinzel-latin-700-normal.ttf')
    L=dict(sky=sky_(),lands=lands(),mist=cloudbank(420,60,5,[H(x) for x in('54438c','8a6aac','c49cc4','ecc8d0')],26,(5,13),36),front=front(),arch=arch(),title=title()); fr=[]
    for k in range(6): f=traveler(k); rim(f.o,H('c8b8f0'),-1,0,.7); rim(f.o,H('e8dcff'),0,1,.5); fr.append(f.o)
    L['traveler']=frames(fr); [Image.fromarray(v).save(f'{OUT}/{n}.png') for n,v in L.items()]
    W=cv(320,180); over(W,L['sky'],-20,-6); over(W,L['lands'],-30,29); over(W,fr[0],62,54); over(W,L['front'],-20,76); over(W,L['arch'],-4,-10); over(W,L['title'],72,7); Image.fromarray(W[...,:3]).resize((1280,720),0).save('/tmp/title.png') if os.path.isdir('/tmp') else 0
