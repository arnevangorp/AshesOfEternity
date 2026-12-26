"""Pieces for the secret place of level 2, the lily grave: the sleeping knight, the dead tree, signs of the lily. No picture is read."""
from cave_kit import *
ST=ramp('3a3454','5a5478','827a9e','aaa2be','d2cbdc','f0ecf0'); VIO=ramp('3c30a0','6a5ce0','a498ff','e8e4ff')
def knight(k=1.42):
    """stone knight in a hooded cloak, both hands on his sword. Asleep"""
    w,h=250,178; g=h-9; f=F.Fig(w,h,(w/2,g),k); o=f.o; Y,X=grid(o); cx=w/2; r=rnd(6); C=[np.array(c,float) for c in ST]
    def part(p,lo,hi_,cols,seed,smooth_=True,ang=0.): m=f.poly(p,C[2],smooth_); t=(X-cx)*math.cos(ang)+(Y-g)*math.sin(ang); q=t[m]; t=(t-q.min())/max(1,q.max()-q.min()); tone(o,m,hi_+(lo-hi_)*t,cols,seed,.10); return m
    cl=part([(-12,86),(-29,77),(-38,58),(-47,34),(-62,14),(-82,1),(-60,-2),(-30,-4),(0,-4),(30,-4),(60,-2),(82,1),(62,14),(47,34),(38,58),(29,77),(12,86)],.12,.74,ST[:5],3)
    for x0,x1,c1,c2 in((-20,-34,0,4),(-26,-50,1,4),(-31,-66,1,5),(20,34,0,3),(26,50,0,3),(31,66,0,2)):       # deep folds from the shoulders to the ground
        q=1 if x0>0 else -1; f.line([(x0,66),(x0*1.12,40),((x0+x1)/2+q*3,18),(x1,0)],2.0,5.2,C[c1],inside=cl); f.line([(x0-2.2,66),(x0*1.12-2.4,40),((x0+x1)/2+q*3-3,18),(x1-4.6,0)],1.2,2.4,C[c2],inside=cl)
    part([(-14,62),(-18,34),(-23,6),(-20,-3),(20,-3),(23,6),(18,34),(14,62)],.05,.36,ST[:3],4)
    for x in(-12,-6,6,12): f.line([(x*.8,56),(x,24),(x*1.3,0)],1.4,2.4,C[0 if x>0 else 1])
    for q in(-1,1):          # belt cloth and arms
        lo,hi_=(.30,.92) if q<0 else (.10,.62); part([(q*34,72),(q*39,58),(q*28,45),(q*8,47),(q*5,56),(q*18,60)],lo,hi_,ST[1:5],5); f.line([(q*30,54),(q*20,50),(q*10,51)],1.4,1.4,C[1])
        for i,(dy,ww) in enumerate(((0,17),(7,16.5),(14,14.5))):      # three flat plates, the upper one over the lower
            y=60+dy; P=[(q*(13),y+9),(q*(13+ww*.55),y+12),(q*(13+ww),y+6),(q*(14+ww*1.04),y-3),(q*(13+ww*.6),y-1),(q*12,y+1)]; m=part(P,lo+.08*i,min(1,hi_+.06*i),ST[1:],7+i,True,0 if q<0 else 0); e=m&~np.roll(m,-1,0); o[e]=(*ST[0],255); e=m&~np.roll(m,1,0); o[e]=(*ST[5 if q<0 else 4],255)
    hd=part([(1,116),(-6,109),(-14,99),(-19,85),(-16,72),(-6,66),(6,66),(16,72),(19,85),(14,99),(7,109)],.26,.98,ST[1:],8); f.line([(1,115),(-9,103),(-14,88),(-11,74)],1.6,1.6,C[2],inside=hd); f.line([(3,113),(12,100),(15.5,86),(12,73)],1.8,1.8,C[1],inside=hd)
    fc=f.poly([(0,104),(-6.5,98),(-10,87),(-8,76),(0,69),(8,76),(10,87),(6.5,98)],C[0]); tone(o,fc,(Y-g+80*k)/(30*k)*.8+.2,[H('16102a'),H('241c40'),ST[0]],8,.06); e=ndi.binary_dilation(fc,np.ones((3,3)))&~fc; o[e]=(*ST[5],255); o[e&(X>cx)]=(*ST[3],255)
    f.line([(-6,86),(-3,85)],1.6,1.6,H('8a7cf0')); f.line([(3,85),(6,86)],1.6,1.6,H('8a7cf0'))
    b=f.poly([(-5.2,44),(-4.8,6),(0,-3),(4.8,6),(5.2,44)],C[4],False); o[b&(X>cx)]=(*ST[2],255); o[b&(np.abs(X-cx)<1.6)]=(*ST[1],255); o[b&(X<cx-5)]=(*ST[5],255); e=ndi.binary_dilation(b,np.ones((1,3)))&~b; o[e]=(*ST[0],255)
    m=f.poly([(-22,49),(-18,42),(-5,43),(5,43),(18,42),(22,49),(6,48),(-6,48)],C[4],False); e=m&~np.roll(m,-1,0); o[e]=(*ST[0],255); o[m&(X>cx+4)]=(*ST[3],255); f.poly([(-2.6,64),(2.6,64),(2.6,46),(-2.6,46)],C[1],False); m=f.poly([(0,70),(-4.6,66),(0,61.5),(4.6,66)],C[5],False)
    for y0,q in((50.5,1),(56,-1)):                     # two gauntlets, one above the other
        m=f.poly([(-q*9,y0+4.6),(q*7,y0+5.2),(q*9,y0+1),(q*6,y0-1.4),(-q*8,y0-1)],C[4],False); e=m&~np.roll(m,-1,0); o[e]=(*ST[0],255); e=m&~np.roll(m,1,0); o[e]=(*ST[5],255)
        for i in range(4): x=-4.5+i*3.2; f.line([(x,y0+4),(x,y0)],1,1,C[2])
    goldlily(o,cx,g-20*k,.9,[ST[1],ST[1]])
    for _ in range(9):           # cracks
        x,y=r.randint(30,w-30),r.randint(50,h-22)
        for j in range(r.randint(6,16)):
            if 0<y<h and 0<x<w and o[y,x,3] and not fc[y,x]: o[y,x]=(*ST[0],255)
            x+=r.randint(-1,2); y+=1
    keepout=ndi.binary_dilation(fc,np.ones((5,5)))|b
    for _ in range(64):          # moss that grew over him
        a=r.randint(20,w-20); ys=np.where(o[:,a,3]>0)[0]
        if len(ys): y0=ys[0]+(r.randint(4,70) if r.rand()<.35 else 0); L=r.randint(2,10); [dot(o,a+j,y0+i,MOSS[2 if i==0 else 1 if i<3 else 0]) for j in range(r.randint(2,7)) for i in range(max(1,L-j-abs(j-2))) if y0+i<h and a+j<w and o[y0+i,a+j,3] and not keepout[y0+i,a+j]]
    for x in range(26,222,12): paste(o,shadeblock(x+r.randint(3)),x,h-14+(x%3))
    return outline(o)
