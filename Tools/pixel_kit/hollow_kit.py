"""Pieces for the third island (Hollow Crossing), after ConceptArt/Undead_level1_shore_and_road.png: violet stone, dark teal grass, water that gives light, lanterns, ruins with red roofs.
Everything is drawn here; nothing is cut out of the picture. Importing this file turns the shared colours into those of this island."""
from ash_place import *; import ash_kit as AK, ash_place as AP, ruins_kit as RK, plan as PLN, place as PLC, terrain as TR, cave_kit as CK, keep_kit as KK, lily_kit as LK, camp_kit as CP, fort_kit as FK, town_kit as TK, kit as K1, kit2 as K2
turn=AK.turn
turn(GRASS,'1f3c4e','2a5160','37686e','4d8a86','7cc4b0'); turn(LEAF,'3e1e58','66307e','9646a6','c06cc8','e8a4ec'); turn(PINE,'161a3a','1e2750','293a66','37507c','4d6f94'); turn(TRUNK,'241c38','3a2c4c','584660','7c6478'); turn(WOOD,'281c30','44303e','6a4a50','90696a','b8948a'); turn(THATCH,'44203a','6a3049','8a4258','a85c6a','cc8c90')
turn(WALL,'585280','7d759f','a49bc0','cdc5dd'); turn(STONE,'383354','544d78','787099','a097bd','d0c8e0'); turn(ROCK,'14132a','211e3e','302b52','443d6c','665d90'); turn(DIRT,'474070','665d92','8078a8','988fbc','b6aed2'); turn(SOIL,'26264a','383766','4e4c82','6a67a0'); turn(WATER,'103a58','14506c','1b6a7c','34aaa6','78e6d2','e0fff4'); turn(FLOOR,'14162e','1e2142','2a2e58')
hasattr(RK,'MOSS') and turn(RK.MOSS,'2a5a62','3f8a84','7cd0b4'); AK.LIL[:]=ramp('5a5688','7e7ab0','a29ed0','c6c2ea','ebe8ff'); AK.EMB[:]=ramp('27566a','32808a','44b4a8','84ead0','eafff4')
for m_ in(PLN,PLC,RK,LK,CK,CP,FK,KK,TK):
    for n_ in('P_','BL','ST','SST'):
        q_=getattr(m_,n_,None)
        if isinstance(q_,list) and len(q_)>=5: L_=ramp('2d2848','48416c','6d6592','938ab4','bcb3d4','e4ddf0'); q_[:]=L_[:len(q_)] if len(q_)<=6 else q_
PLN.SST[:]=ramp('332d52','5b5280','857ca8','a89fc6','d4cce6')
SZ=TR.SZ; pn=TR.pn; h2=lambda a:a[::2,::2]
TEAL=[H(c) for c in('1c6a78','35c4b0','8ff8dc','f2fffa')]; PINK=[H(c) for c in('7a3a8a','d868d0','ffc4f4')]; SANDC=[H(c) for c in('7c7696','a49cb2','c0b6c2','d6ccd0','ebe4e2')]; INKB=H('0d1230')
def mossy():
    """dark teal grass with the plates of the rock showing through"""
    g=AK.recolor(np.dstack([TR.grass(),np.full((SZ,SZ),255,np.uint8)]),[GRASS[0],AK.mixc(GRASS[0],GRASS[1],.6),GRASS[1],AK.mixc(GRASS[1],GRASS[2],.55),GRASS[2]],2,99)[...,:3]; d,t=AK.slabs(26,9); k=pn(32,4)*.6+pn(16,8)*.4; m=k>.60; g[m]=np.where((t[m]>.5)[:,None],AK.mixc(ROCK[2],GRASS[1],.35),AK.mixc(ROCK[3],GRASS[1],.35)); g[m&(d<1.3)]=ROCK[1]; r=rnd(3); a=r.rand(SZ,SZ); g[(a>.9965)]=TEAL[1]; return g
def sand():
    P=np.zeros((SZ,SZ,3),np.uint8); k=pn(32,8)*.6+pn(8,3)*.4; P[:]=SANDC[2]; P[k>.60]=SANDC[3]; P[k<.40]=AK.mixc(SANDC[1],SANDC[2],.5); a=rnd(2).rand(SZ,SZ); P[a<.02]=SANDC[1]; P[a>.985]=SANDC[4]; return P
