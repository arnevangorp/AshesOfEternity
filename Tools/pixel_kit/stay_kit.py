"""The house of the old Death and its garden (quest The House of the Old Death). Drawn with the same tools as the village: kit2 / town_kit. whole() = as it was, broken() = as it stands there now."""
from town_kit import *; import kit2 as K2
BLOOM=ramp('8a4a7e','c06a9a','e79ab4','f8c8cc','fff0e6'); WIST=ramp('4a3a86','6f58b4','9a84d8','c4b2f0','ece2ff'); ROSEC=ramp('7a2448','b83c58','e8707a','ffb0a4'); VINE=ramp('28483e','37684c','558c56','86b25e','c6da7e'); DARKI=ramp('1c1832','2a2446','3c345c','544a74')
WW,HHH=246,186; X0,X1=22,214; YT,YE,YB=32,80,166; MID=YE+38; DX=X0+88; CH=(182,200)
def retint(o,pal,fro=LEAF):
    o=o.copy(); 
    for a,b in zip(fro,pal): m=(o[...,:3]==a).all(-1); o[m,:3]=b
    return o
def whole(lit=True):
    """as it was: a gardener's house with two floors, a room behind every window"""
    old=K2.FIRE; K2.FIRE=old if lit else ramp('2a2340','352c4e','40365c','4b4068','6a5c88')
    try:
        h=roofed(SLATE,house_front,X1-X0,61,.5,(.12,.31,.69,.88),None,.84,lit,YB-YE+6,YE-YT,moss=.05,shut=True,lamp=lit); m=13; yt=23; ye=yt+YE-YT; yb=ye+YB-YE; mid=ye+MID-YE; w=X1-X0
        rect(h,m,mid,m+w,mid+5,WOOD[2]); rect(h,m,mid,m+w,mid+1,WOOD[4]); rect(h,m,mid+4,m+w,mid+5,WOOD[0])
        for x in(m+76,m+112): rect(h,x,ye+1,x+4,mid,WOOD[2]); rect(h,x,ye+1,x+1,mid,WOOD[3])
        window(h,m+89,ye+3,15,14,False,lit)
        for f in(.12,.31,.69,.88): window(h,m+int(w*f)-7,mid+11,16,14,True,lit)
    finally: K2.FIRE=old
    o=cv(WW,HHH); paste(o,h,X0-13,YT-23); return o
def flowerpot(o,x,y): rect(o,x,y,x+6,y+5,THATCH[1]); rect(o,x,y,x+6,y+1,THATCH[2]); [dot(o,x+i,y-1-i%2,BLOOM[2+i%3]) for i in range(6)]
def stem(o,q,x,y,n,dx,dy,wig=.5,bloom=None,fat=1,back=.0,leafy=.75,keep=None):
    """one vine: walks n steps, leaves on both sides, now and then a bunch of flowers"""
    for i in range(n):
        x+=dx+q.normal(0,wig); y+=dy+q.normal(0,wig*.5); X,Y=int(x),int(y)
        if not(1<X<o.shape[1]-3 and 1<Y<o.shape[0]-2) or (keep is not None and not keep[Y,X]): continue
        dot(o,X,Y,VINE[0]); fat>1 and dot(o,X+1,Y,VINE[0])
        if q.rand()<leafy:
            s=1 if q.rand()<.5 else -1; k=1+q.randint(3); rect(o,X+s-(s<0),Y-1,X+s+2-(s<0),Y+1,VINE[k]); dot(o,X+s-(s<0),Y-1,VINE[min(4,k+1)]); q.rand()<.35 and dot(o,X+s,Y+1,VINE[max(0,k-1)])
        if bloom is not None and q.rand()<.13: c=bloom; k=q.randint(1,len(c)-1); rect(o,X-1,Y-1,X+2,Y+1,c[k]); dot(o,X,Y-2,c[min(len(c)-1,k+1)]); dot(o,X-1,Y-1,c[min(len(c)-1,k+1)]); dot(o,X+1,Y+1,c[k-1])