def shadeblock(x): o=cv(16,12); box(o,0,11,10,4,4+x%4,x,2); return o
def swirls(w=300,h=170):
    """bands of cold light around the knight"""
    o=cv(w,h); c=[H('6a5ce0'),H('a498ff'),H('f0eeff')]
    for x,y,a,b,t0,t1 in((150,118,128,34,10,80),(150,118,128,34,195,262),(150,92,112,30,300,352),(150,92,112,30,150,186),(64,60,26,38,150,262),(236,56,24,34,290,390),(226,100,40,22,320,440),(92,20,16,20,170,250)):
        p=[(x+a*math.cos(math.radians(t)),y+b*math.sin(math.radians(t))) for t in np.linspace(t0,t1,14)]
        for lw,q in((4.4,0),(2.6,1),(1.2,2)): m=F.lm(w,h,p,.8,lw); o[m]=(*c[q],255)
    return o
def deadtree(w=210,h=210,seed=3):
    """old tree without a leaf"""
    o=cv(w,h); r=rnd(seed); T=[ramp('463450','6a4e5c','8e6e70','b4948a','dabfae')][0]; Y,X=grid(o); segs=[]
    def grow(x,y,L,a,w0,d):
        if L<5 or d>6: return
        x2,y2=x+math.cos(a)*L,y-math.sin(a)*L; mx,my=(x+x2)/2+r.uniform(-.16,.16)*L,(y+y2)/2+r.uniform(-.06,.06)*L; segs.append(((x,y),(mx,my),(x2,y2),w0,w0*.68)); n=2 if d else 3
        for i in range(n): sp=(i-(n-1)/2)*(.95 if d==0 else .85); grow(x2,y2,L*r.uniform(.62,.80),a+sp+r.uniform(-.18,.18)+(math.pi/2-a)*.12,w0*.66,d+1)
    bx,by=w*.46,h-22; grow(bx,by-46,40,1.36,20,0)
    m=np.zeros((h,w),bool)
    for a,b,c,w0,w1 in segs:
        q=F.lm(w,h,[a,b,c],w0,max(1.4,w1)); m|=q; tn=.62; dx,dy=c[0]-a[0],c[1]-a[1]; nl=math.hypot(dx,dy)+1e-6; off=((X-a[0])*(-dy)+(Y-a[1])*dx)/nl; side=np.sign(dx) if abs(dx)>abs(dy)*.4 else -1; val=.55+(off/max(1.2,w0*.5))*(.36 if dx<0 and side<0 and abs(dx)>abs(dy)*.4 else -.36 if side>0 else .36)*(-1 if abs(dx)<=abs(dy)*.4 else 1); tone(o,q,np.clip(val+np.sin(off*1.7)*.08,0,1),T,int(a[0]),.10)
    tr=F.pm(w,h,[(bx-7,by-62),(bx-11,by-40),(bx-22,by-14),(bx-40,by),(bx-58,by+10),(bx-34,by+8),(bx-24,by+18),(bx-10,by+8),(bx+2,by+20),(bx+12,by+8),(bx+34,by+16),(bx+28,by+4),(bx+56,by+6),(bx+30,by-8),(bx+18,by-22),(bx+13,by-44),(bx+11,by-62)]); g=np.sin((X-bx)*.62+np.sin(Y*.09)*2.2)*.20; tone(o,tr,.56-(X-bx)/46.+g,T,9,.12)
    e=(o[...,3]>0)&~np.roll(o[...,3]>0,1,0); o[e,:3]=mix(o[e,:3].astype(float),T[4],.6).astype(np.uint8); 
    ho=em_(o,bx+2,by-32,5,8); o[ho]=(*T[0],255); return outline(o)
