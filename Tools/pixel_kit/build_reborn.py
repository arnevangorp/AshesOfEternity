"""The end: the scythe was Death all along. It mends in the hands of the traveler and he takes his last form.
The people in it are the owner's own character sheet (hero_figures.npz) and the figures of the game, not painted anew.
Adds pictures r*.png and the film "reborn" to build_ender_films.py.  python build_reborn.py SHOT sec sec ... shows a few moments."""
import sys; ARGS=sys.argv[1:]
from ender_film import *; import build_films as BF, design_void as DV; from build_void import OUT as VD
import build_deathrobe as BD, build_ashcloak as BA, json
LAY=BF.LAY; V=BF.V; HF=BD.HF; FW,FH=110,126; CX,FT=55,122        # one picture of the big figure: middle, soles
def sv(n,o,fr=1): LAY[n]=(o,fr)
def light(w,h,x,y,r,c,ry=None,p=1.4,st=6): return BF.light(w,h,x,y,r,c,ry,p,st)
def png(n): return np.array(Image.open(f'{VD}/{n}.png').convert('RGBA'))
# ---- the two figures, moving
def fig(which,ph,amp=1.,shut=False,eyes=0.):
    t=HF[which].copy(); h,w=t.shape[:2]; on=t[...,3]>0; m=int(round(np.where(on[8:30])[1].mean())); q=cv(FW,FH); y0=FT-(np.where(on.any(1))[0].max()+1); r,g,b=[t[...,i].astype(int) for i in range(3)]
    ey={'before':(17,18),'after':(19,20)}[which]; br=math.sin(ph)<-.2
    if shut or eyes>0:
        for sg in(-1,1):
            x=EYE[which][(sg+1)//2]
            if shut: ink(t,rect(t,x-1,ey[0]-1,x+2,ey[1]+1),C('e0b8a4')[0]); ink(t,rect(t,x-1,ey[1],x+2,ey[1]+1),C('4a3648')[0])
            else: ink(t,rect(t,x-1,ey[0],x+2,ey[1]+1),AUR[3 if eyes<.6 else 4])
    for y in range(h):
        k=np.clip((y-34)/70.,0,1); Y=y0+y+(1 if br and y<62 else 0)
        xs=np.where(on[y])[0]
        for x in xs:
            u=x-m; o_=np.clip((abs(u)-9)/9.,0,1)*(y>36); s=amp*o_*(k*(1.6*math.sin(ph-y*.09+(.7 if u>0 else 0))+np.sign(u)*(.5+.6*amp-.6))); X=int(round(CX+u+s)); q[Y,X]=t[y,x]
            if o_>0 and abs(s)>.5:
                X2=X-int(np.sign(u)); 
                if q[Y,X2,3]==0: q[Y,X2]=t[y,x]
        if br and y==62: q[Y]=np.where(q[Y,:,3:]>0,q[Y],q[Y-1]) 
    for y in range(y0+30,FT-12):      # no light through the cloth
        c=np.where(q[y,:,3]>0)[0]
        if len(c): z=np.arange(max(c[0],CX-16),min(c[-1],CX+16)); z=z[q[y,z,3]==0]; q[y,z]=(36,28,46,255)
    return q
def rect(o,x0,y0,x1,y1): m=np.zeros(o.shape[:2],bool); m[y0:y1,x0:x1]=True; return m
EYE=dict(before=(23,30),after=(24,31))
HAND=dict(before=(14,65),after=(16,66))
def hand_xy(which): t=HF[which]; on=t[...,3]>0; m=int(round(np.where(on[8:30])[1].mean())); y0=FT-(np.where(on.any(1))[0].max()+1); return CX+HAND[which][0]-m,y0+HAND[which][1]
def hand_only(which,q):
    x,y=hand_xy(which); r,b=q[...,0].astype(int),q[...,2].astype(int); m=(r>150)&(r-b>25)&em(FW,FH,x,y,6.5,7.5); o=cv(FW,FH); o[m]=q[m]; return o
# ---- the scythe
def whole(sc,mended=1):
    """both parts on one shaft, upright, the blade at the top left"""
    a,b=scythe_parts(sc); o=cv(int(282*sc),int(112*sc)); w,h=o.shape[1],o.shape[0]; P=lambda p:[(x*sc,y*sc) for x,y in p]
    if mended: form(o,pm(w,h,P([(66,30),(54,26),(34,34),(16,52),(4,78),(2,98),(14,80),(32,64),(52,54),(70,50)])),STL,9*sc,(-.4,-.9),1.7,.56,.12,4); ink(o,pm(w,h,P([(64,49),(50,54),(32,64),(14,80),(2,98),(10,76),(28,58),(50,47)])),STL[5])
    over(o,b,int(150*sc),int(17*sc)); over(o,a)
    ink(o,lm(w,h,P([(160,36),(188,36)]),max(2,7*sc),None,False),RAG[1]); [ink(o,lm(w,h,P([(x,31.5),(x,40.5)]),max(1,3.4*sc),None,False),BNE[c]) for x,c in((163,3),(174,4),(185,3))]
    ink(o,lm(w,h,P([(168,33),(172,38),(177,34),(181,39)]),max(1,1.6*sc),None,False),AUR[4]); return np.rot90(o,-1).copy()
def laid(a,deg,wheel=None):
    """turned and cut to size; also tells where a point of it went"""
    q=turn(a,deg); on=q[...,3]>0; y0,x0=np.where(on.any(1))[0][0],np.where(on.any(0))[0][0]; y1,x1=np.where(on.any(1))[0][-1]+1,np.where(on.any(0))[0][-1]+1; c=q[y0:y1,x0:x1].copy()
    if wheel is None: return c
    t=math.radians(deg); u,v=wheel[0]-a.shape[1]/2,wheel[1]-a.shape[0]/2; H2_,W2_=q.shape[:2]; best=None
    for sg in(1,-1):
        X=W2_/2+u*math.cos(t)-sg*v*math.sin(t)-x0; Y=H2_/2+sg*u*math.sin(t)+v*math.cos(t)-y0; xi,yi=int(np.clip(X,0,c.shape[1]-1)),int(np.clip(Y,0,c.shape[0]-1)); g=c[max(0,yi-2):yi+3,max(0,xi-2):xi+3]; m=int(((g[...,2].astype(int)-g[...,0])>20).sum())
        if best is None or m>best[0]: best=(m,X,Y)
    return c,best[1],best[2]
WH={}
def upright(sc): a,b=scythe_parts(sc); return np.rot90(a,-1).copy(),np.rot90(b,-1).copy()
SC=.53; OY=36; GRIP=(int(112*SC)-1-int(36.5*SC),150*SC)       # where the shaft lies in the upright picture, and where the hand is
def hold(q,which,sc_pic):
    """scythe behind the fingers"""
    x,y=hand_xy(which); o=cv(FW+60,FH+OY+2); over(o,q,40,OY); X,Y=spot(which); over(o,sc_pic,X,Y); over(o,hand_only(which,q),40,OY); return o
def spot(which): x,y=hand_xy(which); return 40+x-GRIP[0],OY+FT-int(282*SC)+2
# ---- shots
def r_one():
    b=np.array(LAY['d6_back'][0]) if 'd6_back' in LAY else __import__('build_ender_films').part(pic_rise,'back'); sv('d6_back',b); n=12
    sv('r_before',np.concatenate([fig('before',i/n*2*math.pi,1.,i==9) for i in range(n)],1),n)
    a,b_=scythe_parts(.52); a,wx,wy=laid(a,10,(68*.52,38*.52)); WH['1']=(wx,wy); b_=laid(b_,-16); sv('r_blade',a); sv('r_shaft',b_); sv('r_glow',light(90,70,45,35,44,(120,70,230),30,1.3)); sh=cv(80,14); ink(sh,em(80,14,40,7,30,5),(20,14,34)); sh[...,3]=np.where(sh[...,3]>0,130,0); sv('r_shadow',sh)
def r_two():
    w,h=400,200; Y,X=np.mgrid[0:h,0:w]; hz_=-60.; d=60./(Y-hz_)*100; u=(X-200)*d/60.; v=d; n=fbm(h,w,26,5); val=.30+n*.26-np.hypot((X-200)/420.,(Y-110)/260.)*.24; o=cv(w,h); o[...,3]=255
    tile=np.floor(v/9.); uu=u/22.+(tile%2)*.5; val+=(rnd(3).rand(64,64)[(tile.astype(int))%64,np.floor(uu).astype(int)%64]-.5)*.12; o[...,:3]=ramp_at(VFL,val,bayer(h,w),.6); fu=uu-np.floor(uu); fv=v/9.-tile; seam=(fu<.035)|(fv<.05); o[seam,:3]=(o[seam,:3]*.62).astype(np.uint8); lit=((fu>.035)&(fu<.06))|((fv>.05)&(fv<.09)); o[lit,:3]=np.clip(o[lit,:3]*1.18,0,255)
    for r_,t in((190,3.4),(176,1.4)): q=np.hypot((X-200),(Y-10)*1.55); m=np.abs(q-r_)<t; ink(o,m,GLD[2]); ink(o,m&~np.roll(m,1,0),GLD[4])
    for k in range(5): x=200+(k-2)*70; ink(o,lm(w,h,[(200+(k-2)*20,-20),(x*1.0+(k-2)*60,210)],1.8,None,False)&(np.hypot(X-200,(Y-10)*1.55)<176),GLD[2])
    sv('r2_floor',o); a,b=scythe_parts(1.02); a,wx,wy=laid(a,14,(68*1.02,38*1.02)); WH['2']=(wx,wy); b=laid(b,-22)
    for n_,p in(('r2_blade',a),('r2_shaft',b)):
        s=p.copy(); m=s[...,3]>0; s[m]=(14,9,26,150); sv(n_+'_s',s); rim(p,H('c8a8ff'),0,1,.5); sv(n_,p)
    sv('r2_glow',light(260,180,130,90,120,(130,76,235),84,1.3)); sv('r2_core',light(80,80,40,40,30,(210,180,255),28,1.1,5)); [sv(f'r2_p{i}',rock(*z)) for i,z in enumerate(((13,10,5),(8,7,9),(5,5,3)))]
def r_three():
    a,b=upright(SC); w=whole(SC); sv('r3_a',a); sv('r3_b',b); n=12; fr=[]
    for i in range(n): fr.append(hold(fig('before',i/n*2*math.pi,1.7,i==9),'before',w))
    sv('r3_hold',np.concatenate(fr,1),n); sv('r3_seam',light(120,120,60,60,56,(190,140,255),56,1.2)); g=cv(FW,FH)
def morph():
    n=26; fr=[]; w=whole(SC); nz=noise2(FH,FW,9,5,14)*.7+noise2(FH,FW,4,8)*.3; Y,X=np.mgrid[0:FH,0:FW]; up=(FT-Y)/116.; bx,by=hand_xy('before'); ax,ay=hand_xy('after'); shift=0
    r=rnd(12); S_=[(r.uniform(0,6.28),r.uniform(16,40),r.uniform(-.10,.16),r.randint(4,12),r.randint(0,6)) for _ in range(46)]
    for i in range(n):
        p=-.12+1.42*(i/(n-1.)); ph=i*.85; wild=1.6+2.6*math.exp(-((i-13)/7.)**2); q0=fig('before',ph,1.4+.4*wild); q1=fig('after',ph,wild); f=up+(nz-.5)*.34; new=f<p; q=np.where(new[...,None],q1,q0); on=q[...,3]>0; e=np.abs(f-p); u=ndi.binary_dilation(on,iterations=1)
        ink(q,on&(e<.045),AUR[3]); ink(q,on&(e<.02),AUR[4]); d=on&(f>p)&(f<p+.16)&(bayer(FH,FW)<.55); q[d,:3]=(q[d,:3]*.45+np.array(NEB[2])*.55).astype(np.uint8)
        o=hold(q,'after' if p>.55 else 'before',w); H_,W_=o.shape[:2]; fy=FT+OY-p*116
        for an,ra,dy,ln,c in S_:       # rags of night that wind around him and lie down as the robe
            t=an+i*.55; life=1-abs((p-.5+dy))*1.1
            if life<=0 or i>n-3: continue
            x=40+CX+math.cos(t)*ra*(.55+.45*life); y=fy+math.sin(t)*8+dy*90; x2=40+CX+math.cos(t-.34)*ra*(.6+.45*life); y2=fy+math.sin(t-.34)*8+dy*90+3; m=lm(W_,H_,[(x,y),((x+x2)/2,(y+y2)/2-1),(x2,y2)],2.6*life+.6,.8,False)
            if math.sin(t)<0: m&=o[...,3]==0
            ink(o,m,[BD.RB[1],BD.RB[2],BD.LI[1],BD.LI[2],BD.RB[0],AUR[3]][c])
        fr.append(o)
    sv('r4_turn',np.concatenate(fr,1),n); m=12; sv('r4_after',np.concatenate([hold(fig('after',i/m*2*math.pi,1.7,i==8),'after',w) for i in range(m)],1),m); L_=light(400,237,200,190,150,(96,56,200),60,1.3); sv('r4_light',L_); sv('r4_beam',light(120,237,60,140,56,(90,64,180),190,1.2))
def epx(a):
    """twice as big, edges stay clean"""
    h,w=a.shape[:2]; p=np.pad(a.astype(int),((1,1),(1,1),(0,0)),mode='edge'); P=p[1:-1,1:-1]; A=p[:-2,1:-1]; B=p[1:-1,2:]; Cc=p[1:-1,:-2]; D=p[2:,1:-1]; eq=lambda x,y:(np.abs(x-y).sum(-1)<26); o=np.repeat(np.repeat(P,2,0),2,1)
    for (i,j),c,x,y,z,k in(((0,0),Cc,A,D,B,A),((0,1),A,B,Cc,D,B),((1,0),D,Cc,B,A,Cc),((1,1),B,D,A,Cc,D)): m=eq(c,x)&~eq(c,y)&~eq(x,z); o[i::2,j::2][m]=k[m]
    return o.astype(np.uint8)
def face():
    t=HF['after'][0:46].copy(); b=t[...,3]==0; big4=epx(epx(np.pad(t,((3,0),(6,6),(0,0))))); w,h=320,190; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,C('0a0716','150e2c','24174a','34206a'),.8,np.clip(1.1-np.hypot((X-160)/200.,(Y-80)/130.),0,1)); sv('r5_back',o); fr=[]; H_,W_=big4.shape[:2]; ex=[(6+e)*4+2 for e in EYE['after']]; ey=(3+19)*4+4
    for i,k in enumerate((0,0,.2,.45,.66,.66,.66,.66)):
        q=big4.copy(); M=lambda p:pm(W_,H_,p); 
        for sg,x in zip((-1,1),ex):
            ink(q,pm(W_,H_,[(x-8,ey-7),(x+8,ey-7),(x+8,ey+7),(x-8,ey+7)],False)&(q[...,3]>0),C('d9ae9c')[0]); ink(q,pm(W_,H_,[(x-8,ey-7),(x+8,ey-7),(x+8,ey-3),(x-8,ey-3)],False),C('a87f86')[0])
            if k>0:
                hh=6*k; ink(q,em(W_,H_,x,ey+1,7.4,hh),C('e8e2f4')[0]); ir=em(W_,H_,x,ey+1,4.2,5.4)&em(W_,H_,x,ey+1,7.4,hh); ink(q,ir,AUR[1]); ink(q,ir&(np.mgrid[0:H_,0:W_][0]>ey+1),AUR[2]); ink(q,em(W_,H_,x,ey+1,1.8,2.6)&ir,C('1a0e34')[0]); ink(q,em(W_,H_,x-2,ey-1.4,1.1,1.1)&ir,C('ffffff')[0]); ink(q,lm(W_,H_,[(x-8,ey+1-hh*.35),(x-4,ey-hh+.4),(x+4,ey-hh+.4),(x+8,ey+1-hh*.35)],2.6,None),C('1c1426')[0])
            else: ink(q,lm(W_,H_,[(x-7,ey+2),(x-3,ey+4),(x+3,ey+4),(x+7,ey+2)],2.4,None),C('2a1c30')[0])
            ink(q,lm(W_,H_,[(x-sg*6,ey-9),(x+sg*2,ey-11),(x+sg*8,ey-9)],2.8,1.4),C('3c3058')[0])
        mx=sum(ex)//2; ink(q,lm(W_,H_,[(mx+1,ey+6),(mx+3,ey+13),(mx-1,ey+14)],1.8,1.2,False),C('c08f84')[0]); ink(q,lm(W_,H_,[(mx-5,ey+22),(mx,ey+22.6),(mx+5,ey+21.6)],2.2,1.2,False),C('a86a6c')[0]); ink(q,lm(W_,H_,[(mx-2.5,ey+25.4),(mx+3,ey+25.4)],1.4,1.,False),C('d49a8c')[0])
        fr.append(q)
    sv('r5_face',np.concatenate(fr,1),8); g=cv(W_,H_)
    for x in ex: l=light(W_,H_,x,ey+1,26,(48,22,104),12,1.2); g[...,:3]=np.maximum(g[...,:3],l[...,:3]); g[...,3]=np.maximum(g[...,3],l[...,3])
    sv('r5_glow',g)
