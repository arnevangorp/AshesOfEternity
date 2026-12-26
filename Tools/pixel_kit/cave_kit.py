"""Pieces for the wooden fortress and the gold cave of level 2, place 2. No picture is read."""
from camp_kit import *
CAV=ramp('1c1226','30203a','4c3246','70493f','a0693c','d89a48'); SAND=ramp('5a3a40','7e5444','a3724c','c49058','e2b46c','f6d88c'); GOL=ramp('8a4a2c','c87a2c','f0b03c','ffd860','fff4b0'); PUR=ramp('2c2050','44307a','6448a4','8a6cc8','b8a0ea')
def logtower(w=66,h=150):
    """corner tower: stone foot, dark timber, open floor, violet roof"""
    W=w+30; o=cv(W,h+60); y=h+58; x0=15; x1=x0+w; Y,X=grid(o)
    for k,x in enumerate(range(x0-6,x1+2,15)): box(o,x,y,15,4,20+(k%2)*3,k+2,3)
    planks(o,x0,y-h+26,x1,y-20,8,6,(1,2,2,2)); rect(o,x1-10,y-h+26,x1,y-20,WOOD[1]); a=o[y-h+26:y-20,x1-10:x1]; a[::1,::8]=(*WOOD[0],255)
    for yy in(y-h+30,y-h+64,y-52): rect(o,x0-3,yy,x1+3,yy+6,WOOD[2]); rect(o,x0-3,yy,x1+3,yy+2,WOOD[4]); rect(o,x0-3,yy+5,x1+3,yy+6,WOOD[0]); [dot(o,x,yy+3,GLD[2]) for x in range(x0+2,x1,9)]
    line(o,(x0+4,y-56),(x1-6,y-h+72),WOOD[3],3); line(o,(x1-6,y-56),(x0+4,y-h+72),WOOD[2],3)
    f=KK.flagcloth(18,44); paste(o,f,x0+w//2-f.shape[1]//2,y-h+62)
    t=y-h+20; rect(o,x0-9,t,x1+9,t+8,WOOD[3]); rect(o,x0-9,t,x1+9,t+2,WOOD[4]); rect(o,x0-9,t+7,x1+9,t+9,WOOD[0]); rect(o,x0-2,t-26,x1+2,t-9,H('2a1c38'))
    for x in(x0-7,x0+w//2-3,x1+2): logpost(o,x,t-28,t,6)
    for x in range(x0-7,x1+7,7): rect(o,x,t-12,x+5,t,WOOD[2]); rect(o,x,t-12,x+1,t,WOOD[4]); 
    rect(o,x0-9,t-13,x1+9,t-10,WOOD[3]); rect(o,x0-9,t-13,x1+9,t-12,WOOD[4])
    cx=(x0+x1)/2; rt=t-28; m=F.pm(W,h+60,[(x0-14,rt+3),(cx-10,rt-38),(cx,rt-46),(cx+10,rt-38),(x1+14,rt+3),(cx,rt+9)],False); v=(rt+6-Y)/50.; u=(X-cx)/(w/2+14); tone(o,m,.62-u*.55+v*.12+((Y%7)<2)*-.16+((X+(Y//7%2)*4)%8<1)*-.10,PUR,3,.08); e=m&~np.roll(m,1,0)&(X<cx+4); o[e]=(*PUR[4],255); logpost(o,int(cx)-2,rt-60,rt-42,4); [rect(o,cx-4+k,rt-62-k,cx+4-k,rt-61-k,GLD[3]) for k in range(4)]
    return outline(o)
def biggate(open_=False):
    """main gate: round arch of timber with iron bars and heavy chains"""
    w,h=116,116; o=cv(w,h); y=h-1; Y,X=grid(o); planks(o,4,26,w-4,y,9,8,(1,2,2,2)); 
    for k in range(12): x=4+k*9; [rect(o,x+4.5-j*.8,17+j,x+4.5+j*.8+1,18+j,WOOD[4]) for j in range(6)]; rect(o,x,23,x+9,27,WOOD[3])
    rect(o,2,32,w-2,39,WOOD[3]); rect(o,2,32,w-2,34,WOOD[4]); rect(o,2,38,w-2,39,WOOD[0]); KK.hole(o,22,94,42,y,WOOD[1]); KK.hole(o,24,92,44,y,WOOD[3]); KK.hole(o,30,86,50,y,WOOD[0])
    for i in range(9): a=math.pi*(i+.5)/9; line(o,(58+29*math.cos(a),68-19*math.sin(a)),(58+34*math.cos(a),68-24*math.sin(a)),IRN[2],2)
    if open_:                          # the bars are up: only their points hang in the arch, behind it you see the yard
        t=cv(w,h); KK.hole(t,32,84,52,y,H('1d1630')); k=t[...,3]>0; o[k]=0; [(rect(o,x,54,x+3,66,IRN[2]),rect(o,x,54,x+1,66,IRN[3])) for x in range(36,82,8)]; o[~k&(o[...,3]==0)]=0
        for x in(4,w-22): box(o,x-3,y,17,5,18,x,3)
        return outline(o)
    KK.hole(o,32,84,52,y,H('1d1630')); t=cv(w,h); KK.bars(t,32,84,53,y,True,8); k=t[...,3]>0; o[k]=t[k]
    for s_ in(0,1): X0=12 if not s_ else w-18; [ (rect(o,X0+(j%2),30+j*6,X0+6-(j%2),35+j*6,IRN[3]),rect(o,X0+2,32+j*6,X0+4,34+j*6,WOOD[1]),rect(o,X0+4,31+j*6,X0+6-(j%2),35+j*6,IRN[1])) for j in range(9)]
    KK.chain(o,(16,34),(98,34),5); 
    for x in(4,w-22): box(o,x-3,y,17,5,18,x,3)
    return outline(o)
def firebowl(): o=cv(28,52); box(o,3,51,16,6,17,3,3); rect(o,3,28,23,33,ROCK[3]); rect(o,3,28,23,29,ROCK[4]); paste(o,KK.flame(1),5,8); return outline(o)
def pebblegold(o,cx,y,n,wd,seed=1):
    """heap of nuggets"""
    Y,X=grid(o); r=rnd(seed); hh=wd*.5; prof=1-np.abs((X-cx)/(wd/2))**1.5+np.sin(X*.7+seed)*.05; m=(Y<=y)&(y-Y<hh*prof); k=clump(*m.shape,seed+3,3); tone(o,m,.30+(y-Y)/hh*.38-(X-cx)/wd*.4+(k-.5)*.8,GOL,seed,.1,2)
    e=m&~np.roll(m,1,0); o[e]=(*GOL[4],255); e=m&(k>.93); o[e]=(255,255,240,255); e=m&(Y>y-1); o[e]=(*GOL[0],255)
    for _ in range(5): x=cx+r.uniform(-.62,.62)*wd; rect(o,x,y-3,x+4,y,GOL[2]); rect(o,x,y-3,x+3,y-2,GOL[4])
def goldpile(w=34,seed=1): o=cv(w+10,30); pebblegold(o,(w+10)/2,29,int(w*1.5),w,seed); return outline(o)
def goldtable(): o=cv(46,40); Y,X=grid(o); m=em_(o,23,30,20,8); [rect(o,x,24,x+5,39,CAV[2]) for x in(6,20,34)]; tone(o,m,.6-(X-23)/60.,CAV[2:6],2,.2); pebblegold(o,23,28,40,28,4); return outline(o)
def em_(o,x,y,a,b): Y,X=grid(o); return ((X+.5-x)/a)**2+((Y+.5-y)/b)**2<1
def goldcrystal(h=54,seed=1,n=3):
    o=cv(46,h+8); r=rnd(seed); Y,X=grid(o); y=h+7
    for i in sorted(range(n),key=lambda i:-abs(i-1)):
        x=23+(i-n//2)*11+r.randint(-2,3); H2=h*(1 if i==n//2 else r.uniform(.45,.7)); a=5+H2*.06; tilt=(i-n//2)*4; P=[(x-a,y),(x-a+tilt,y-H2*.78),(x+tilt*1.2,y-H2),(x+a+tilt,y-H2*.74),(x+a,y)]; m=F.pm(46,h+8,P,False); o[m]=(*GOL[2],255); l=m&F.pm(46,h+8,[P[0],P[1],P[2],(x-a*.1+tilt,y-H2*.70),(x-a*.1,y)],False); o[l]=(*GOL[3],255); q=m&F.pm(46,h+8,[(x+a*.45,y),(x+a*.45+tilt,y-H2*.7),P[3],P[4]],False); o[q]=(*GOL[1],255); e=m&~np.roll(m,1,1); o[e]=(*GOL[4],255)
    pebblegold(o,23,y,14,30,seed+3); return outline(o)
def orecart(): 
    o=cv(56,42); pebblegold(o,28,20,44,40,6); planks(o,6,18,50,33,7,3,(1,2,2)); rect(o,4,17,52,20,IRN[2]); rect(o,4,17,52,18,IRN[3]); rect(o,4,31,52,34,IRN[1])
    for x in(15,41): m=em_(o,x,36,5,5); o[m]=(*IRN[2],255); o[em_(o,x,36,2,2)]=(*IRN[0],255)
    return outline(o)
def mineframe(w=86,h=84):
    """timber frame with a lamp"""
    o=cv(w+8,h+4); y=h+3
    for x in(6,w-6): logpost(o,x,12,y,8)
    rect(o,0,8,w+8,18,WOOD[2]); rect(o,0,8,w+8,11,WOOD[4]); rect(o,0,17,w+8,18,WOOD[0]); line(o,(13,34),(28,18),WOOD[1],4); line(o,(w-6,34),(w-20,18),WOOD[1],4); x=w//2; KK.chain(o,(x+1,18),(x+1,28),0); rect(o,x-4,28,x+7,31,IRN[2]); rect(o,x-3,31,x+6,44,GOL[3]); rect(o,x-1,33,x+4,42,GOL[4]); rect(o,x-4,44,x+7,47,IRN[2]); rect(o,x-3,31,x-2,44,IRN[1]); rect(o,x+5,31,x+6,44,IRN[1]); return outline(o)
def cavemouth(w=190,h=140):
    """entrance in the rock, the gold inside lights it"""
    W=w+10; o=cv(W,h+8); Y,X=grid(o); y=h+6; cx=W/2; r=rnd(5); m=(np.abs((X-cx)/(w/2))**2.4+np.clip((y-Y)/h,0,9)**2.2<1)&(Y<y); n=130; p=np.stack([r.uniform(0,W,n),r.uniform(0,h+8,n)],1); from scipy.spatial import cKDTree
    d,i=cKDTree(p*[1,.62]).query(np.stack([X.ravel(),Y.ravel()*.62],1),k=2); g=(d[:,1]-d[:,0]).reshape(h+8,W); i=i[:,0].reshape(h+8,W); L=.62-(p[i,0]-cx)/w*.6-(p[i,1])/h*.25+(r.rand(n)[i]-.5)*.3; tone(o,m,L,ROCK,3,.05); e=m&(g<1.3); o[e,:3]=np.array(ROCK[0]); e=m&(g>=1.3)&np.roll(g<1.3,1,0)&(L>.35); o[e,:3]=np.array(ROCK[4])
    dw,dh=104,92; q=(np.abs((X-cx)/(dw/2))**2.2+np.clip((y-Y)/dh,0,9)**2<1)&(Y<y); z=np.hypot((X-cx)/(dw/2.),(y-14-Y)/dh); tone(o,q,z*1.15-.12,[CAV[1],CAV[2],CAV[3],SAND[2],GOL[2],GOL[3]],4,.18); f=q&(Y>y-14); tone(o,f,.8-np.abs(X-cx)/dw*.8,SAND[1:5],5,.2)
    for k in range(17):
        a=math.pi*(k+.5)/17; bx=cx+math.cos(a)*dw/2; by=y-math.sin(a)**.9*dh; L_=r.randint(8,26)*(math.sin(a)**1.4); t=F.pm(W,h+8,[(bx-5,by-2),(bx+5,by-2),(bx+1,by+L_)],False)&(Y<y-6); o[t]=(*GOL[2],255); o[t&(X<bx)]=(*GOL[3],255); o[t&(Y<by+3)]=(*GOL[1],255)
    e=q&~ndi.binary_erosion(q,np.ones((3,3)))&(Y<y-4); o[e]=(*GOL[1],255); fr=mineframe(118,82); return outline(o)
def golddoor():
    """the great locked door: a ring of stone and gold, with a lily under the lock"""
    w,h=196,176; o=cv(w,h); Y,X=grid(o); cx,y=98,h-28; R=66; cy=y-62; d=np.hypot(X-cx,Y-cy); ar=lambda k:((d<R+k)&(Y<=cy))|((np.abs(X-cx)<R+k)&(Y>cy)&(Y<y))
    a=ar(15); tone(o,a,.72-(X-cx)/200.-(Y-20)/330.,[H('6a5a50'),H('97836a'),H('c0a884'),H('e2cfa4')],3,.12)
    for k in range(13): an=math.pi*k/12; line(o,(cx+math.cos(an)*(R+1),cy-math.sin(an)*(R+1)),(cx+math.cos(an)*(R+15),cy-math.sin(an)*(R+15)),H('5a4a48'),1)
    for yy in range(cy+12,y,15): [rect(o,x0,yy,x0+15,yy+1,H('5a4a48')) for x0 in(cx-R-15,cx+R)]
    e=a&~np.roll(a,1,0); o[e]=(*H('fff0c4'),255); b=ar(2); o[b]=(*GOL[1],255); b=ar(0); an=np.degrees(np.arctan2(cy+6-Y,X-cx)); v=.45+.10*np.sin(np.radians(an*18))-(d/R)*.12; tone(o,b,v,[H('4a3440'),H('6a4c4c'),H('8a6a58'),H('b08c68')],5,.08)
    for k in range(16): t=2*math.pi*k/16; s_=b&(np.abs(-(X-cx)*math.sin(t)-(Y-cy-6)*math.cos(t))<1.3)&((X-cx)*math.cos(t)-(Y-cy-6)*math.sin(t)>22); o[s_]=(*GOL[1],255); o[s_&(d>R-14)]=(*GOL[2],255)
    for q,c in((R-3,GOL[2]),(R-15,GOL[1]),(28,GOL[2])): g=b&(np.abs(np.hypot(X-cx,Y-cy-6)-q)<1.5) if q<60 else b&~ar(-4); o[g]=(*c,255)
    o[b&(np.abs(X-cx)<1)&(Y>cy+30)]=(*H('3a2636'),255)
    # lock
    lx,ly=cx,cy+10; m=(np.hypot(X-lx,Y-(ly-10))<11)&(Y<ly-6)&(np.hypot(X-lx,Y-(ly-10))>6.4)|((np.abs(np.abs(X-lx)-8.6)<2.4)&(Y>=ly-10)&(Y<ly-2)); o[m]=(*GOL[2],255); o[m&(X<lx-6)]=(*GOL[4],255); q=(np.abs(X-lx)<17)&(Y>=ly-3)&(Y<ly+23); tone(o,q,.85-(X-lx)/60.-(Y-ly)/60.,GOL,2,.1); e=q&~ndi.binary_erosion(q,np.ones((3,3))); o[e]=(*GOL[0],255); rect(o,lx-15,ly-2,lx+14,ly,GOL[4]); o[np.hypot(X-lx,Y-ly-8)<3.6]=(*H('3a2030'),255); rect(o,lx-1,ly+9,lx+2,ly+17,H('3a2030'))
    # pillars beside it and steps
    for x0 in(2,w-28):
        box(o,x0,y+2,20,6,96,x0+2,4); rect(o,x0+3,y-78,x0+17,y-20,H('5a4a5c')); k=F.pm(w,h,[(x0+10,y-74),(x0+16,y-50),(x0+10,y-24),(x0+4,y-50)],False); o[k]=(*GOL[2],255); o[k&(X<x0+10)]=(*GOL[4],255)
    for i in range(5): yy=y+i*5; z=8*i; rect(o,30-z*.6,yy,w-30+z*.6,yy+5,SAND[2]); rect(o,30-z*.6,yy,w-30+z*.6,yy+2,SAND[5 if i<2 else 4]); rect(o,30-z*.6,yy+4,w-30+z*.6,yy+5,SAND[0])
    return outline(o)
def goldlily(o,x,y,s=1.,c=None):
    c=c or [PUR[4],LINEN[3]]
    for a,L in((-1.1,9),(1.1,9),(-.55,12),(.55,12),(0,14)): m=F.pm(o.shape[1],o.shape[0],[(x,y),(x+math.sin(a-.3)*L*.6*s,y-math.cos(a-.3)*L*.6*s),(x+math.sin(a)*L*s,y-math.cos(a)*L*s),(x+math.sin(a+.3)*L*.6*s,y-math.cos(a+.3)*L*.6*s)]); o[m]=(*c[1 if a<=0 else 0],255)
def wisp(k=0,s=1.):
    """a small violet flame with fingers: Death beckons"""
    o=cv(20,34); c=[H('5a48c8'),H('8a7cf0'),H('c8c0ff'),H('ffffff')]
    for lv,(sc,cc) in enumerate(((1,c[0]),(.72,c[1]),(.42,c[2]))):
        for dx,L in((-5,13),(-2,19),(2,20),(5,14)): m=F.lm(20,34,[(10+dx*.6,28),(10+dx*sc+math.sin(k+dx)*1.,28-L*.5*sc),(10+dx*sc*.9+math.sin(k+dx*2)*1.6,28-L*sc)],5*sc,1.4*sc); o[m]=(*cc,255)
        o[em_(o,10,28,6.4*sc,5*sc)]=(*cc,255)
    o[em_(o,10,29,1.6,1.6)]=(*c[3],255); return o
def cavebars(k):
    """timber bars in front of the cave, k = 0 shut .. 4 gone into the ground"""
    o=cv(112,66); H_=[60,44,28,12,0][k]
    if H_:
        for i,x in enumerate(range(4,104,11)): d=int(6*math.sin(i/9*math.pi)); logpost(o,x,66-H_+8-d*(k==0),66,8); [rect(o,x+3.5-j*.8,66-H_+3+j-d*(k==0),x+4.5+j*.8,66-H_+4+j-d*(k==0),WOOD[4]) for j in range(6)]
        for y in(20,44):
            yy=66-H_+y
            if yy<62: rect(o,2,yy,108,yy+6,WOOD[2]); rect(o,2,yy,108,yy+2,WOOD[4]); rect(o,2,yy+5,108,yy+6,WOOD[0]); [dot(o,x,yy+3,IRN[3]) for x in range(8,106,11)]
        if k==0: rect(o,48,34,62,50,IRN[1]); rect(o,49,35,61,49,IRN[2]); rect(o,49,35,61,37,IRN[3]); rect(o,53,40,57,44,H('1b1628'))
    return outline(o)
def logbar(open_):
    """barrier of pointed logs over a road that runs to the right; open = the logs lie beside it"""
    o=cv(44,96)
    if open_:
        for i in range(4): line(o,(6+i*2,20-i*4),(36+i,12-i*3),WOOD[2],5); line(o,(6+i*2,18-i*4),(36+i,10-i*3),WOOD[4],1); rect(o,3+i*2,17-i*4,7+i*2,23-i*4,THATCH[3])
        logpost(o,18,70,95,8); return outline(o)
    for i in range(10):
        y=34+i*6; x=18+(i%2)*2; rect(o,x,y-26,x+8,y,WOOD[2]); rect(o,x,y-26,x+2,y,WOOD[4]); rect(o,x+6,y-26,x+8,y,WOOD[1]); [rect(o,x+3.5-j*.8,y-31+j,x+4.5+j*.8,y-30+j,WOOD[4]) for j in range(6)]; rect(o,x,y-12,x+8,y-9,LINEN[1])
    return outline(o)
CAVE=dict(logtower=lambda:logtower(),biggate=lambda:biggate(),firebowl=lambda:firebowl(),goldpile_a=lambda:goldpile(34,1),goldpile_b=lambda:goldpile(46,2),goldtable=lambda:goldtable(),crystal_a=lambda:goldcrystal(58,1),crystal_b=lambda:goldcrystal(44,2),crystal_c=lambda:goldcrystal(78,5,3),orecart=lambda:orecart(),mineframe=lambda:mineframe(),cavemouth=lambda:cavemouth(),golddoor=lambda:golddoor(),wisp=lambda:wisp())
def vbridge(w=50,h=104):
    """bridge away from us: planks across, rails on both sides"""
    o=cv(w+16,h+16); r=rnd(3)
    for i,yy in enumerate(range(8,h+4,6)): c=(3,3,2,4)[r.randint(4)]; rect(o,8,yy,w+8,yy+6,WOOD[c]); rect(o,8,yy,w+8,yy+1,WOOD[min(4,c+1)]); rect(o,8,yy+5,w+8,yy+6,WOOD[1]); dot(o,12,yy+3,WOOD[0]); dot(o,w+3,yy+3,WOOD[0])
    rect(o,8,h+4,w+8,h+9,WOOD[0])
    for x in(4,w+7): rect(o,x+1,4,x+4,h+2,WOOD[3]); rect(o,x+1,4,x+2,h+2,WOOD[4]); [logpost(o,x,yy,yy+(16 if yy<h-12 else 18),5) for yy in range(0,h,24)]
    return o
def lilyclump(n=5,seed=1):
    o=cv(40,26); r=rnd(seed)
    for i in range(n): x=5+i*30/n+r.randint(0,5); L=r.randint(8,18); [dot(o,int(x),25-j,GRASS[3]) for j in range(L)]; goldlily(o,x,27-L,.55,[LINEN[2],LINEN[3]])
    return o
CAVE.update(vbridge=lambda:vbridge(),lilies_a=lambda:lilyclump(5,1),lilies_b=lambda:lilyclump(4,2))
if __name__=='__main__': sheet(CAVE,'/home/claude/v/cavek.png',900,2,(70,52,70,255))