def signpillar(fw=44,sw=22,h=176,seed=1,broken=0):
    """tall square pillar with the sign of the lily"""
    o=pillar(fw,sw,h,seed,broken).copy(); H_=o.shape[0]; cx=2+fw*.5+3; y=H_-h*.52; c=ST[5]; 
    for a,L in((0,24),(-.62,19),(.62,19)): m=F.pm(o.shape[1],H_,[(cx,y),(cx+math.sin(a-.34)*L*.6,y-math.cos(a-.34)*L*.6),(cx+math.sin(a)*L*1.05,y-math.cos(a)*L),(cx+math.sin(a+.34)*L*.6,y-math.cos(a+.34)*L*.6)]); o[m]=(*c,255); s_=m&~np.roll(m,-1,1); o[s_]=(*ST[1],255)
    rect(o,cx-8,y,cx+8,y+3,c); rect(o,cx-1,y+3,cx+2,y+20,c); rect(o,cx-6,y+9,cx+7,y+11,c); rect(o,cx-8,y+3,cx+8,y+4,ST[1])
    r=rnd(seed+3)
    for x,L in((3,46),(9,26),(fw-4,60),(fw+4,40),(fw+12,28)):          # ivy from the top
        ys=np.where(o[:,min(o.shape[1]-1,x),3]>0)[0]; y0=ys[0] if len(ys) else 0
        for j in range(L): a=x+int(math.sin(j*.35+x)*1.6); q=r.randint(3); dot(o,a,y0+j,MOSS[q]); (j%3==0) and [dot(o,a+d,y0+j+(d==2),MOSS[min(2,q+(d>0))]) for d in(-2,-1,1,2)]
    return o