def s_moss(t,q,fy,n): AK.put_(t,(q>.5)&(q<.56),GRASS[0]); AK.put_(t,(q>.56)&(q<.61)&(fy>.2),GRASS[2])
def s_shore(t,q,fy,n): e=.62+(n-.5)*.08; AK.put_(t,(q>.5)&(q<e),AK.mixc(SANDC[0],WATER[0],.45)); AK.put_(t,(q>=e)&(q<e+.05),WATER[5]); AK.put_(t,(q>=e+.05)&(q<e+.13)&(n>.35),WATER[4]); AK.put_(t,(q>=e+.13)&(q<e+.24)&(n>.5),WATER[3]); AK.put_(t,(q>.44)&(q<=.5),GRASS[0])
def s_sand(t,q,fy,n): AK.put_(t,(q>.5)&(q<.55),SANDC[0]); AK.put_(t,(q>.55)&(q<.60)&(n>.5),SANDC[1])
def s_road(t,q,fy,n): AK.put_(t,(q>.5)&(q<.56),DIRT[1]); AK.put_(t,(q>.5)&(q<.55)&(fy>.2),DIRT[0]); AK.put_(t,(q>.42)&(q<=.5)&(n>.3),GRASS[0])
A_=PLC._at; A_['land']=h2(TR.atlas(mossy(),.20,81,s_moss)); A_['path']=h2(TR.atlas(AK.road(),.22,11,s_road)); A_['water']=h2(TR.atlas(TR.water(),.18,51,s_shore)); A_['woods']=h2(TR.atlas(AK.basalt_tex(),.24,21,AK.s_black)); A_['cliff']=AK.basalt_face(); A_['sand']=h2(TR.atlas(sand(),.22,33,s_sand))
# ---------------------------------------------------------------- what people left behind
def bricks(o,m,seed=1,C=None,bw=13,bh=8,lit=0.):
    """pale stones over a mask, light from the upper left"""
    C=C or RK.P_; h,w=m.shape; Y,X=np.mgrid[0:h,0:w]; r=rnd(seed); j=Y//bh; off=(j%2)*(bw//2); i=(X+off)//bw; t=r.rand(h//bh+2,w//bw+3)[j,i]; b=np.where(t>.80,4,np.where(t<.22,2,3)); u=(X+off)%bw; v=Y%bh; b=np.where(v==0,np.minimum(b+1,5),b); b=np.where((v==bh-1)|(u==bw-1),b-1,b); b=np.where((v==bh-1)&(t<.5),b-1,b); C=[np.array(c) for c in C]; o[m,:3]=np.array(C)[np.clip(b,0,len(C)-1)][m]; o[m,3]=255
def vines(o,x,y,n,seed=1):
    r=rnd(seed)
    for k in range(n):
        xx=x+r.randint(-9,10); L=r.randint(5,22)
        for q in range(L): xx+=r.randint(-1,2); 
        for q in range(L): X=x+int(math.sin(q*.5+k)*2)+k*3-n; rect(o,X,y+q,X+2,y+q+1,GRASS[2+(q+k)%2]); (q%4==k%4) and rect(o,X-1,y+q,X+3,y+q+2,GRASS[3 if q%3 else 4])
