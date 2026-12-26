"""Pieces for level 3, place 2: the horned fortress. Tusks on every wall, a feast hall, a garden, a forge, and the seat of the king. No picture is read."""
from field_kit import *; import os
BL=KK.BL; HED=ramp('24454c','315c55','47785a','6b9a62','a4bf78'); TUS=ramp('8a7a8c','bfb0ac','e6d9c6','fff6e2')
def tusk(o,x,y,s=1,h=30,w=11):
    """a tusk that stands on a wall, s = side it bends to"""
    m=F.lm(o.shape[1],o.shape[0],[(x,y),(x-s*h*.10,y-h*.34),(x-s*h*.04,y-h*.70),(x+s*h*.22,y-h)],w,1.4); Y,X=grid(o); tone(o,m,.78-(X-x)/(w*2.2)-np.where(Y>y-5,.3,0),TUS,3,.08); rect(o,x-w*.6,y-3,x+w*.6+1,y+1,BL[2]); rect(o,x-w*.6,y-3,x+w*.6+1,y-2,BL[4])
def ogresign(o,cx,cy,s,c):
    """skull with two horns"""
    h,w=o.shape[:2]; A=o[...,3]>0; q=lambda p:[(cx+a*s,cy+b*s) for a,b in p]; m=F.pm(w,h,q([(-3,-3),(3,-3),(3.4,1),(1.6,3.5),(1.4,6),(-1.4,6),(-1.6,3.5),(-3.4,1)]))
    for k in(-1,1): m|=F.lm(w,h,q([(k*2,-2),(k*5.6,-2),(k*8,-5),(k*7,-9.5)]),3*s,1*s)
    e=m&~(np.hypot(X_(o)-cx-1.5*s,Y_(o)-cy)<.9*s)&~(np.hypot(X_(o)-cx+1.5*s,Y_(o)-cy)<.9*s); o[e&A,:3]=np.array(c)
X_=lambda o:np.mgrid[0:o.shape[0],0:o.shape[1]][1]; Y_=lambda o:np.mgrid[0:o.shape[0],0:o.shape[1]][0]
def hornbanner(w=20,h=54,pole=True):
    o=cv(w+8,h+8); x0=4; rect(o,1,2,w+7,5,WOOD[2]); rect(o,1,2,w+7,3,WOOD[4]); r=rnd(w)
    for x in range(w):
        b=h-6-abs((x%7)-3)*2-(x*5%4)
        for y in range(b): f=math.sin(x*.6+y*.04); k=2 if f>-.3 else 1; k=3 if f>.8 else k; dot(o,x0+x,5+y,RED[k] if y>2 else RED[1])
        dot(o,x0+x,4+b,RED[0])
    rect(o,x0,8,x0+w,9,GLD[2]); ogresign(o,x0+w/2-.5,h*.42,w/22,GLD[3]); return o