def lilydisc(w=214,h=112):
    """round floor with the lily in the middle"""
    Y,X=np.mgrid[0:h,0:w]; u=(X-w/2+.5)/(w/2); v=(Y-h/2+.5)/(h/2); d=np.sqrt(u*u+v*v); a=np.degrees(np.arctan2(v,u))%360; o=cv(w,h); r=rnd(4)
    for lo,hi_,n in((.80,1.,30),(.62,.80,1),(.44,.62,1),(0,.44,1)):
        q=(d>=lo)&(d<hi_); s_=(a/(360/n)).astype(int)%n; t=r.rand(n)[s_]; c={.80:.62,.62:.34,.44:.44,0:.30}[lo]; tone(o,q,c+(t-.5)*(.22 if n>1 else 0),ST[:6],3,.05)
        if n>1: f=(a/(360/n))%1; g=q&(f<.07); o[g]=(*ST[1],255)
        g=q&(d>hi_-.022); o[g]=(*ST[1],255); g=q&(d<lo+.022)&(lo>0); o[g]=(*ST[4],255)
    for k in range(24): t=k*15; q=(d>.64)&(d<.78)&(np.abs((a-t+180)%360-180)<1.6); o[q]=(*ST[4],255)
    cx,cy=w/2,h*.60
    for aa,L in((0,44),(-.72,40),(.72,40),(-1.2,30),(1.2,30)): m=F.pm(w,h,[(cx,cy),(cx+math.sin(aa-.3)*L*.62,cy-math.cos(aa-.3)*L*.40),(cx+math.sin(aa)*L*1.05,cy-math.cos(aa)*L*.66),(cx+math.sin(aa+.3)*L*.62,cy-math.cos(aa+.3)*L*.40)]); o[m]=(*ST[5],255); e=m&~np.roll(m,-1,0); o[e]=(*ST[2],255)
    rect(o,cx-14,cy,cx+14,cy+3,ST[5]); rect(o,cx-2,cy+3,cx+3,cy+24,ST[5]); r=rnd(9)
    for _ in range(60): x,y=r.randint(w-6),r.randint(h); L=r.randint(2,6); [dot(o,x+i,y,MOSS[r.randint(3)]) for i in range(L) if o[y,min(w-1,x+i),3]]
    return o
def vinecave(w=140,h=112):
    W=w+10; o=cv(W,h+8); Y,X=grid(o); y=h+6; cx=W/2; r=rnd(8); m=(np.abs((X-cx)/(w/2))**2.6+np.clip((y-Y)/h,0,9)**2.4<1)&(Y<y); KK.crag(o,0,W,0,y,12); o[~m]=0; o[...,3][m]=255
    dw,dh=62,70; q=(np.abs((X-cx)/(dw/2))**2.4+np.clip((y-Y)/dh,0,9)**2.2<1)&(Y<y); tone(o,q,np.hypot((X-cx)/(dw/2.),(y-8-Y)/dh)*.9-.1,[H('100c20'),H('1a1432'),H('2a2250'),H('443a7a')],3,.12); e=q&~ndi.binary_erosion(q,np.ones((3,3))); o[e]=(*ROCK[0],255)
    for _ in range(80):
        x=r.randint(4,W-6); ys=np.where(o[:,x,3]>0)[0]
        if not len(ys): continue
        y0=ys[0]+r.randint(0,14); L=r.randint(8,34)
        if abs(x-cx)>dw*.75: L//=2
        for j in range(L): a=x+int(math.sin(j*.4+x)*1.4); c=MOSS[r.randint(3)] if j<L*.7 else MOSS[1]; dot(o,a,y0+j,c); (j%3==0) and [dot(o,a+d,y0+j,MOSS[r.randint(1,3)]) for d in(-1,1,2)]
    return outline(o)
def shrine():
    """low platform with steps for the chest"""
    w,h=128,58; o=cv(w,h); box(o,14,34,86,12,20,3,12); 
    for i in range(4): yy=30+i*6; rect(o,38-i*2,yy,82+i*2,yy+6,ST[2]); rect(o,38-i*2,yy,82+i*2,yy+3,ST[4]); rect(o,38-i*2,yy,82+i*2,yy+1,ST[5]); rect(o,38-i*2,yy+5,82+i*2,yy+6,ST[1])
    moss(o,4,8); return outline(o)
def bigchest():
    o=chest(); return o
LILY=dict(steps_long=lambda:steps(38,14,5,-1,ST[1:5]),steps_tall=lambda:steps(44,14,5,-2,ST[1:5]),knight=lambda:knight(),swirls=lambda:swirls(),deadtree=lambda:deadtree(),signpillar_a=lambda:signpillar(48,24,190,1),signpillar_b=lambda:signpillar(38,20,132,2),lilydisc=lambda:lilydisc(),vinecave=lambda:vinecave(),shrine=lambda:shrine(),bridge_s=lambda:arcbridge(132,12,True,28),steps_s=lambda:steps(36,7,5,0,ST[1:5]),steps_sr=lambda:steps(34,7,5,4,ST[1:5]),steps_sl=lambda:steps(34,7,5,-4,ST[1:5]))
if __name__=='__main__': sheet(LILY,'/home/claude/v/lily.png',900,2,(74,96,96,255))