def far():
    b=png('base'); X0=DV.CX-210
    if 'd1_hall' not in LAY: sv('d1_hall',b[0:340,X0:X0+420].copy()); s=png('sky'); sv('d1_sky',s[60:420,380:820].copy()); sv('d1_fall',png('fall'),4); sv('d1_beam',light(420,340,210,150,190,(60,40,110),170,1.3))
    from dray_puppet import Rig,D0,FX,FY,SK,AUR as AU
    p0=dict(D0,sit=1.,h=15.,R=(-4.,-6.),L=(6.,19.),fl=(-8.,5.),fr=(8.,5.),sw=0.,hd=(-1.5,2.)); r=Rig('down'); [r.cloth(r.joints(p0),p0,i==0) for i in range(14)]; r.t=0; fr=[]; go=[]
    for i in range(8+14):
        k=i%8; bb=math.sin(k/8*2*math.pi); o,j=r.frame(dict(p0,h=15.+.6*bb,hd=(-1.5,2.+.5*bb),fade=max(0.,(i-7)/14.)*1.02),[],False); r.t=k; x,y=FX+int(round(j['hd'][0])),FY+int(round(j['hd'][1])); c=o[72:200,90:210].copy(); (fr if i<8 else go).append(c)
    sv('r6_dray',np.concatenate(fr,1),8); go.append(cv(120,128)); sv('r6_go',np.concatenate(go,1),len(go)); a=np.array(Image.open(BD.D_+'/player.png').convert('RGBA')); N=list(json.load(open(BD.D_+'/player.json'))['anchors']); w=whole(.27)
    def row(n,c):
        f=[]
        for i in range(c): o=cv(84,84); r_=N.index(n)*64; b_=a[r_:r_+64,i*64:i*64+64]; up='up' in n; X_=52+(0 if up else -34); (over(o,w,X_-10,82-w.shape[0]+[0,-1,0,0,-1,0][i%6]) if up else 0); over(o,b_,10,20); (0 if up else over(o,w,X_,82-w.shape[0])); f.append(o)
        return np.concatenate(f,1)
    sv('r6_walk',row('walk_up',6),6); sv('r6_stand',row('idle_up',4),4)