def redroof(o,x0,x1,y,h,seed=1,lean=0,gone=.2):
    """what is left of a roof: a ridge pole on two posts, rafters, and red boards of which some have slid off"""
    r=rnd(seed); n=max(2,int((x1-x0)//7)); X=lambda i,k:x0+i*7+int(lean*(h-k)*.35)
    for i in (0,n): rect(o,X(i,h)-1,y-6,X(i,h)+3,y+12,WOOD[1])
    for i in range(0,n+1): [rect(o,X(i,k),y-h+k,X(i,k)+2,y-h+k+1,WOOD[2 if i%2 else 1]) for k in range(int(h))]
    for q in(.33,.72): k=int(h*q); rect(o,X(0,k),y-h+k,X(n,k)+2,y-h+k+2,WOOD[1])
    for i in range(n):
        u=r.rand(); a,b=(0,int(h)) if u>gone*1.6 else ((int(h*r.uniform(.3,.5)),int(h)) if u>gone*.7 else (0,int(h*r.uniform(.35,.6)))); c=2+(r.rand()<.4)
        if u<gone*.35: continue
        for k in range(a,b): rect(o,X(i,k),y-h+k,X(i,k)+7,y-h+k+1,THATCH[c if (k-a+i*4)%12 else 1]); rect(o,X(i,k),y-h+k,X(i,k)+1,y-h+k+1,THATCH[min(4,c+1)]); rect(o,X(i,k)+6,y-h+k,X(i,k)+7,y-h+k+1,THATCH[0])
        rect(o,X(i,a),y-h+a,X(i,a)+7,y-h+a+1,THATCH[4]); rect(o,X(i,b),y-h+b-1,X(i,b)+7,y-h+b+1,THATCH[0])
    rect(o,X(0,0)-4,y-h-3,X(n,0)+5,y-h+1,WOOD[3]); rect(o,X(0,0)-4,y-h-3,X(n,0)+5,y-h-2,WOOD[4]); rect(o,X(0,0)-4,y-h,X(n,0)+5,y-h+1,WOOD[1])
def gnarl(h=96,seed=1):
    """a dead tree, thick and pale, that ends in a few claws"""
    w=int(h*1.2); o=cv(w,h+8); r=rnd(seed); c=AK.LIL
    def grow(x,y,L,a,w0,d):
        a2=a+r.uniform(-.25,.25); x1,y1=x+math.cos(a)*L*.5,y-math.sin(a)*L*.5; x2,y2=x1+math.cos(a2)*L*.5,y1-math.sin(a2)*L*.5
        for p,q,u,v in((x,y,x1,y1),(x1,y1,x2,y2)):
            n=int(max(abs(u-p),abs(v-q)))+1
            for i in range(n+1): t=i/n; ww=max(2,int(round(w0*(1-.18*t)))); X,Y=p+(u-p)*t,q+(v-q)*t; rect(o,X-ww//2,Y,X-ww//2+ww,Y+1,c[2]); dot(o,X-ww//2,Y,c[4]); ww>3 and dot(o,X-ww//2+1,Y,c[3]); dot(o,X-ww//2+ww-1,Y,c[0]); ww>4 and dot(o,X-ww//2+ww-2,Y,c[1])
        if d>=3 or L<9: return
        for s_ in(-1,1): grow(x2,y2,L*r.uniform(.62,.86),a2+s_*r.uniform(.38,.72),w0*.64,d+1)
    grow(w//2,h,h*.34,math.pi/2+r.uniform(-.14,.14),max(8,h*.11),0)
    for s_ in(-1,1): line(o,(w//2+s_*2,h-6),(w//2+s_*int(h*.13),h+5),c[3 if s_<0 else 1],4)
    return trim(outline(o))
def ruin(w=84,h=46,seed=1,door=.35,win=(.75,),roof=(.1,.75),rh=30,lean=.3,gable=False):
    """the front of a house nobody lives in: a broken wall, a dark door, a bit of roof"""
    H_=h+rh+34; o=cv(w+34,H_+6); y=H_; x0=14; r=rnd(seed); Y,X=np.mgrid[0:H_+6,0:w+34]; top=[]; t=h
    for i in range(w//6+1): t=np.clip(t+r.choice([-8,-8,0,0,0,8]),h*.55,h+8); top.append(t)
    if gable: top=[h*.62+(1-abs(i-(w/12))/(w/12))*rh*.8+r.randint(0,3)*4 for i in range(w//6+1)]
    tt=np.array(top)[np.clip((X-x0)//6,0,w//6)]; back=(X>=x0+4)&(X<x0+w-5)&(Y>=y-h*.95)&(Y<y-6); bricks(o,back&(Y<y-h*.3),seed+9,[INKB,ROCK[0],ROCK[1],ROCK[2],ROCK[2],ROCK[3]])        # the back wall inside
    if roof: redroof(o,x0+int(w*roof[0]),x0+int(w*roof[1]),y-int(h*.78),rh,seed+2,lean)
    m=(X>=x0)&(X<x0+w)&(Y>=y-tt)&(Y<y); bricks(o,m,seed); q=m&~np.roll(m,1,0); o[q,:3]=RK.P_[5] if len(RK.P_)>5 else RK.P_[4]
    side=(X>=x0+w)&(X<x0+w+8)&(Y>=y-tt[0,x0+w-2]-(X-x0-w)*.5+3)&(Y<y-(X-x0-w)*.6); bricks(o,side,seed+4,[ROCK[0],ROCK[1],ROCK[2],RK.P_[1],RK.P_[1],RK.P_[2]])
    dx=x0+int(w*door); d=((X>=dx-11)&(X<dx+11)&(Y>=y-32)&(Y<y))|((np.hypot(X-dx+.5,(Y-y+32))<11)&(Y<y-31)); e=ndi.binary_dilation(d,np.ones((3,3)),iterations=3)&m&~d; o[e,:3]=RK.P_[4]; o[e&((X+Y)%8<1),:3]=RK.P_[1]; o[d,:3]=INKB; o[d&(Y>y-6),:3]=ROCK[1]; o[d]=np.where(True,o[d],0); o[d,3]=255
    for v in win: wx=x0+int(w*v); rect(o,wx-8,y-44,wx+8,y-22,RK.P_[4]); rect(o,wx-6,y-42,wx+6,y-24,INKB); rect(o,wx-1,y-42,wx+1,y-24,ROCK[1]); rect(o,wx-8,y-23,wx+9,y-20,RK.P_[5] if len(RK.P_)>5 else RK.P_[4])
    for k in range(3): vines(o,x0+r.randint(4,w-6),int(y-tt[0,x0+10]*.8),r.randint(1,4),seed+k)
    for x in range(x0-6,x0+w+8,r.randint(9,15)): paste(o,tuft(seed+x,AK.EMB) if r.rand()<.5 else tuft(seed+x),x,y-5)
    return trim(outline(o))
def planks(o,m,seed=1):
    Y,X=np.mgrid[0:m.shape[0],0:m.shape[1]]; r=rnd(seed); k=r.rand(400)[X//7]; u=X%7; b=np.where(k>.7,3,2); b=np.where(u==0,4,np.where(u==6,1,b)); b=np.where((Y+(k*40).astype(int))%23==0,1,b); o[m,:3]=np.array([np.array(c) for c in WOOD])[b][m]; o[m,3]=255
def ghosthouse(kind='front',w=96,seed=1,holes=(),gone=None,door=.6,wins=(.2,),chim=None,wh=40,rh=42,lit=None,vine=3,wood=False):
    """a house like those of the first two islands (kit2.py), but of the pale stone of this island, and nobody has mended it for a very long time. The roof sits on the walls; holes = (x,y,w,h) in the roof;
    gone = (side, part): that part of the roof has fallen in, you see the bare beams and the broken wall"""
    F_=[WOOD[0],WOOD[1],WOOD[2],WOOD[3],WOOD[3],WOOD[4]] if wood else RK.P_; K=K2; keep={n:getattr(K,n) for n in('plaster','stones','post','window','door','lantern')}; info={}; r=rnd(seed)
    def wall(o,x0,y0,x1,y1,sd,*a): Y,X=np.mgrid[0:o.shape[0],0:o.shape[1]]; m=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1+5); (planks if wood else bricks)(o,m,sd); info.update(x0=x0,x1=x1,ye=y0+6 if kind=='front' else y0+4,yb=y1+5); q=m&(Y<y0+15); o[q,:3]=(o[q,:3]*.62).astype(np.uint8); [rect(o,xx,yy,xx+(9 if k%2 else 6),yy+7,F_[4]) or rect(o,xx,yy,xx+(9 if k%2 else 6),yy+1,F_[-1]) or rect(o,xx,yy+7,xx+9,yy+8,F_[2]) for k,yy in enumerate(range(int(y0)+10,int(y1)-2,8)) for xx in(x0,)]
    def win(o,x,y,ww=15,hh=14,*a): L=lit and abs(x-info['x0']-lit*w)<14; rect(o,x-2,y-2,x+ww+2,y+hh+2,F_[4]); rect(o,x-2,y-2,x+ww+2,y-1,F_[-1]); rect(o,x,y,x+ww,y+hh,TEAL[1] if L else INKB); L and rect(o,x+2,y+2,x+ww-2,y+hh-2,TEAL[2]); rect(o,x+ww//2,y,x+ww//2+1,y+hh,WOOD[1]); rect(o,x,y+hh//2,x+ww,y+hh//2+1,WOOD[1]); not L and rect(o,x+ww//2+1,y+1,x+ww-1,y+hh//2,ROCK[2]); rect(o,x-3,y+hh+1,x+ww+3,y+hh+3,F_[-1]); rect(o,x-3,y+hh+3,x+ww+3,y+hh+4,F_[1])
    def dor(o,x,y): Y,X=np.mgrid[0:o.shape[0],0:o.shape[1]]; c=x+8; d=((np.abs(X-c+.5)<10)&(Y>=y-24)&(Y<y))|((np.hypot(X-c+.5,Y-y+24)<10)&(Y<y-23)); e=ndi.binary_dilation(d,np.ones((3,3)),iterations=3)&~d&(Y<y); o[e,:3]=F_[4]; e2=e&((X+Y)%9<1); o[e2,:3]=F_[2]; o[d,:3]=INKB; o[d|e,3]=255; q=d&(X<c-3)&(Y>y-22); o[q,:3]=WOOD[1]; o[q&((X-c)%3==0),:3]=WOOD[2]; rect(o,c-13,y-1,c+13,y+3,F_[4]); rect(o,c-13,y-1,c+13,y,F_[-1]); rect(o,c-13,y+3,c+13,y+4,F_[1])
    no=lambda *a,**k:None; st=lambda o,xa,ya,xb,yb_,*a:keep['stones'](o,xa,ya,xb,yb_,*a) if xb-xa<20 else None
    try:
        for n,f in(('plaster',wall),('stones',st),('post',no),('window',win),('door',dor),('lantern',no)): setattr(K,n,f)
        o=K.house_front(w,seed,door,wins,None,chim,False,wh,rh,False,.012,False,False,False) if kind=='front' else K.house_gable(w,seed,False,False,True,wh,rh)
    finally: [setattr(K,n,f) for n,f in keep.items()]
    hh,ww=o.shape[:2]; Y,X=np.mgrid[0:hh,0:ww]; x0,x1,ye,yb=[int(info[k]) for k in('x0','x1','ye','yb')]; a=o[...,3]>0
    is_=lambda C:np.logical_or.reduce([(np.abs(o[...,:3].astype(int)-np.array(c)[None,None]).sum(-1)<4) for c in C])
    if kind!='front':
        g=a&(Y<ye)&(Y>14)&(is_(WOOD)|is_(FIRE))&(np.abs(X-(x0+x1)/2)<(x1-x0)/2*(Y-12)/(ye-12.)); g=ndi.binary_closing(g,iterations=2)&a&~is_(THATCH); bricks(o,g,seed+5); c=(x0+x1)//2; y=ye-22; m=(np.hypot(X-c+.5,Y-y)<8)&g; e=ndi.binary_dilation(m,np.ones((3,3)),iterations=2)&g&~m; o[e,:3]=F_[4]; o[m,:3]=INKB; q=g&(ndi.binary_dilation(is_(THATCH),np.ones((3,3)),iterations=4)); o[q,:3]=(o[q,:3]*.6).astype(np.uint8)
        for yy in range(8,ye+4):                                             # dark under the two roof halves
            xs=np.where(o[yy,:,3]>0)[0]
            if len(xs): z=o[yy,xs[0]:xs[-1]+1]; z[z[:,3]==0]=(*INKB,255)
    o=AK.burn(o,seed,holes)
    if gone:                                                                 # one end has fallen in
        side,part=gone; f=X if side>0 else ww-1-X; e=int(ww*(1-part)); jag=np.array([r.randint(-5,6) for _ in range(hh//5+2)])[Y//5]; roof=(Y<ye+7); cut_=roof&(f>e+jag+(Y-ye)*.12); old=o.copy(); o[cut_]=0; xs=(e,x1-1) if side>0 else (x0,ww-1-e)
        t=np.cumsum([r.choice([-7,0,0,0,7]) for _ in range(ww//8+2)]); t=np.clip(t,-9,14); t=t[X//8]; wl=(X>=x0)&(X<x1)&(Y<ye+14)&(f>e-6); back=wl&(Y>=ye-16+t*.4)&cut_; bricks(o,back,seed+9,[INKB,ROCK[0],ROCK[1],ROCK[2],ROCK[2],ROCK[3]])
        for x in range(xs[0]+4,xs[1]-1,11): L_=r.randint(8,rh-8); [rect(o,x,y,x+3,y+1,WOOD[2]) or rect(o,x,y,x+1,y+1,WOOD[3]) or rect(o,x+2,y,x+3,y+1,WOOD[1]) for y in range(ye-L_,ye+4)]
        rect(o,min(xs)-2,ye-19,max(xs)-3 if side>0 else max(xs),ye-16,WOOD[2]); rect(o,min(xs)-2,ye-19,max(xs)-3 if side>0 else max(xs),ye-18,WOOD[3])
        fr=wl&(Y>=ye+2-np.clip(t,-4,10))&cut_&(f>e-2); bricks(o,fr,seed+1); q=fr&~np.roll(fr,1,0); o[q,:3]=F_[-1]
        dk=np.logical_or.reduce([(np.abs(o[...,:3].astype(int)-(np.array(c)*.62).astype(np.uint8)).sum(-1)<4) for c in RK.P_])&(f>e-4)&(Y>=ye-6)&(Y<ye+12); o[dk,:3]=np.clip(o[dk,:3]/.62,0,255).astype(np.uint8); bd=ndi.binary_dilation(cut_)&~cut_&roof&(o[...,3]>0)&(f<=e+jag+(Y-ye)*.12+1)&(Y<ye); o[bd,:3]=THATCH[0]
        for k in range(5): xx=xs[0]+r.randint(0,max(2,xs[1]-xs[0])); rect(o,xx,yb-4,xx+8,yb+1,THATCH[2+k%2]); rect(o,xx,yb-4,xx+8,yb-3,THATCH[4]); rect(o,xx,yb,xx+8,yb+1,THATCH[0])
    for k in range(vine): xx=x0+int((k+.5)/vine*(x1-x0))+r.randint(-6,7); (o[ye+8,min(ww-1,max(0,xx)),3]>0) and vines(o,xx,ye+3,r.randint(1,4),seed+k)
    for x in range(x0-7,x1+8 if not wood else x0-8,9): r.rand()<.6 and paste(o,tuft(seed+x,AK.EMB) if r.rand()<.4 else tuft(seed+x),x,yb-6)
    return trim(outline(o))
def lantern(flip=False,h=58,k=0):
    """a post with a hook, and light that nobody lit"""
    o=cv(46,h+10); y=h+8; logpost(o,8,8,y,5); rect(o,3,12,34,16,WOOD[2]); rect(o,3,12,34,13,WOOD[4]); rect(o,3,15,34,16,WOOD[0]); line(o,(12,24),(20,16),WOOD[2],2); line(o,(29,16),(29,21),IR_[1],1); rect(o,24,21,35,24,IR_[2]); rect(o,26,19,33,21,IR_[1]); rect(o,24,24,35,37,TEAL[0]); rect(o,25,25,34,36,TEAL[1]); rect(o,27,27,32,35,TEAL[2]); rect(o,28,29+k%2,31,34,TEAL[3]); [rect(o,x,24,x+1,37,IR_[1]) for x in(24,34)]; rect(o,24,37,35,39,IR_[2]); rect(o,28,39,31,42,TEAL[1]); o=outline(o); return trim(o[:,::-1] if flip else o)
IR_=[H(c) for c in('12142c','23264a','3a3e68','5c6290')]
def monolith(h=60,w=16,light=None,seed=1,cut_=False):
    """a standing stone; some have a line of light in them"""
    o=cv(w+14,h+16); x,y=3,h+13; r=rnd(seed); C=RK.P_; f=int(w*.68); t=y-h; rect(o,x,t,x+f,y,C[3]); rect(o,x+f,t,x+w,y-2,C[1]); rect(o,x,t,x+2,y,C[4]); m=pm_(o,[(x,t),(x+4,t-6),(x+w,t-6),(x+f,t)]); o[m]=(*C[5 if len(C)>5 else 4],255)
    for _ in range(h//9): yy=r.randint(t+4,y-3); xx=r.randint(x+2,x+f-3); rect(o,xx,yy,xx+r.randint(2,6),yy+1,C[2]); 
    if light: L=TEAL if light=='t' else [PINK[0],PINK[1],PINK[2],H('ffffff')]; hh=int(h*.34); a=x+f//2-3; rect(o,a,t+8,a+6,t+8+hh,L[0]); rect(o,a+1,t+9,a+5,t+7+hh,L[1]); rect(o,a+2,t+11,a+4,t+5+hh,L[2])
    moss_=[rect(o,x+r.randint(-1,w-3),y-r.randint(1,7),x+r.randint(3,w),y+1,GRASS[2]) for _ in range(4)]; return trim(outline(o))
def pm_(o,p): return F.pm(o.shape[1],o.shape[0],p,False)
def stake(h=34,seed=1):
    """an old pile in the water with a ring of light around it"""
    o=cv(26,h+14); y=h+6; Y,X=np.mgrid[0:h+14,0:26]; e=((X-12.5)/11.)**2+((Y-y)/4.4)**2; o[(e<1)&(e>.62)]=(*WATER[4],255); o[(e<.4)]=(*WATER[2],255); logpost(o,9,y-h,y,7); rect(o,9,y-h,16,y-h+3,WOOD[4]); rect(o,9,y-5,16,y,WOOD[0]); return o
def pier(L=96,d=26,seed=1,stairs=0):
    """red-brown boards on piles, some are gone"""
    o=cv(L+8,d+40); r=rnd(seed); y0=12
    for x in range(4,L-4,26): logpost(o,x+3,y0+d-3,y0+d+20,6); o[y0+d+17:y0+d+22,x:x+13]=np.where(o[y0+d+17:y0+d+22,x:x+13,3:]>0,o[y0+d+17:y0+d+22,x:x+13],0); rect(o,x,y0+d+19,x+12,y0+d+21,WATER[4])
    for x in range(4,L+2,7):
        if r.rand()<.10: continue
        a=r.randint(0,3); b=r.randint(0,4); c=THATCH if r.rand()<.65 else WOOD; k=2+(r.rand()<.4); rect(o,x,y0+a,x+7,y0+d-b,c[k]); rect(o,x,y0+a,x+1,y0+d-b,c[min(4,k+1)]); rect(o,x+6,y0+a,x+7,y0+d-b,c[0]); rect(o,x,y0+d-b,x+7,y0+d-b+3,c[0]); dot(o,x+3,y0+5,WOOD[0]); dot(o,x+3,y0+d-6,WOOD[0])
    for x in(4,L//2,L-6): logpost(o,x,y0-10,y0+6,6); rect(o,x,y0-10,x+6,y0-8,WOOD[4])
    return outline(o)
def seahut():
    """the house on piles in the water, light in the window, a net to dry. Somebody still lives in it"""
    o=cv(190,190); r=rnd(4); y=150
    for x in(18,50,84,118,150): logpost(o,x,y-6,y+30,7); rect(o,x-5,y+27,x+12,y+29,WATER[4]); rect(o,x-3,y+29,x+10,y+30,WATER[3])
    for x in range(8,172,8): c=WOOD; k=3 if r.rand()<.6 else 2; rect(o,x,y-22,x+8,y,c[k]); rect(o,x,y-22,x+1,y,c[4]); rect(o,x+7,y-22,x+8,y,c[1]); rect(o,x,y,x+8,y+4,c[1])
    h=ghosthouse(w=104,seed=6,holes=((66,30,24,16),),door=.50,wins=(.17,.82),lit=.17,wh=42,rh=40,vine=0,wood=True); paste(o,h,88-h.shape[1]//2,y-11-h.shape[0]+3)
    logpost(o,6,y-60,y+22,6); rect(o,2,y-58,30,y-54,WOOD[3]); [line(o,(8+i*4,y-54),(10+i*3,y-20+(i%2)*4),H('b8b4d8'),1) for i in range(5)]; [line(o,(8,y-50+i*7),(26,y-48+i*7),H('9a96c4'),1) for i in range(5)]
    [rect(o,128,y+4+k*7,144,y+7+k*7,WOOD[3]) for k in range(3)]; rect(o,127,y,129,y+26,WOOD[2]); rect(o,143,y,145,y+26,WOOD[2]); return outline(o)
def spout(h=70):
    """light that comes up out of the water"""
    o=cv(74,h+20); Y,X=np.mgrid[0:h+20,0:74]; y=h+6; e=((X-37)/35.)**2+((Y-y)/11.)**2; r=rnd(3); o[(e<1)&(e>.80)]=(*WATER[3],255); o[(e<.56)&(e>.40)]=(*WATER[4],255); o[(e<.16)]=(*WATER[5],255)
    for i in range(11): x=37+r.randint(-13,14); L=int((h-10)*(1-abs(x-37)/20.)*r.uniform(.5,1)); rect(o,x,y-L,x+2,y,TEAL[1+(i%3>0)]); rect(o,x,y-L//2,x+1,y,TEAL[3])
    return o
def boardwalk(L=374,d=24,drop_=22):
    """from the beach to the house in the water: old boards on piles, two steps down in the middle"""
    o=cv(L+12,d+drop_+48); r=rnd(8); f=lambda x:12+(0 if x<L*.40 else int(min(1,(x-L*.40)/(L*.16))*drop_/6)*6)
    for x in range(8,L-6,34): y0=f(x); logpost(o,x+2,y0+d-2,y0+d+22,6); rect(o,x-4,y0+d+20,x+14,y0+d+22,WATER[4]); rect(o,x-2,y0+d+22,x+11,y0+d+23,WATER[3])
    for x in range(4,L+2,7):
        y0=f(x); a=r.randint(0,3); b=r.randint(0,4); c=WOOD if r.rand()<.72 else THATCH; k=2+(r.rand()<.55); rect(o,x,y0+a,x+7,y0+d-b,c[k]); rect(o,x,y0+a,x+1,y0+d-b,c[4]); rect(o,x+6,y0+a,x+7,y0+d-b,c[1]); rect(o,x,y0+d-b,x+7,y0+d-b+4,c[0]); dot(o,x+3,y0+5,WOOD[0]); dot(o,x+3,y0+d-6,WOOD[0])
    for x in range(4,L,56): y0=f(x); logpost(o,x,y0-9,y0+6,6); rect(o,x,y0-9,x+6,y0-7,WOOD[4])
    return outline(o)
def cairn(kind=0):
    """rocks in the sea, white around the foot"""
    a=AK.basalt((44,62,80)[kind],(34,46,40)[kind],kind+41); a=trim(a); o=cv(a.shape[1]+26,a.shape[0]+14); h,w=o.shape[:2]; Y,X=np.mgrid[0:h,0:w]; n=clump(h,w,kind+3,3); e=((X-w/2)/(w/2-1))**2+((Y-h+11)/9.)**2; o[(e<1)&(e>.66)&(n>.2)]=(*WATER[4],255); o[(e<.72)&(e>.5)&(n>.5)]=(*WATER[5],255); paste(o,a,13,h-a.shape[0]-8); return o
def flowers(seed=1):
    """small lights in the grass"""
    r=rnd(seed); o=cv(34,18)
    for i in range(7): x,y=r.randint(3,30),r.randint(7,16); rect(o,x,y-3,x+1,y+1,GRASS[3]); rect(o,x-1,y-5,x+2,y-3,TEAL[2]); dot(o,x,y-5,TEAL[3]); rect(o,x-2,y,x+3,y+1,GRASS[2])
    return o
def swordwall(state=0):
    """the slab in the wall. 0 = a place for a sword, 1 = the sword is in it and light runs through the stone, 2 = open"""
    w,h=130,168; o=cv(w,h); Y,X=np.mgrid[0:h,0:w]; cx=w/2-.5; top=18+np.floor(np.abs(X-cx)/8.)*4*(np.abs(X-cx)>22); m=(X>=6)&(X<w-6)&(Y>=top)&(Y<h-2); bricks(o,m,6,None,17,10); f=(np.abs(X-cx)<40)&(Y>=30)&(Y<h-6); C=RK.P_
    o[f,:3]=np.where((clump(h,w,4,3)>.86)[...,None],C[2],C[3])[f]; e=f&~ndi.binary_erosion(f,np.ones((3,3)),iterations=3); o[e,:3]=C[4]; o[f&(np.abs(X-cx)>39),:3]=C[1]; o[f&(Y<32),:3]=C[5 if len(C)>5 else 4]
    s=(np.abs(X-cx)<6)&(Y>=66)&(Y<136); s|=(np.abs(X-cx)<6-(Y-136)*.5)&(Y>=136)&(Y<148); s|=(np.abs(X-cx)<22)&(Y>=58)&(Y<66); s|=(np.abs(X-cx)<3)&(Y>=40)&(Y<58); s|=np.hypot(X-cx,Y-38)<5
    if state==2: d=(np.abs(X-cx)<33)&(Y>=44)&(Y<h-2)|(np.hypot(X-cx,Y-60)<33)&(Y<60); o[d]=(*INKB,255); v=np.clip((Y-60)/100.,0,1); o[d&(Y>h-52),:3]=H('17143c'); o[d&(Y>h-34),:3]=H('231d54'); o[d&(Y>h-20),:3]=H('38307a'); o[d&(Y>h-9),:3]=H('5a4eaa'); q=ndi.binary_dilation(d,np.ones((3,3)),iterations=4)&m&~d; o[q,:3]=C[4]
    else:
        rim=ndi.binary_dilation(s,np.ones((3,3)),iterations=2)&~s; o[rim,:3]=C[1]; o[rim&np.roll(s,3,0),:3]=C[5 if len(C)>5 else 4]
        if state==0: o[s,:3]=ROCK[1]; o[s&~np.roll(s,2,0),:3]=INKB; o[s&~np.roll(s,2,1),:3]=INKB
        else:
            sw=np.array(Image.open(f'{GAME}/assets/weapons/star_asleep.png').convert('RGBA')); o[s,:3]=H('5a3a9a'); q=sw[::-1]; k=np.array(Image.fromarray(q).resize((int(q.shape[1]*1.9),int(q.shape[0]*1.72)),0)); paste(o,k,int(cx-k.shape[1]/2)+1,36); r=rnd(9)
            for i in range(7):
                x,y=cx+r.choice([-1,1])*r.randint(8,26),r.randint(50,150)
                for _ in range(16): x+=r.randint(-2,3); y+=r.randint(-2,3); (0<=int(y)<h-4 and 10<x<w-10) and rect(o,x,y,x+2,y+2,H('c89cff') if r.rand()<.7 else H('ffffff'))
    for x in(4,w-20): bricks(o,(X>=x)&(X<x+16)&(Y>=40)&(Y<h),x+3,None,16,11); rect(o,x-2,34,x+18,41,C[4]); rect(o,x-2,34,x+18,35,C[5 if len(C)>5 else 4])
    [vines(o,x,yy,n,i) for i,(x,yy,n) in enumerate(((104,30,4),(116,44,3),(16,48,3),(92,24,3)))]; return outline(o)
def waygate(k=0):
    """the big gate on the shore: everybody sees that the road goes on there. k: 0 shut (a curtain of violet light), 1 open: stairs that go up, with lanterns beside them"""
    o=cv(150,132); y=130; Y,X=np.mgrid[0:132,0:150]; cx=75; bow=lambda r,h:((np.abs(X-cx+.5)<r)&(Y>=h)&(Y<y))|((np.hypot(X-cx+.5,Y-h)<r)&(Y<h)); out=bow(62,66); inn=bow(38,66); bricks(o,out&~inn,5,None,15,9)
    r_=np.hypot(X-cx+.5,Y-66); a=np.degrees(np.arctan2(Y-66,X-cx)); w=(Y<66)&(r_<62)&(r_>=38); o[w,:3]=RK.P_[3]; o[w&(a%15<1.6),:3]=RK.P_[1]; o[w&(r_>59),:3]=RK.P_[-1]; o[w&(r_<41),:3]=RK.P_[1]; m=(out&~inn)&(Y>=66)&((np.abs(X-cx+.5)>59)&(X<cx)); o[m,:3]=RK.P_[-1]
    for sx in(-1,1): rect(o,cx+sx*50-15,y-10,cx+sx*50+15,y,RK.P_[4]); rect(o,cx+sx*50-15,y-10,cx+sx*50+15,y-9,RK.P_[-1]); rect(o,cx+sx*50-15,y-2,cx+sx*50+15,y,RK.P_[1]); rect(o,cx+sx*50-14,62,cx+sx*50+14,68,RK.P_[4]); rect(o,cx+sx*50-14,62,cx+sx*50+14,63,RK.P_[-1]); rect(o,cx+sx*50-14,67,cx+sx*50+14,68,RK.P_[1])
    o[inn,:3]=INKB; o[inn,3]=255; B=F.bayer(132,150)
    if k==0:
        v=.55+.25*np.sin(X*.5+np.sin(Y*.13)*2)+.2*np.sin(Y*.09+X*.1); q=np.floor(np.clip(v,0,.99)*4+B*.8).astype(int).clip(0,4); C=np.array([H(c) for c in('2a1450','4c2288','7c3cc4','b070ee','e8c4ff')]); o[inn,:3]=C[q][inn]; e=inn&~ndi.binary_erosion(inn,iterations=2); o[e,:3]=H('e8c4ff')
        for d,c in((17,'f8e8ff'),(14,'4c2288'),(9,'f8e8ff'),(6,'b070ee')): m=(np.abs(X-cx)+np.abs(Y-84)*.8<d)&inn; o[m,:3]=H(c)
    else:
        for j in range(11): yy=y-j*8; ww=36-j*1.6; c=5-j*.42; L=[ROCK[0],ROCK[1],ROCK[2],ROCK[3],ROCK[4],RK.P_[3]]; i_=int(np.clip(c,0,5)); m=inn&(Y>=yy-8)&(Y<yy)&(np.abs(X-cx+.5)<ww); o[m,:3]=L[max(0,i_-1)]; m&=(Y<yy-5); o[m,:3]=L[i_]
        for j,x in((2,-27),(5,-22),(2,26),(5,21)): yy=y-j*8-6; rect(o,cx+x-2,yy-9,cx+x+3,yy,TEAL[1]); rect(o,cx+x-1,yy-8,cx+x+2,yy-2,TEAL[2]); rect(o,cx+x,yy-13,cx+x+1,yy-9,WOOD[3])
    for a_ in np.radians(np.linspace(200,340,30)):                          # the sickle on the keystone
        x,yy=cx+math.cos(a_)*9,16+math.sin(a_)*6; rect(o,x-1,yy+2,x+2,yy+5,TEAL[2])
    line(o,(cx-9,16),(cx+6,26),TEAL[1],2)
    vines(o,cx-52,40,3,2); vines(o,cx+50,34,3,5); return outline(o)
def sigil(w=190,h=92):
    """the sign in the square: a ring with a sickle in it, worn away by feet"""
    o=cv(w,h); Y,X=np.mgrid[0:h,0:w]; cx,cy=w/2,h/2; a=(X-cx)/(w/2-2); b=(Y-cy)/(h/2-2); d=np.hypot(a,b); m=(d<1)&(d>.84); m|=(np.hypot(a+.05,b)<.62)&(np.hypot(a-.22,b+.10)>.58); m|=(np.abs(a*.5+b*.9-.05)<.06)&(d<.72); n=clump(h,w,5,3)>.13; c=DIRT[4]; o[m&n]=(*c,255); q=m&n&~np.roll(m&n,1,0); o[q]=(*H('dcd8f8'),255); q=np.roll(m&n,1,0)&~(m&n); o[q]=(*DIRT[1],255); return o
def banner(): o=AK.redbanner(); return o
def bush(i): return K1.bush(i+3,(40,32,26)[i],(26,22,18)[i])
HOL=dict(hut=seahut,walkway=boardwalk,spout=spout,wall_0=lambda:swordwall(0),wall_1=lambda:swordwall(1),wall_2=lambda:swordwall(2),sigil=sigil,lamp=lantern,waygate=waygate,waygate_open=lambda:waygate(1),lamp_f=lambda:lantern(True),pier_a=lambda:pier(110,28,1),pier_b=lambda:pier(80,26,2),pier_c=lambda:pier(52,24,5),banner=banner)
HOL.update({f'gnarl_{i}':(lambda i=i:gnarl((100,82,66,48)[i],i+2)) for i in range(4)}); HOL.update({f'ruin_{i}':(lambda a=a:ghosthouse(**a)) for i,a in enumerate((dict(w=112,seed=3,holes=((38,34,26,18),),gone=(1,.30),door=.34,wins=(.10,.58)),dict(w=92,seed=5,holes=((60,32,22,18),),door=.30,wins=(.72,),chim=.7),dict(w=134,seed=7,gone=(1,.40),door=.38,wins=(.12,.64,.84),holes=((30,36,20,16),)),dict(w=74,seed=2,kind='gable',wh=38,rh=52,holes=((20,34,12,14),)),dict(w=88,seed=11,gone=(-1,.42),door=.70,wins=(.30,)),dict(w=70,seed=8,door=.42,wins=(),wh=36,rh=34,holes=((46,30,20,14),)),dict(w=118,seed=9,holes=((74,34,28,20),(24,46,14,10)),door=.50,wins=(.14,.80),chim=.2)))})
HOL.update({f'mono_{i}':(lambda a=a:monolith(*a)) for i,a in enumerate(((92,22,'p',1),(66,16,'p',2),(76,16,'t',3),(54,14,None,4),(38,13,None,5),(100,18,'t',6)))}); HOL.update({f'stake_{i}':(lambda i=i:stake((40,28,18,52)[i],i)) for i in range(4)}); HOL.update({f'cairn_{i}':(lambda i=i:cairn(i)) for i in range(3)}); HOL.update({f'glow_{i}':(lambda i=i:flowers(i+1)) for i in range(4)}); HOL.update({f'lilac_{i}':(lambda i=i:bush(i)) for i in range(3)})
if __name__=='__main__':
    sheet=AK.sheet
    D={**HOL,**{k:AK.ASH[k] for k in('basalt_a','basalt_d','gate_a','gate_b','colonnade','block_0','pillar_a','pillar_b','ebush_0','egrass_1','wallruin','chest','barrel')}}; sheet({k:(lambda v=v:trim(v())) for k,v in D.items()},'/tmp/k4/hol.png',950,2,(60,76,110,255))
    t=np.zeros((SZ,SZ*5,3),np.uint8); [t.__setitem__((slice(None),slice(i*SZ,(i+1)*SZ)),f()) for i,f in enumerate((mossy,TR.water,AK.basalt_tex,AK.road,sand))]; Image.fromarray(np.repeat(np.repeat(t,3,0),3,1)).save('/tmp/k4/hol_tex.png')