def hang(o,q,x,y,n,c,w=3):
    """a bunch of blue rain that hangs down"""
    for j in range(n):
        a=max(1,int(w*(1-j/n)+.7))
        for i in range(-a,a): q.rand()<.86 and dot(o,x+i,y+j,c[max(0,min(4,int(3.6-j/n*2.2-(i>0)+q.normal(0,.6))))])
def blob_moss(o,q,m,n,pal=VINE):
    ys,xs=np.where(m)
    for _ in range(n):
        if not len(xs): return
        i=q.randint(len(xs)); x,y=xs[i],ys[i]; k=q.randint(1,4); w=q.randint(2,6); rect(o,x,y,x+w,y+2,pal[k]); rect(o,x,y,x+w-1,y+1,pal[min(4,k+1)]); q.rand()<.5 and dot(o,x+1,y+2,pal[k-1])
def noise(w,h,s,seed): r=rnd(seed); return cv2.resize(r.rand(h//s+3,w//s+3).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)-.5
def broken():
    q=rnd(5); H_=HHH; f=whole(False); o=cv(WW,H_); Y,X=np.mgrid[0:H_,0:WW]; n9=noise(WW,H_,9,3); n4=noise(WW,H_,4,12)
    # the rooms you look into: two floors, the wall between them, the stairs, the light that falls in
    bk=(X>X0+2)&(X<X1-2)&(Y>np.where(X<104,YT+12,YT+24+n9*14))&(Y<YB); t=np.clip(2.5-np.abs((Y-MID)/26.%2.-1.)*.2-(Y-YT-22)/(YB-YT-22)*1.5+noise(WW,H_,6,8)*1.1,0,3).astype(int); o[bk,:3]=np.array(DARKI)[t][bk]; o[bk,3]=255
    for y in range(YT+30,YB,9): m=bk&(Y==y); o[m,:3]=DARKI[0]
    sun=bk&(np.abs((X-176)+(Y-YE)*.45)<21); o[sun,:3]=np.clip(o[sun,:3]+np.array((58,52,40)),0,255).astype(np.uint8)
    for x in(70,132,168): rect(o,x,YE-14,x+3,YB,DARKI[1]); rect(o,x,YE-14,x+1,YB,WOOD[1])
    fl=bk&(Y>=MID-1)&(Y<MID+4)&(X<168+n4*20); o[fl,:3]=WOOD[2]; o[fl&(Y==MID-1),:3]=WOOD[4]; o[fl&(Y==MID+3),:3]=WOOD[0]       # the floor of the rooms above, broken off
    for x in(172,178): line(o,(x-6,MID),(x-2,MID+8),WOOD[1],2)
    bx=140; rect(o,bx,MID-15,bx+3,MID-1,WOOD[2]); rect(o,bx,MID-8,bx+24,MID-3,WOOD[2]); rect(o,bx+3,MID-11,bx+24,MID-7,LINEN[2]); rect(o,bx+3,MID-12,bx+9,MID-9,LINEN[3]); rect(o,bx+22,MID-10,bx+25,MID-1,WOOD[1]); rect(o,bx+10,MID-7,bx+18,MID-2,CLOTH[1])        # a bed upstairs
    for i in range(7): rect(o,136+i*4,YB-8-i*5,142+i*4,YB-5-i*5,WOOD[3]); rect(o,136+i*4,YB-6-i*5,142+i*4,YB-5-i*5,WOOD[0])                          # what is left of the stairs
    rect(o,146,YB-22,167,YB-20,WOOD[2]); rect(o,146,YB-22,167,YB-21,WOOD[4]); rect(o,148,YB-20,150,YB-5,WOOD[1]); rect(o,163,YB-20,165,YB-5,WOOD[1]); [(rect(o,x,YB-26,x+4,YB-22,LINEN[3]),rect(o,x+3,YB-26,x+4,YB-22,LINEN[1]),dot(o,x+4,YB-24,LINEN[2])) for x in(149,158)]     # the table with two cups
    fl=bk&(Y>YB-8+n4*8); o[fl,:3]=np.array(GRASS)[np.clip(2+noise(WW,H_,3,14)*5,0,4).astype(int)][fl]
    for x in range(98,214,12):                                                  # bare rafters
        top=(x+(6 if x<116 else -5 if x>184 else 0),YT-2+(3 if x>160 else 0)); a=(x,YE+3)
        if x in(134,194): a=(x-4,YT+24+x%7)
        line(o,top,a,WOOD[1],3); line(o,(top[0]-1,top[1]),(a[0]-1,a[1]),WOOD[3])
    line(o,(106,YT),(210,YT+4),WOOD[1],4); line(o,(106,YT-1),(196,YT+2),WOOD[3],2); line(o,(100,YE-20),(214,YE-13),WOOD[1],2); line(o,(100,YE-21),(180,YE-16),WOOD[2])
    t=retint(leaf(158,3,112),BLOOM); tr=cv(WW,H_); paste(tr,t,176-t.shape[1]//2,YB-3-t.shape[0]); m=tr[...,3]>0; m&=~((Y>YE+4)&(np.abs(X-176)>9)); o[m]=tr[m]           # a tree came up through both floors and out of the roof
    n=noise(WW,H_,7,21)*16+noise(WW,H_,3,22)*7; keep=f[...,3]>0; roof=(Y<YE+5); hole=roof&((X>92+n+(Y-YT)*.34)|(((X-54)/15.)**2+((Y-YE+24)/11.)**2<1+n*.05))
    step=np.interp(X,[0,112,122,130,136,144,150,178,196,246],[0,0,12,18,44,58,70,76,66,62])+noise(WW,H_,4,31)*7; gone=~roof&(Y<YE+step)&(X>112); door_=(np.abs(X-(DX+8))<16)&(Y>MID+3); gone|=(~roof)&(((X-84-n*.2)/10.)**2+((Y-YE-14)/14.)**2<1); gone|=(~roof)&(((X-66-n*.2)/7.)**2+((Y-MID-20)/9.)**2<1); gone&=~door_
    cut=keep&(hole|gone); front=f.copy(); front[cut]=0; ed=ndi.binary_dilation(cut,np.ones((3,3)))&(front[...,3]>0); front[ed,:3]=(front[ed,:3]*.72).astype(np.uint8); z=cv(WW,H_); sag=lambda x:int(round(max(0,(84-x))*.11))
    for x in range(WW): d=sag(x); c=front[:,x]; z[d:,x]=c[:H_-d] if d else c
    z[YB+8:,:DX-8]=0; front=z; m=front[...,3]>0; o[m]=front[m]
    c=cv(WW,H_); chimney(c,CH[0]+12,YT+10,YB-YT-12,18); stones(c,CH[0]+4,YB-34,CH[1]+18,YB,5,5); c=outline(c)[1:-1,1:-1]; r=(Y<YT+20+noise(WW,H_,4,41)*12); c[r]=0; m=c[...,3]>0; o[m]=c[m]
    for i in range(20): x=q.randint(124,236); y=YB+q.randint(-3,9); w=q.randint(4,10); h=q.randint(3,6); rect(o,x,y-h,x+w,y,STONE[1+i%3]); rect(o,x,y-h,x+w,y-h+1,STONE[4]); rect(o,x+w-1,y-h+1,x+w,y,STONE[1])
    for a,b in(((132,YB+4),(170,YB-12)),((196,YB+7),(232,YB+3)),((120,YB+9),(146,YB+6))): line(o,a,b,WOOD[1],4); line(o,(a[0],a[1]-1),(b[0],b[1]-1),WOOD[3],2)
    for i in range(20): x=q.randint(106,234); y=YB+q.randint(2,11); rect(o,x,y,x+5,y+3,SLATE[1+i%3]); rect(o,x,y,x+5,y+1,SLATE[4])
    on=o[...,3]>0; dr=(np.abs(X-(DX+8))<13)&(Y>MID+6); blob_moss(o,q,(front[...,3]>0)&(Y<YE),40); blob_moss(o,q,(c[...,3]>0),14); blob_moss(o,q,(Y>YB-12)&on&~dr,34); kp=ndi.binary_dilation(front[...,3]>0,iterations=2)&~dr
    for x,n_,dx in((24,130,.10),(28,118,.20),(34,90,.05),(20,104,.02),(58,92,.16),(66,104,-.10),(42,126,.30),(84,72,.05),(90,96,-.12)): stem(o,q,x,YB+3,n_,dx,-1.,.62,ROSEC if x in(34,58,66,90) else None,2,keep=kp)
    for x,n_ in((CH[0]+16,112),(CH[0]+24,94),(CH[0]+8,58)): stem(o,q,x,YB,n_,0,-1.,.6,None,2,keep=ndi.binary_dilation(c[...,3]>0,iterations=2))
    for x in(26,33,41,47,58,66,74,96): stem(o,q,x,YE+4,q.randint(8,26),0,1.,.35,None)
    for x in(22,30,37,44,54,70,80,90,98): hang(o,q,x,YE+3+sag(x),q.randint(9,18),WIST)
    for x in(30,44,60,DX-6,DX+4,DX+18): hang(o,q,x,MID+4+sag(x),q.randint(6,11),WIST,2)
    for x in range(104,134,6): stem(o,q,x,YT+16+q.randint(12),q.randint(10,24),.1,1.,.4,None)
    for x in(144,152,160): stem(o,q,x,MID+3,q.randint(10,20),0,1.,.4,None)
    hang(o,q,196,YE-15,12,WIST,2)
    for x in range(12,240,2):
        if abs(x-(DX+8))<18: continue
        b_=YB+4+q.randint(0,9); h=q.randint(3,8); [dot(o,x+(j>4),b_-j,GRASS[1+min(3,j//2)]) for j in range(h)]
    for i in range(96):
        x=q.randint(10,240); y=YB+3+q.randint(0,10); h=q.randint(3,11)
        if abs(x-(DX+8))<17: continue
        [dot(o,x,y-j,VINE[1+(j>h*.5)]) for j in range(h)]; dot(o,x+1,y-h//2,VINE[3]); p=(BLOOM,WIST,ROSEC,LINEN,BLOOM)[q.randint(5)]; rect(o,x-1,y-h-1,x+2,y-h+1,p[2]); dot(o,x,y-h-2,p[3]); dot(o,x-1,y-h-1,p[3]); q.rand()<.4 and dot(o,x+1,y-h,p[1])
    return outline(o)
def bed(w,h,pal,seed,dense=1.):
    """a drift of flowers that lies on the grass; you walk through it"""
    q=rnd(seed); o=cv(w+8,h+16); n=noise(w+8,h+16,7,seed)
    for i in sorted(range(int(w*h*.034*dense)),key=lambda i:0):
        a=q.rand()*6.28; r=q.rand()**.6; x=int(w/2+4+math.cos(a)*r*w/2); y=int(h/2+13+math.sin(a)*r*h/2)
        if n[min(y,h+15),x]<-.32: continue
        s_=q.randint(3,8); c=pal[q.randint(len(pal))] if isinstance(pal[0],list) else pal
        [dot(o,x,y-j,VINE[1+(j>s_*.6)]) for j in range(s_)]; dot(o,x-1,y-1,VINE[2]); dot(o,x+1,y-2,VINE[3]); k=q.randint(1,4) if len(c)>4 else q.randint(1,3); rect(o,x-1,y-s_-1,x+2,y-s_+1,c[k]); dot(o,x,y-s_-2,c[min(len(c)-1,k+1)]); dot(o,x-1,y-s_-1,c[min(len(c)-1,k+1)]); q.rand()<.4 and dot(o,x+1,y-s_,c[k-1])
    return o
def lilies(w,h,seed):
    """white lilies, his own flower"""
    q=rnd(seed); o=cv(w+10,h+20); P=sorted([(q.randint(4,w+4),q.randint(16,h+18)) for _ in range(int(w*h*.018))],key=lambda p:p[1])
    for x,y in P:
        s_=q.randint(7,13); [dot(o,x,y-j,VINE[1+(j>s_*.5)]) for j in range(s_)]; line(o,(x,y-1),(x-3,y-5),VINE[2]); line(o,(x,y-2),(x+3,y-6),VINE[3]); t=y-s_
        for a,b,k in((-2,-1,3),(-1,0,3),(0,0,2),(1,0,2),(2,-1,3),(-1,-1,3),(1,-1,3),(0,-1,1),(-2,-2,3),(2,-2,2),(0,-2,3)): dot(o,x+a,t+b,LINEN[k])
        dot(o,x,t-1,FIRE[3])
    return o
def rosearch():
    import ruins_kit as RK; o=np.pad(RK.arch(44,78,16,4),((14,4),(12,12),(0,0))); q=rnd(3); m=o[...,3]>0; h,w=m.shape; kp=ndi.binary_dilation(m,iterations=3)
    for x in(20,26,w-26,w-20): stem(o,q,x,h-6,86,.0,-1.,.6,ROSEC,2,keep=kp)
    ys,xs=np.where(m&(np.mgrid[0:h,0:w][0]<44)); 
    for i in range(46): k=q.randint(len(xs)); stem(o,q,xs[k],ys[k],q.randint(4,12),q.normal(0,.5),.6,.6,ROSEC,1)
    return outline(o)
def bench2():
    """the bench in front of the house, with his cup and one for somebody else"""
    o=cv(46,30); rect(o,2,3,44,7,WOOD[3]); rect(o,2,3,44,4,WOOD[4]); rect(o,2,9,44,12,WOOD[2]); [rect(o,x,2,x+3,28,WOOD[1]) for x in(4,39)]; rect(o,1,15,45,20,WOOD[3]); rect(o,1,15,45,16,WOOD[4]); rect(o,1,19,45,21,WOOD[1])
    for x in(12,29): rect(o,x,11,x+5,16,LINEN[3]); rect(o,x+3,11,x+5,16,LINEN[2]); rect(o,x,11,x+5,12,LINEN[1]); dot(o,x+5,13,LINEN[2]); dot(o,x+5,14,LINEN[1])
    q=rnd(4); stem(o,q,5,28,22,.1,-1.,.4,WIST,1); stem(o,q,41,28,16,-.1,-1.,.4,WIST,1); return outline(o)
def swing(h=74):
    """hangs in the big tree"""
    o=cv(26,h); [rect(o,x,0,x+1,h-6,WALL[1]) for x in(4,21)]; rect(o,2,h-7,24,h-4,WOOD[3]); rect(o,2,h-7,24,h-6,WOOD[4]); rect(o,2,h-4,24,h-3,WOOD[1]); q=rnd(2); stem(o,q,4,h-8,40,0,-1.,.3,BLOOM,1); return o
if __name__=='__main__':
    A=[whole(),broken()]; Z=4; S_=Image.new('RGB',(WW*Z*2+60,HHH*Z+30),(94,132,96)); [S_.paste(Image.fromarray(a).resize((a.shape[1]*Z,a.shape[0]*Z),0),(10+i*(WW*Z+20),10),Image.fromarray(a).resize((a.shape[1]*Z,a.shape[0]*Z),0)) for i,a in enumerate(A)]; S_.save('/tmp/h/house.png')