def last():
    w,h=400,250; o=sky(w,h,C('120c2a','20164a','38286e','5a4494','8a6cba','c09cd0','e8c4d4'),.9,np.clip(np.mgrid[0:h,0:w][0]/190.,0,1)); stars(o,170,4,C('b8a8f0','ffffff'),130); moon(o,262,62,34,C('b8a4d8','d6c4e6','f0e2f2','fff8fa')); Y,X=np.mgrid[0:h,0:w]; over(o,light_(w,h)); sv('r7_sky',o)
    for i,(b,am,c,sd) in enumerate(((150,40,C('4a3878','5c4890','7660a8','9a84c4'),3),(176,26,C('32265a','40306c','54428a','7660a8'),8))): sv(f'r7_hill{i}',mountains(w,h,b,am,c,sd))
    for i in(0,1): z=png(f'clouds{i}'); sv(f'r7_mist{i}',z[:120,100+i*150:100+i*150+520].copy())
    c=cv(260,90); top=[(0,40),(18,30),(50,24),(96,22),(150,22),(182,28),(206,40),(216,58),(236,90),(0,90)]; m=pm(260,90,top,False); from void_kit import VST; Yc,Xc=np.mgrid[0:90,0:260]; n=fbm(90,260,14,6); c[m,:3]=ramp_at(VST,.42-(Yc-20)/110.+(n-.5)*.4,bayer(90,260),.7)[m]; c[m,3]=255; e=m&~np.roll(m,1,0); ink(c,e,VST[-1]); ink(c,np.roll(e,1,0)&m,VST[-2]); r=rnd(5)
    for _ in range(26): x=r.randint(10,200); y=int(np.where(m[:,x])[0][0]); hh=r.randint(2,6); ink(c,lm(260,90,[(x,y+1),(x+r.randint(-2,3),y-hh)],1.,None,False),C('3a2c62','6a58a0')[r.randint(2)]); r.rand()<.4 and ink(c,em(260,90,x+.5,y-hh,1.4,1.4),C('e8dcf8')[0])
    sv('r7_cliff',c); g=light(400,250,262,62,150,(34,26,50),120,1.3); sv('r7_moon',g); q=cv(24*6,24)
    for i in range(6): l=light(24,24,12,12,8+2*math.sin(i),(200,180,255),None,1.2,4); q[:,i*24:i*24+24]=l
    sv('r7_soul',q,6)