def horntower(w=52,h=126,seed=1,flag=True):
    t=KK.tower(w,h,seed,0 if flag else 2); o=cv(t.shape[1]+16,t.shape[0]+26); H_=o.shape[0]; back=cv(*o.shape[1::-1]); x=8+5; y=H_-1-h
    for q,s in((x+15,-1),(x+w+5,1)): tusk(o,q,y-10,s,26,9)
    paste(o,t,8,26); 
    for q,s in((x+2,-1),(x+w-3,1)): tusk(o,q,y-2,s,32,11)
    if flag: b=hornbanner(18,52); paste(o,b,x+w//2-b.shape[1]//2,y+18)
    return o
def gatehouse(open_=False):
    """main gate: two heavy piers with tusks, a skull over the arch, doors of oak and iron"""
    W,H_=176,166; o=cv(W,H_); y=H_-1; cx=W//2; Y,X=grid(o)
    for x0 in(6,W-46): KK.bricks(o,x0,y-112,x0+40,y,x0,14,8); rect(o,x0,y-112,x0+3,y,BL[3]); rect(o,x0+37,y-112,x0+40,y,BL[1]); rect(o,x0-3,y-118,x0+43,y-108,BL[3]); rect(o,x0-3,y-118,x0+43,y-116,BL[5]); rect(o,x0-3,y-109,x0+43,y-108,BL[1]); box(o,x0-3,y,46,0,12,x0,0,0,0)
    KK.bricks(o,46,y-104,W-46,y,9,14,8); rect(o,46,y-110,W-46,y-100,BL[4]); rect(o,46,y-110,W-46,y-108,BL[5]); rect(o,46,y-101,W-46,y-100,BL[1])
    a,b=54,W-54; KK.hole(o,a-6,b+6,y-92,y,BL[4]); KK.hole(o,a-3,b+3,y-90,y,BL[3])
    for i in range(11): an=math.pi*(i+.5)/11; line(o,(cx+math.cos(an)*36,y-70-math.sin(an)*18),(cx+math.cos(an)*42,y-70-math.sin(an)*22),BL[1],1)
    z=cv(W,H_); KK.hole(z,a,b,y-86,y,(1,1,1)); k=z[...,3]>0
    if open_:
        o[k]=0
        for s_ in(0,1): d=cv(W,H_); x0=a if not s_ else b-9; planks(d,x0,y-90,x0+9,y,4,5,(1,2)); q=(d[...,3]>0)&k; o[q]=d[q]
        q=k&(Y<y-68); t=o[q]; o[q]=(*H('2a2144'),255)
    else:
        d=cv(W,H_); planks(d,a,y-90,b,y,8,6,(1,2,2,2)); rect(d,cx-1,y-90,cx+1,y,WOOD[0])
        for yy in(y-70,y-44,y-16): rect(d,a,yy,b,yy+6,IRN[1]); rect(d,a,yy,b,yy+2,IRN[2]); [dot(d,x,yy+3,IRN[3]) for x in range(a+3,b,6)]
        for s_ in(-1,1): m=(np.hypot(X-cx-s_*9,Y-y+34)<5.4)&(np.hypot(X-cx-s_*9,Y-y+34)>3); d[m]=(*GLD[2],255)
        o[k]=d[k]
    for q,s in((18,-1),(36,1),(W-36,-1),(W-18,1)): tusk(o,q,y-116,s,44 if q in(18,W-18) else 34,13)
    # the skull of something bigger than an ogre
    m=F.pm(W,H_,[(cx-13,y-122),(cx,y-128),(cx+13,y-122),(cx+15,y-110),(cx+8,y-102),(cx+6,y-90),(cx,y-86),(cx-6,y-90),(cx-8,y-102),(cx-15,y-110)]); tone(o,m,.8-(X-cx)/50.-(Y-y+110)/90.,TUS,4,.1)
    for s_ in(-1,1): m=F.lm(W,H_,[(cx+s_*11,y-117),(cx+s_*25,y-118),(cx+s_*34,y-130),(cx+s_*28,y-146)],10,1.6); tone(o,m,.7-(Y-y+125)/60.-s_*.08,TUS,5,.1); m=np.hypot(X-cx-s_*6,(Y-y+111)*1.1)<3.8; o[m]=(*H('2a1c38'),255)
    rect(o,cx-2,y-101,cx+2,y-96,H('4a3450'))
    for x0 in(12,W-40): b_=hornbanner(18,56); paste(o,b_,x0+1,y-100)
    moss(o,4,10); return outline(o)
def stoneogre(seed=1):
    """one of the two at the gate"""
    d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','characters','enemies','ogre_palace'); im=np.array(Image.open(d+'/ogre_palace.png').convert('RGBA'))[:68,:68]; ys,xs=np.where(im[...,3]>0); im=im[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=im[...,3]>0; l=(im[...,:3]*[.3,.59,.11]).sum(2); v=np.clip((l-40)/(200-40),0,1); C=np.array(BL,np.uint8); im[m,:3]=C[np.clip(np.round(v*5+.4),0,5).astype(int)][m]
    h,w=im.shape[:2]; o=cv(w+26,h+36); y=o.shape[0]-1; box(o,4,y,w+8,9,18,seed,6,0,9); paste(o,im,10,y-20-h+2); x=6+(0 if seed%2 else w+6)
    rect(o,x,y-20-h-6,x+3,y-20,BL[3]); rect(o,x,y-20-h-6,x+1,y-20,BL[4]); m=F.pm(o.shape[1],o.shape[0],[(x-3,y-h-22),(x+1.5,y-h-34),(x+6,y-h-22),(x+1.5,y-h-17)],False); o[m]=(*BL[4],255); moss(o,seed,8); return outline(o)
def cypress(h=58,seed=1):
    o=cv(24,h+6); Y,X=grid(o); y=h+4; rect(o,10,y-7,14,y,TRUNK[1]); rect(o,10,y-7,11,y,TRUNK[2]); t=(y-5-Y)/(h-6.); r=np.where((t>0)&(t<1),np.sin(np.clip(t,0,1)**.62*math.pi)**.8*8.6+1,0); m=(np.abs(X+.5-12)<r)&(t>0)&(t<1); n=clump(h+6,24,seed,2); tone(o,m,.56-(X-12)/20.+(n-.5)*.5+t*.1,HED,seed,.1); return outline(o)
def hedge(w=48,seed=1,round_=False):
    o=cv(w+4,24); Y,X=grid(o); m=(Y>3)&(Y<22)&(X>1)&(X<w+2)
    if round_: m=(((X-w/2-1.5)/(w/2))**2+((Y-13)/9.5)**2<1)
    n=clump(24,w+4,seed+3,2); tone(o,m,np.where(Y<11,.72,.34)+(n-.5)*.5,HED,seed,.1); r=rnd(seed)
    for _ in range(w//9): x,y=r.randint(4,w-2),r.randint(6,18); o[y,x,3] and (rect(o,x,y,x+2,y+2,LILAC[2] if r.rand()<.5 else LINEN[3]))
    return outline(o)
def fountain(k=0):
    """round basin, a horned stone head, water that never stops"""
    W=112; o=cv(W,104); Y,X=grid(o); cx,cy=W/2,78; el=lambda a,b,dy=0:((X+.5-cx)/a)**2+((Y+.5-cy-dy)/b)**2<1
    base=el(54,23,4)|(el(54,23)|((np.abs(X+.5-cx)<54)&(Y>=cy)&(Y<cy+4))); tone(o,base,.36-(X-cx)/160.,BL,3,.08); rim=el(54,23); tone(o,rim,.80-(X-cx)/260.,BL,4,.06); wt=el(46,18,1); o[wt]=(*WATER[2],255); o[el(46,18,1)&~el(45,17,3)]=(*WATER[0],255)
    r=rnd(5+k)
    for _ in range(26): a=r.uniform(0,6.28); d=r.uniform(.45,.92); x,y=cx+math.cos(a)*44*d,cy+1+math.sin(a)*16*d; L=r.randint(2,6); wt[int(y),int(min(W-1,x+L))] and rect(o,x,y,x+L,y+1,WATER[4 if r.rand()<.6 else 5])
    m=el(20,8,-2)|((np.abs(X+.5-cx)<16)&(Y>cy-24)&(Y<cy-2)); tone(o,m,.6-(X-cx)/40.,BL,6,.08); m=((X+.5-cx)/24.)**2+((Y-cy+26)/8.)**2<1; tone(o,m,.8-(X-cx)/70.,BL,7,.06); m=((X+.5-cx)/19.)**2+((Y-cy+27)/5.)**2<1; o[m]=(*WATER[3],255)
    hd=F.pm(W,104,[(cx-9,cy-30),(cx-13,cy-40),(cx-10,cy-52),(cx,cy-57),(cx+10,cy-52),(cx+13,cy-40),(cx+9,cy-30)]); tone(o,hd,.70-(X-cx)/30.-(Y-cy+45)/90.,BL,8,.1)
    for s_ in(-1,1): m=F.lm(W,104,[(cx+s_*9,cy-50),(cx+s_*17,cy-53),(cx+s_*20,cy-64)],6,1.4); tone(o,m,np.full(m.shape,.85-s_*.1),BL,2,.1); rect(o,cx+s_*4-1,cy-46,cx+s_*4+2,cy-44,BL[0])
    rect(o,cx-4,cy-38,cx+4,cy-35,BL[0])
    for dx in(-2,0,2): [dot(o,int(cx+dx),int(cy-36+j),WATER[5 if (j+k*2+dx)%5<2 else 4]) for j in range(10)]
    for s_ in(-1,1):
        for w_ in(0,1,2):
            for j in range(26): t=j/26; x=cx+s_*(21+w_*1.6+t*7); y=cy-26+t*t*28; dot(o,int(x),int(y),WATER[5 if (j+k*3+w_)%7<2 else 4 if w_ else 3])
        x=cx+s_*30; [rect(o,x-4+((k*3+q*5)%9),cy+1+q%3,x-1+((k*3+q*5)%9),cy+2+q%3,WATER[5]) for q in range(4)]
    moss(o,4,8); return outline(o)
def feasthall():
    """long house of the ogres: open arches, light of chandeliers, tables full"""
    W,h=292,150; o=cv(W,h+16); y=h+14; Y,X=grid(o); KK.bricks(o,4,y-126,W-4,y,3,15,8); m=(X>14)&(X<W-14)&(Y>y-92)&(Y<y); tone(o,m,.30+(Y-y+92)/300.,[H('2a1f3e'),H('45304a'),H('6a4654'),H('8e6058')],5,.14,3)
    for x in(29,121,213): f=hornbanner(13,38); paste(o,f,x,y-88)
    # floor inside and tables
    m=(X>14)&(X<W-14)&(Y>y-30)&(Y<y); tone(o,m,.6-(y-Y)/90.,[H('4b3850'),H('6e5260'),H('93707a'),H('b08c8c')],7,.12,3)
    for x0 in(24,112,200): rect(o,x0,y-24,x0+68,y-17,WOOD[3]); rect(o,x0,y-24,x0+68,y-22,WOOD[4]); rect(o,x0,y-17,x0+68,y-15,WOOD[1]); [rect(o,x,y-15,x+4,y-5,WOOD[1]) for x in(x0+3,x0+61)]; rect(o,x0+16,y-24,x0+52,y-20,RED[2]); rect(o,x0+16,y-20,x0+52,y-19,RED[1]); [ (rect(o,x,y-28,x+3,y-23,GLD[2]),rect(o,x,y-28,x+1,y-23,GLD[4])) for x in range(x0+6,x0+64,13)]; [rect(o,x,y-26,x+6,y-23,c) for x,c in((x0+22,BONE[1]),(x0+40,RED[3]))]
    for cx in(76,168,250):                       # chandeliers
        KK.chain(o,(cx,y-92),(cx,y-74),0); rect(o,cx-15,y-72,cx+16,y-69,IRN[2]); rect(o,cx-15,y-72,cx+16,y-71,IRN[3]); [(rect(o,x,y-78,x+2,y-72,BONE[2]),rect(o,x,y-82,x+2,y-78,FIRE[3]),dot(o,x,y-83,FIRE[4])) for x in range(cx-14,cx+16,7)]; F.halo(o,cx,y-74,52,np.array((255,170,90),float),.42,5)
    # arches in front
    for x0 in(4,96,188,W-20): KK.bricks(o,x0,y-92,x0+16,y,x0,14,8); rect(o,x0,y-92,x0+3,y,BL[4]); rect(o,x0+13,y-92,x0+16,y,BL[1]); rect(o,x0-3,y-9,x0+19,y,BL[3]); rect(o,x0-3,y-9,x0+19,y-7,BL[5]); rect(o,x0-3,y-76,x0+19,y-68,BL[3]); rect(o,x0-3,y-76,x0+19,y-74,BL[5]); rect(o,x0-3,y-69,x0+19,y-68,GLD[2])
    for a,b in((20,96),(112,188),(204,W-20)):
        cx=(a+b)/2; R=(b-a)/2; d=np.hypot((X+.5-cx)/R,(Y-y+72)/26.); m=(X>=a)&(X<b)&(Y<y-70)&(Y>y-100)&((d>1)|(Y<y-98)); tone(o,m,.5-(X-cx)/200.,BL,3,.12); e=m&(d<1.16); o[e]=(*GLD[2],255); e=m&(d<1.07); o[e]=(*GLD[1],255)
    rect(o,0,y-132,W,y-122,BL[4]); rect(o,0,y-132,W,y-130,BL[5]); rect(o,0,y-123,W,y-122,BL[1]); KK.merlons(o,0,W,y-132,12,8,10,3); rect(o,4,y-104,W-4,y-101,BL[3]); rect(o,4,y-101,W-4,y-100,BL[1])
    for x,s in((10,-1),(W-10,1)): tusk(o,x,y-138,s,0 if 0 else 24,9)
    return outline(o)
def forge(k=0):
    """furnace with a chimney"""
    o=cv(72,112); y=111; Y,X=grid(o); KK.bricks(o,8,y-56,64,y,4,13,8); rect(o,8,y-56,11,y,BL[4]); rect(o,61,y-56,64,y,BL[1]); rect(o,4,y-60,68,y-52,BL[4]); rect(o,4,y-60,68,y-58,BL[5]); m=F.pm(72,112,[(14,y-60),(26,y-78),(46,y-78),(58,y-60)],False); tone(o,m,.55-(X-36)/70.,BL,5,.1); KK.bricks(o,27,y-104,45,y-76,8,9,7); rect(o,24,y-108,48,y-102,BL[4]); rect(o,24,y-108,48,y-106,BL[5])
    KK.hole(o,20,52,y-40,y-8,BL[4]); KK.hole(o,23,49,y-37,y-8,H('38162e')); m=((X-36)/12.)**2+((Y-y+10)/20.)**2<1; m&=(Y<y-8); tone(o,m,1.0-(y-8-Y)/24.+np.sin(X*.9+k*2+Y*.3)*.16,[FIRE[0],FIRE[1],FIRE[2],FIRE[3],FIRE[4]],3+k,.2); rect(o,14,y-9,58,y-5,BL[4]); rect(o,14,y-6,58,y-5,BL[1]); [rect(o,x,y-9,x+4,y-7,FIRE[2 if (x+k)%3 else 3]) for x in range(20,50,6)]; return outline(o)
def anvil(): o=cv(36,30); rect(o,12,18,26,29,WOOD[2]); rect(o,12,18,15,29,WOOD[3]); m=F.pm(36,30,[(3,8),(32,8),(33,12),(24,15),(23,19),(13,19),(12,15),(5,12)],False); o[m]=(*IRN[2],255); rect(o,5,8,32,10,IRN[3]); rect(o,16,5,26,8,STL[3]); rect(o,16,5,26,6,FIRE[2]); return outline(o)
def stall(c=THATCH,w=92,seed=1):
    """trading post: roof on four posts, boxes under it"""
    o=cv(w+8,74); y=73; Y,X=grid(o); m=(X>6)&(X<w+2)&(Y>24)&(Y<y-4); tone(o,m,.2+(Y-24)/200.,[H('2c2040'),H('4a3448'),H('6e4a50')],3,.12); planks(o,8,y-22,w,y,7,seed,(1,2,2)); rect(o,6,y-24,w+2,y-20,WOOD[3]); rect(o,6,y-24,w+2,y-23,WOOD[4])
    r=rnd(seed); [(rect(o,x,y-31,x+8,y-24,c_),rect(o,x,y-31,x+8,y-29,c2)) for x,c_,c2 in ((14,RED[2],RED[3]),(27,THATCH[2],THATCH[3]),(42,LINEN[1],LINEN[2]),(56,GRASS[2],GRASS[3]),(70,THATCH[1],THATCH[2])) if x<w-12]
    for x in(3,w-1): logpost(o,x,22,y,5)
    m=F.pm(w+8,74,[(0,26),(8,4),(w,2),(w+7,26)],False); f=((Y-X*.02)%6)/6.; tone(o,m,.62-(X-w/2)/w*.4-(Y-4)/70.+(f-.5)*.3+(clump(74,w+8,seed,2)-.5)*.3,c,seed,.12); e=m&~np.roll(m,-1,0); o[e]=(*c[0],255); e=m&~np.roll(m,1,0); o[e]=(*c[-1],255); return outline(o)
def effigy():
    """a man of straw to hit"""
    o=cv(30,44); logpost(o,13,8,43,4); rect(o,3,16,27,20,WOOD[2]); rect(o,3,16,27,17,WOOD[4]); Y,X=grid(o); m=(((X-14.5)/6.)**2+((Y-9)/6.)**2<1)|((np.abs(X-14.5)<6)&(Y>14)&(Y<32)); tone(o,m,.7-(X-14)/24.,THATCH,3,.3); rect(o,9,22,21,24,RED[1]); rect(o,11,8,13,10,H('3a2636')); rect(o,16,8,18,10,H('3a2636')); line(o,(10,16),(20,30),RED[2],1); return outline(o)
def goldcolumn(h=128):
    o=cv(44,h+10); y=h+8; Y,X=grid(o); box(o,3,y,28,10,12,3,4,0,0); m=(X>=8)&(X<28)&(Y>y-h+16)&(Y<y-14); tone(o,m,.86-(X-8)/22.+np.where((X-8)%5==4,-.18,0),BL,4,.05); box(o,3,y-h+16,28,10,14,5,4,0,0)
    for yy in(y-17,y-h+18): rect(o,6,yy,30,yy+4,GLD[2]); rect(o,6,yy,30,yy+1,GLD[4]); rect(o,6,yy+3,30,yy+4,GLD[0])
    return outline(o)
def kingseat():
    """the seat of the king: steps, stone, horns and gold. Too big for whoever sits on it"""
    W=112; o=cv(W,136); y=135; Y,X=grid(o); cx=W/2
    for i,(a,b) in enumerate(((0,10),(8,20),(16,30))): rect(o,2+a,y-b,W-2-a,y-b+11,BL[3 if i%2 else 2]); rect(o,2+a,y-b,W-2-a,y-b+3,BL[5]); rect(o,2+a,y-b+3,W-2-a,y-b+4,BL[4])
    m=F.pm(W,136,[(cx-26,y-30),(cx-28,y-88),(cx-22,y-108),(cx,y-118),(cx+22,y-108),(cx+28,y-88),(cx+26,y-30)],False); tone(o,m,.62-(X-cx)/80.-(Y-y+80)/240.,BL,5,.1); e=m&~ndi.binary_erosion(m,np.ones((3,3)),iterations=2); o[e]=(*GLD[2],255); e=m&~np.roll(m,1,0); o[e]=(*GLD[4],255)
    rect(o,cx-19,y-92,cx+19,y-34,RED[2]); rect(o,cx-19,y-92,cx-15,y-34,RED[3]); rect(o,cx+14,y-92,cx+19,y-34,RED[1]); ogresign(o,cx,y-74,1.5,GLD[3])
    for s_ in(-1,1): rect(o,cx+s_*31-8,y-58,cx+s_*31+8,y-29,BL[2]); rect(o,cx+s_*31-8,y-58,cx+s_*31+8,y-54,BL[5]); rect(o,cx+s_*31-8,y-54,cx+s_*31-5,y-29,BL[3]); tusk(o,cx+s_*31,y-58,-s_,20,9); tusk(o,cx+s_*24,y-104,s_,28,9)
    rect(o,cx-19,y-46,cx+19,y-34,RED[1]); rect(o,cx-19,y-46,cx+19,y-43,RED[3]); rect(o,cx-12,y-30,cx+12,y,RED[2]); rect(o,cx-12,y-30,cx-10,y,GLD[2]); rect(o,cx+10,y-30,cx+12,y,GLD[2]); [rect(o,cx-10,y-b+3,cx+10,y-b+4,RED[1]) for b in(10,20,30)]; return outline(o)
def carpet(w=40,h=150):
    o=cv(w,h); Y,X=grid(o); tone(o,np.ones((h,w),bool),np.full((h,w),.66),RED[:4],4,.04); o[(Y%14<2)&(X>8)&(X<w-8)]=(*RED[1],255); rect(o,2,0,4,h,GLD[2]); rect(o,w-4,0,w-2,h,GLD[2]); [rect(o,x,h-2,x+2,h,GLD[1]) for x in range(0,w,4)]; return o
def horndisc(w=300,h=150):
    """floor of the throne hall, the sign of the king in the middle"""
    a=KK.arena(w,h); t=cv(w,w); t[...,3]=255; ogresign(t,w/2,w/2,w/34,(1,2,3)); z=cv2.resize((t[...,0]==1).astype(np.uint8)*255,(w,h),interpolation=cv2.INTER_AREA)>120; Y,X=np.mgrid[0:h,0:w]; d=np.hypot((X-w/2+.5)/(w/2),(Y-h/2+.5)/(h/2)); q=d<.60; tone(a,q,.40+np.where((d*20)%2<.2,-.1,0),BL,6,.08); e=(np.abs(d-.60)<.012)|(np.abs(d-.97)<.010)|(np.abs(d-.66)<.006); a[e]=(*GLD[2],255); z&=d<.58; a[z]=(*GLD[2],255); e=z&~np.roll(z,1,0); a[e]=(*GLD[4],255); e=z&~np.roll(z,-1,0); a[e]=(*GLD[0],255); return a
def lowdoor():
    """small door in a wall, for whoever carries things"""
    o=cv(50,60); y=59; KK.hole(o,3,47,8,y,BL[4]); KK.hole(o,5,45,10,y,BL[3]); KK.hole(o,9,41,14,y,H('1b1530')); Y,X=grid(o)
    for i in range(6): rect(o,9,y-i*5-4,41,y-i*5,mixc(BL[2],H('1b1530'),i/6)); rect(o,9,y-i*5-5,41,y-i*5-4,mixc(BL[4],H('1b1530'),i/6))
    return o
def exitdoor(open_=False):
    """behind the throne: the way up to the palace"""
    o=cv(74,108); y=107; Y,X=grid(o); KK.bricks(o,2,14,72,y,6,14,8); rect(o,0,8,74,16,BL[4]); rect(o,0,8,74,10,BL[5]); rect(o,0,15,74,16,GLD[2]); KK.hole(o,12,62,28,y,GLD[1]); KK.hole(o,14,60,30,y,BL[3]); z=cv(74,108); KK.hole(z,18,56,34,y,(1,1,1)); k=z[...,3]>0
    if open_: tone(o,k,.95-(Y-34)/90.,[H('4a3a6a'),H('8a5a6e'),H('d98a6a'),H('ffd090')],4,.12); q=k&(Y>y-24)&((Y//5)%2==0); o[q]=(*BL[4],255); q=k&(Y>y-24)&((Y//5)%2==1); o[q]=(*BL[2],255)
    else: d=cv(74,108); planks(d,18,30,56,y,7,4,(1,2,2)); [ (rect(d,18,yy,56,yy+5,IRN[1]),rect(d,18,yy,56,yy+1,IRN[3])) for yy in(48,72,94)]; rect(d,36,30,38,y,WOOD[0]); o[k]=d[k]
    ogresign(o,37,22,.8,GLD[3]); return outline(o)
def bench2(): o=cv(44,18); rect(o,2,6,42,11,BL[4]); rect(o,2,6,42,8,BL[5]); rect(o,2,10,42,12,BL[1]); [box(o,x,17,7,0,6,x,0,0,0) for x in(5,32)]; return outline(o)
FORT=dict(gatehouse_0=lambda:gatehouse(0),gatehouse_1=lambda:gatehouse(1),horntower_a=lambda:horntower(),horntower_b=lambda:horntower(44,100,3),horntower_c=lambda:horntower(56,150,5,False),hornbanner=lambda:hornbanner(),stoneogre_a=lambda:stoneogre(1),stoneogre_b=lambda:stoneogre(2),cypress_a=lambda:cypress(),cypress_b=lambda:cypress(46,4),hedge_a=lambda:hedge(),hedge_b=lambda:hedge(30,2),hedge_c=lambda:hedge(24,5,True),fountain=lambda:fountain(),feasthall=feasthall,forge=lambda:forge(),anvil=anvil,stall_a=lambda:stall(),stall_b=lambda:stall(RED,80,4),stall_c=lambda:stall(HED,96,6),effigy=effigy,goldcolumn=lambda:goldcolumn(),kingseat=kingseat,carpet=lambda:carpet(),horndisc=lambda:horndisc(),lowdoor=lowdoor,exitdoor_0=lambda:exitdoor(0),exitdoor_1=lambda:exitdoor(1),bench2=bench2)
if __name__=='__main__': sheet(FORT,'/home/claude/v/fort.png',900,2,(85,127,96,255))