def light_(w,h): return cv(w,h)
ALL=(r_one,r_two,r_three,morph,face,far,last)
def film():
    A=lambda **k:k; X=200-CX; Y=214-FT; HX,HY=X-40,Y-OY; sx,sy=spot('before'); JX,JY=HX+sx,HY+sy; bo=int(150*SC); bx=int(112*SC)-int(17*SC)-int(40*SC)
    w1,w2=WH.get('1',(35,20)),WH.get('2',(69,39)); FL=json.load(open(f'{VD}/void.json'))['falls']; X0=DV.CX-210; ty=DV.CY-DV.RY+58-108+10-20
    base=lambda y0,y1,at,go=0.:[['d6_back',V(-40,y0),V(-40,y1),A(go=go,at=at)],['d6_glow',V(0,0),V(0,0),A(on=0,add=True,beat=[.4,.4])],['r_shadow',V(160,207),V(160,207),A(on=0)]]
    col=lambda c:('col',c); souls=[['r7_soul',V(30+i*37%330,190+(i*29)%50),V(44+(i*53)%330,-30-(i*17)%40),A(add=True,frames=6,fps=5.,go=1.+i*.7,at=9.+i*.8,ease='line',show=1.+i*.7,fade=.8,sway=4.)] for i in range(12)]
    return dict(reborn=dict(music='music_ender_dawn',wind=True,shots=[
      dict(time=9.,open=1.6,lines=[[1.,'Dray never really killed Death.'],[4.8,'He only broke it, so that his potion would work.']],layers=base(-62,-99,6.4,1.4)+[['r_before',V(X,Y),V(X,Y),A(on=0,frames=12,fps=7.)],['r_blade',V(62,186),V(62,186),A(on=0)],['r_shaft',V(226,204),V(226,204),A(on=0)],['r_glow',V(62+w1[0]-45,186+w1[1]-35),V(62+w1[0]-45,186+w1[1]-35),A(on=0,add=True,beat=[.8,.9])]],specks=['soul',36],events=[[5.,'sound','shrine']]),
      dict(time=8.,join='cut',lines=[[.7,'Two pieces, for a thousand years.'],[4.3,'He sat on them, so that nobody would pick them up.']],layers=[['r2_floor',V(-40,-34),V(-40,-46)],['r2_blade_s',V(58,62),V(58,62),A(on=0,hide=5.,fade=1.2)],['r2_shaft_s',V(240,108),V(240,108),A(on=0,hide=5.4,fade=1.2)],['r2_blade',V(54,56),V(62,-190),A(on=0,bob=1.2,go=3.8,at=7.8,ease='in')],['r2_shaft',V(236,102),V(228,-150),A(on=0,bob=1.2,go=4.2,at=8.,ease='in')],['r2_glow',V(w2[0]-130,w2[1]-90),V(w2[0]-130,w2[1]-90),A(on=3,add=True,beat=[1.1,.85])],['r2_core',V(w2[0]-40,w2[1]-40),V(w2[0]-40,w2[1]-40),A(on=3,add=True,beat=[1.1,.9])]]+[[f'r2_p{i%3}',V(a_,b_),V(a_+c_,-60),A(on=0,go=4.+i*.22,at=8.4,ease='in')] for i,(a_,b_,c_) in enumerate(((70,150,-8),(150,168,6),(214,60,10),(300,150,4),(120,70,-6),(250,176,8),(330,96,0)))],specks=['soul',60],events=[[.8,'sound','shrine'],[2.6,'shake',.25],[3.8,'sound','charge'],[3.9,'shake',.5],[5.4,'shake',.6]]),
      dict(time=7.,join='cut',lines=[[.6,'"All right, then. Come here."']],layers=base(-88,-76,6.5)+[['r_before',V(X,Y),V(X,Y),A(on=0,frames=12,fps=7.,hide=4.)],['r3_a',V(JX-46,JY-34),V(JX,JY),A(on=0,go=1.6,at=4.,ease='in',hide=4.,bob=1.)],['r3_b',V(JX+128,JY+bo-40),V(JX+bx,JY+bo),A(on=0,go=1.6,at=4.,ease='in',hide=4.,bob=1.)],['r3_hold',V(HX,HY),V(HX,HY),A(on=0,frames=12,fps=7.,show=4.)],['r3_seam',V(JX+GRIP[0]-60,JY+int(172*SC)-60),V(JX+GRIP[0]-60,JY+int(172*SC)-60),A(on=0,add=True,show=3.6,fade=.4,beat=[.9,.4])]],specks=['soul',90],events=[[1.6,'sound','souls'],[4.,'sound','slam'],[4.,'sound','thunder_b'],[4.,'flash',col('f0e4ff')],[4.,'shake',1.3],[4.,'specks',160]]),
      dict(time=11.,join='cut',lines=[[.7,'"It\'s cold."'],[6.6,'"No... it\'s quiet."']],layers=base(-76,-72,9.,2.)+[['r4_light',V(0,0),V(0,0),A(on=0,add=True,beat=[.8,.5])],['r4_beam',V(140,-14),V(140,-14),A(on=0,add=True,show=2.4,fade=2.,hide=9.6)],['r3_hold',V(HX,HY),V(HX,HY),A(on=0,frames=12,fps=7.,hide=2.2)],['r4_turn',V(HX,HY),V(HX,HY),A(on=0,frames=26,fps=3.7,once=True,show=2.2,hide=9.2)],['r4_after',V(HX,HY),V(HX,HY),A(on=0,frames=12,fps=7.,show=9.2)]],specks=['soul',130],events=[[2.2,'sound','dray_vanish'],[2.4,'shake',.5],[4.2,'sound','charge'],[5.,'shake',.6],[7.,'shake',.8],[9.1,'sound','dray_ring'],[9.1,'flash',col('b890ff')],[9.1,'specks',160],[9.1,'shake',.9]]),
      dict(time=7.5,join='cut',lines=[],title='Death',sub='the Last Mercy',title_at=3.4,title_in=.6,low=True,layers=[['r5_back',V(0,-20),V(0,-34)],['r5_face',V(28,-14),V(28,-24),A(frames=8,fps=4.,once=True,start=1.6)],['r5_glow',V(0,0),V(0,0),A(on=1,add=True,show=2.3,fade=.6,beat=[.5,.3])]],specks=['soul',50],events=[[2.4,'sound','thunder_far'],[3.4,'sound','slam'],[3.4,'shake',.5]]),
      dict(time=15.5,join='dark',lines=[[2.2,'"Wait. Wait! I drank it! I can\'t die!"'],[5.6,'"You can now."'],[7.6,'"The others have waited long enough."']],layers=[['d1_sky',V(-60,-60),V(-60,-46),A(at=13.)],['d1_hall',V(-50,-ty-50),V(-50,-ty-14),A(at=14.)]]+[['d1_fall',V(f[0]-X0,f[1]),V(f[0]-X0,f[1]),A(on=1,frames=4,fps=8.)] for f in FL]+[['r6_dray',V(150,ty),V(150,ty),A(on=1,frames=8,fps=5.,hide=9.)],['r6_go',V(150,ty),V(150,ty),A(on=1,frames=15,fps=3.6,once=True,show=9.)],['d1_beam',V(0,0),V(0,0),A(on=1,add=True,beat=[.18,.4])],['r6_walk',V(168,ty+150),V(168,ty+82),A(on=1,frames=6,fps=7.,at=5.,ease='out',hide=5.)],['r6_stand',V(168,ty+82),V(168,ty+82),A(on=1,frames=4,fps=4.,show=5.)]],specks=['soul',46],events=[[.8,'sound','step'],[1.8,'sound','step'],[2.8,'sound','step'],[3.8,'sound','step'],[9.,'sound','souls'],[9.4,'specks',90],[11.,'specks',120]]),
      dict(time=19.,join='dark',lines=[[1.2,'That night, all over the world, the tired ones could finally sleep.'],[6.6,'And nobody had to be afraid of forever any more.'],[11.6,'']],title='Ashes of Eternity',sub='Thank you for playing',title_at=12.4,title_in=1.6,low=True,layers=[['r7_sky',V(-40,-8),V(-40,-40),A(at=14.)],['r7_moon',V(0,0),V(0,0),A(on=0,add=True,beat=[.15,.3])],['r7_hill0',V(-30,-6),V(-46,-52),A(at=15.)],['r7_mist0',V(-60,120),V(-130,74)],['r7_hill1',V(-20,-4),V(-52,-62),A(at=15.)]]+souls+[['r7_mist1',V(-120,136),V(-20,82)],['r7_cliff',V(-24,170),V(-24,105),A(at=11.)],['r4_after',V(6,24-FT-OY),V(6,24-FT-OY),A(on=5+len(souls)+1,frames=12,fps=7.)]],specks=['petal',70],events=[[1.,'sound','dray_star']])]))
if __name__=='__main__':
    n=int(ARGS[0]); need=((r_one,),(r_two,),(r_one,r_three),(r_one,r_three,morph),(face,),(far,),(r_one,r_three,morph,last))[n]
    if n in(0,2,3): import build_ender_films as BE; BE.sv('d6_glow',BE.trim(400,237,212,96,190,(70,44,150),150,1.3))
    [f() for f in need]; s=film()['reborn']['shots'][n]; I=[BF.still(s,float(t)) for t in ARGS[1:]]; c=3; R=[np.concatenate([np.pad(i,((1,1),(1,1),(0,0))) for i in (I+[I[-1]*0]*(-len(I)%c))[k:k+c]],1) for k in range(0,len(I),c)]; v=np.concatenate(R,0); Image.fromarray(v).resize((v.shape[1]*2,v.shape[0]*2),0).save(f'/tmp/wd/r{n}.png'); print(I[0].shape)
