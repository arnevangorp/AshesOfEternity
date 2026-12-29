"""The film at the end of the volcano: Azrael waits in a black boat, you cross the sea together, and he leaves you on his island. Pictures here, times and words in king_shots.py ("crossing").
Azrael and you are the pictures of the game itself, so they look the same as everywhere. 1 pixel = 2 game pixels. python3 build_boat_film.py [show]"""
import re,sys,json; SHOW='show' in sys.argv
import build_films as B; from build_films import *
A_=f'{HERE}/../../Game/assets/characters/'; LAY.clear()
AZ=np.array(Image.open(f'{A_}enemies/azrael_fallen/azrael_fallen.png').convert('RGBA'))
def az(i): x,y=i%6*175,i//6*125; o=AZ[y:y+125,x:x+175].copy(); o[o[...,3]==0]=0; return o      # 0-11 stands, 12-19 opens his wings, 20-29 flies; feet at 87,112; looks to the left
def people(who):
    """{name of a movement: its pictures}; feet at 80,76 (or 40,56 for the small ones)"""
    d=f'{A_}{who}/player'; t=open(d+'_frames.tres').read(); im=np.array(Image.open(d+'.png').convert('RGBA')); sub={m.group(1):tuple(map(int,m.group(2).split(', '))) for m in re.finditer(r'id="([^"]+)"\]\natlas = [^\n]*\nregion = Rect2\(([^)]*)\)',t)}
    return {n:[im[y:y+h,x:x+w].copy() for x,y,w,h in(sub[k] for k in re.findall(r'SubResource\("([^"]+)"\)',f))] for f,n in re.findall(r'"frames": \[(.*?)\],\s*"loop": \w+,\s*"name": &?"(\w+)"',t,re.S)},json.load(open(d+'.json'))['foot']
YOU,YF=people('player_blackcloak'); OLD,OF=people('player')
def tint(o,c,k): o=o.copy(); m=o[...,3]>0; o[m,:3]=(o[m,:3]*(1-k)+np.array(H(c)[:3])*k).astype(np.uint8); return o
def edge(o,c,dx=1,dy=0,k=.75):
    """light on one side of a figure"""
    o=o.copy(); m=o[...,3]>0; q=np.roll(np.roll(m,dx,1),dy,0); r=m&~q; o[r,:3]=(o[r,:3]*(1-k)+np.array(H(c)[:3])*k).astype(np.uint8); return o
def at(o,p,x,y,f): over(o,p,int(x-f[0]),int(y-f[1]))
AF=(87,112)
# ---- the boat: black wood, a lantern with a pale light. behind = the far side, in front of it the people, then the near side
WB=C('0d0a16','1a1426','2c2238','44344c','6a5266')
def hull(w,h,cx,y,s,warm='c88a5a',near=True):
    o=cv(w,h); P=lambda p:[(cx+a*s,y+b*s) for a,b in p]
    if not near: m=pm(w,h,P([(-118,-20),(-90,-2),(-40,6),(40,6),(92,-3),(122,-24),(112,8),(-108,8)])); form(o,m,WB[:4],9*s,(-.2,.8),1.2,.3,.2,5); return o
    m=pm(w,h,P([(-126,-32),(-112,-6),(-84,8),(0,14),(84,8),(114,-8),(130,-36),(120,8),(94,30),(0,37),(-90,30),(-114,10)])); form(o,m,WB,15*s,(-.2,-.9),1.5,.42,.24,6); [ink(o,lm(w,h,P([(-108,a-4),(0,a+4),(110,a-6)]),1.1*s)&m,WB[0]) for a in(14,21)]; ink(o,lm(w,h,P([(-125,-31),(-111,-5),(-84,9),(0,15),(84,9),(113,-7),(129,-35)]),2.6*s),H(warm)); return o
def lamp(o,x,y,k,c=('3f8fa0','9fe6ea','f2ffff')): ink(o,lm(o.shape[1],o.shape[0],[(x,y),(x+2,y-20)],2),WB[3]); ink(o,pm(o.shape[1],o.shape[0],[(x-4,y-32),(x+7,y-32),(x+6,y-19),(x-3,y-19)],False),WB[2]); ink(o,em(o.shape[1],o.shape[0],x+1.5,y-25,3.4,4.4+.4*(k%2)),H(c[0])); ink(o,em(o.shape[1],o.shape[0],x+1.5,y-25,2.2,3.2),H(c[1])); ink(o,em(o.shape[1],o.shape[0],x+1.5,y-24.5,1,1.6),H(c[2]))
def party(k,n=12,you=True,rim='ff9a58',two=None):
    """everybody in the boat, one of n pictures. He sits at the back, you in front of him"""
    w,h=300,170; o=hull(w,h,150,120,1.,near=False); d=round(1.4*math.sin(k/n*2*math.pi)); z=az(k%12); at(o,edge(z,rim,-1),206,154+d*0,AF)
    if you: L=YOU['idle_right']; at(o,edge(L[k*len(L)//n%len(L)],rim,1),94,148,YF)
    over(o,hull(w,h,150,120,1.),0,0); lamp(o,22,92,k); return o
def fog(w,h,seed,cs,a=.5,y0=.3):
    """a bank of mist that thins out at the edges"""
    n=fbm(h,w,46,seed,14); Y,X=np.mgrid[0:h,0:w]; e=np.clip(1-np.abs(Y/h-.55)/.45,0,1)**.8*np.clip(np.minimum(X,w-1-X)/60.,0,1); v=np.clip((n-.5)*2.2+.45,0,1)*e; o=cv(w,h); m=v*a*1.9>bayer(h,w)*.92+.06; o[m,:3]=ramp_at(cs,np.clip(v,0,1),bayer(h,w),.6)[m]; o[m,3]=255; return o
# ---------------------------------------------------------------- 1 the landing stage below the castle
def quay():
    w,h=420,170; hz=88; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,C('120e24','221838','40244c','7a3450','c8603c','ffb060'),.9,np.clip(Y/hz,0,1)**1.3*np.clip(1.15-X/520.,0,1)); stars(o,46,5,C('8a84c0','ffffff'),36); over(o,cloudbank(w,h,8,C('2a1a3a','522848','984848','e88850'),15,(5,15),54)); save('s1_sky',o)
    save('s1_sea',frames([seapic(w,90,70,k,9,C('d87850','74344c','3c2042','1e1434','100c20')) for k in range(4)]),4)
    o=cv(w,h); n=noise1(w,4,((22,1),(7,.5)))*5; t=np.interp(np.arange(w),[0,212,232,262,300,420],[300,300,120,60,8,-40])+n; t=np.repeat(t[::6],6)[:w]; m=(Y>=t[None])&(Y<112); r=rnd(6); tone_=np.repeat(r.randint(0,3,w//6+1),6)[:w]; col=X%6; c=np.where(col<1,3,np.where(col<4,2,1))+(tone_[None]-1); K_C=np.array(C('0e0a18','1a1226','281c36','3a2a48','584060')); o[m,:3]=K_C[np.clip(c,0,4)][m]; o[m,3]=255; e=m&~np.roll(m,1,0); o[e,:3]=H('8a5a60')
    for x,y in((330,30),(352,44),(384,26),(398,58),(362,74)): ink(o,pm(w,h,[(x-2,y),(x+3,y),(x+3,y+9),(x-2,y+9)],False),FIR[2]); ink(o,pm(w,h,[(x-1,y+2),(x+2,y+2),(x+2,y+9),(x-1,y+9)],False),FIR[3])
    for q in(((352,-10),(346,40),(350,86),(346,112)),((398,60),(402,90),(398,112))): ink(o,lm(w,h,q,5),FIR[0]); ink(o,lm(w,h,q,3),FIR[1]); ink(o,lm(w,h,q,1.2),FIR[3])
    for i in range(9): x0,y0=300+i*13,108-i*9; ink(o,pm(w,h,[(x0,y0),(x0+60,y0),(x0+60,y0+12),(x0,y0+12)],False),H('3c2c44')); ink(o,pm(w,h,[(x0,y0),(x0+60,y0),(x0+60,y0+2),(x0,y0+2)],False),H('a87a70'))
    p=pm(w,h,[(214,108),(w,108),(w,130),(214,130)],False); o[p]=(*H('4a3850')[:3].astype(int),255); [o.__setitem__((slice(110,130),slice(x,x+1)),(*H('2c2036')[:3].astype(int),255)) for x in range(214,w,17)]; o[108:111,214:]=(*H('c08a78')[:3].astype(int),255); o[128:130,214:]=(*H('241a30')[:3].astype(int),255)
    for x in range(222,w,38): o[130:158,x:x+7]=(*H('1c1428')[:3].astype(int),255); o[130:158,x:x+1]=(*H('6a4650')[:3].astype(int),255)
    lamp(o,404,109,0,('c8481e','ffb050','fff2c0')); save('s1_rock',o)
    save('s1_boat',frames([party(k,12,False)[:,::-1] for k in range(12)]),12)
    L=YOU['walk_left']; save('s1_walk',frames([edge(q,'ffa060',1) for q in L]),len(L)); L=YOU['idle_left']; save('s1_stand',frames([edge(q,'ffa060',1) for q in L]),len(L))
# ---------------------------------------------------------------- 2 far out, the volcano gets small
def wide():
    w,h=420,190; hz=96; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,C('0c0a1c','1a1434','34204a','6a2e50','b8503c','ffa050'),.9,np.clip(1.04-np.hypot((X-300)/230.,(Y-96)/92.),0,1)); stars(o,90,7,C('8a84c0','ffffff'),70); over(o,cloudbank(w,h,33,C('1e142e','3e1e3e','74303c','c86038'),17,(5,16),70)); save('s2_sky',o)
    save('s2_isle',volcano(200,110,100,104,84,72,C('150e20','26162e','40203a','6a3440'),9)); save('s2_glow',light(200,110,100,40,70,(255,130,50),64,1.3,7)); save('s2_sea',frames([seapic(w,100,300,k,12,C('c05a3c','5e2844','2c1a3c','181232','0b0a1e')) for k in range(4)]),4); L=[]
    for k in range(8): z=party(k*12//8,12); q=cv2.resize(z,(100,57),interpolation=cv2.INTER_AREA); m=q[...,3]>120; q[...,:3]=(q[...,:3]*.62).astype(np.uint8); q[...,3]=m*255; q[~m]=0; ink(q,em(100,57,8,22,1.6,1.8),H('dffcff')); L.append(edge(q,'ff9a50',-1,0,.7))
    save('s2_boat',frames(L),8)
# ---------------------------------------------------------------- 3 in the boat
def close_by():
    w,h=520,170; hz=92; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,C('0b0a1e','15143a','2a2050','4c2c5a','84405a'),.9,np.clip(Y/hz,0,1)**1.4*np.clip(.55+X/900.,0,1)); stars(o,140,3,C('7a7ab8','ffffff'),74); over(o,volcano(w,h,452,93,44,32,C('1a1228','2c1a34','4a2840','7a4048'),6),0,0); halo(o,452,66,26,FIR[1],.35,4); over(o,cloudbank(w,h,14,C('1a1838','2e2450','503460','7a4a68'),18,(5,14),80)); save('s3_sky',o)
    save('s3_sea',frames([seapic(w,80,450,k,8,C('6a4468','383062','22244e','161a3c','0c1028')) for k in range(4)]),4); save('s3_boat',frames([party(k) for k in range(12)]),12)
    save('s3_near',frames([wave(480,60,k,C('2a2c5c','1a2048','10163a','080c22'),5,120,4,H('8a8ac0')) for k in range(8)]),8); save('s3_far',frames([wave(480,50,k,C('4a4278','2c2e60','1a2048'),2.4,80,3) for k in range(8)]),8)
# ---------------------------------------------------------------- 4 his face
def face():
    from design_eruption import close,R
    import design_eruption as DE; keep=DE.sky; DE.sky=lambda w,h,cols,*a:keep(w,h,R('0b0a1e','14123a','241c4c','3a2850','6a3a4c','b05a48'),*a)
    c=close(True); DE.sky=keep; Y,X=np.mgrid[0:c.shape[0],0:c.shape[1]]; full=c.shape[0]==360; c=(c[::2,::2] if full else c).copy(); save('s4_face',c)
# ---------------------------------------------------------------- 5 his island
MI=C('0c1220','18243a','2c4058','4c687e','7e9aa8','b8ccd0')
def dead(o,x,y,s,seed):
    r=rnd(seed)
    def br(p,a,l,w):
        if l<4*s: return
        q=(p[0]+math.cos(a)*l,p[1]+math.sin(a)*l); ink(o,lm(o.shape[1],o.shape[0],[p,q],max(1.,w),max(1.,w*.7),False),MI[0]); [br(q,a+d+r.uniform(-.2,.2),l*.68,w*.65) for d in(-.5,.42)]
    br((x,y),-math.pi/2+r.uniform(-.15,.15),17*s,3.2*s)
def ruin(o,x,y,w_,h_,c): W2,H2=o.shape[1],o.shape[0]; m=pm(W2,H2,[(x-w_,y),(x-w_,y-h_),(x+w_,y-h_*1.0),(x+w_,y)],False)&~(em(W2,H2,x,y-h_*.42,w_*.62,h_*.34)|pm(W2,H2,[(x-w_*.62,y),(x-w_*.62,y-h_*.42),(x+w_*.62,y-h_*.42),(x+w_*.62,y)],False))&~pm(W2,H2,[(x+w_*.2,y-h_*1.1),(x+w_*1.1,y-h_*1.1),(x+w_*1.1,y-h_*.62),(x+w_*.55,y-h_*.7)],False); ink(o,m,c); e=m&~np.roll(m,1,0); ink(o,e,MI[4])
def moonlit(o):
    """the light on the water comes from the moon here, not from the sun"""
    for a,b in(('fff0c0','e4f4f2'),('ffc894','a4c4ca')): o[(o[...,:3]==np.array(H(a)[:3]).astype(np.uint8)).all(2),:3]=np.array(H(b)[:3]).astype(np.uint8)
    return o
def island():
    w,h=420,190; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,C('0e1428','1a2540','2e4058','56707e','8aa4a8'),.9,np.clip(Y/104.,0,1)**1.5); stars(o,60,4,C('6a86a8','ffffff'),44); halo(o,214,44,58,H('c8e4e4'),.34,6); m=np.hypot(X-214,Y-44)<21; o[m]=(*H('dcecea')[:3].astype(int),255); m&=np.hypot(X-222,Y-39)<21; o[m]=(*H('f6fffc')[:3].astype(int),255); save('s5_sky',o); save('s5_sea',frames([moonlit(seapic(w,86,214,k,6,C('8aa4a8','4c687e','2c4058','18243a','0c1220'))) for k in range(4)]),4)
    def land(base,amp,cs,seed,x0,x1):
        o=cv(w,h); u=np.clip(np.minimum(np.arange(w)-x0,x1-np.arange(w))/56.,0,1); t=base-(u**.6)*amp*(.62+.38*noise1(w,seed,((46,1),(17,.5)))) ; m=(Y>=t[None])&(Y<base+1)&(u[None]>0); e=fbm(h,w,8,seed,20); o[m,:3]=ramp_at(cs,.62-(Y-t[None])/(amp*1.5)+(e-.5)*.8,bayer(h,w),.6)[m]; o[m,3]=255; q=m&~np.roll(m,1,0); o[q,:3]=cs[-1]; return o,t
    o,t=land(107,44,[mixc_(c,'56707e',.55) for c in MI[1:5]],5,30,396); [ruin(o,x,t[x]+3,9*s,30*s,mixc_(MI[2],'56707e',.45)) for x,s in((126,1.),(300,1.25),(330,.7))]; save('s5_far',o)
    o,t=land(110,30,MI[:5],9,66,366); [dead(o,x,t[x]+2,s,i) for i,(x,s) in enumerate(((112,1.),(150,.7),(276,.9),(318,1.2),(340,.6)))]; [ruin(o,x,t[x]+3,7*s,24*s,MI[1]) for x,s in((190,1.),(248,1.2))]
    ink(o,pm(w,h,[(60,112),(96,105),(330,105),(372,112)],False),MI[3]); r=rnd(8)          # the beach, and everybody who stands on it
    for i in range(26): x=80+i*10.6+r.randint(-3,4); y=108+r.randint(-1,3); s=r.randint(9,12); ink(o,pm(w,h,[(x-2.4,y),(x-1.6,y-s+3),(x+1.6,y-s+3),(x+2.6,y)],False),MI[0]); ink(o,em(w,h,x,y-s+1,1.7,1.8),H('dcecea') if i%3 else H('9fb8c0'))
    save('s5_isle',o); save('s5_mist0',fog(520,70,3,MI[3:],.52)); save('s5_mist1',fog(560,80,9,MI[2:],.60)); L=[]
    for k in range(8): z=party(k*12//8,12,rim='bfe6e8'); q=cv2.resize(z,(126,71),interpolation=cv2.INTER_AREA); m=q[...,3]>120; q[...,:3]=(q[...,:3]*.72).astype(np.uint8); q[...,3]=m*255; q[~m]=0; L.append(edge(q,'cfeeee',0,1,.6)[:,::-1])
    save('s5_boat',frames(L),8)
def mixc_(c,d,k): return np.array(c)*(1-k)+np.array(H(d)[:3])*k
# ---------------------------------------------------------------- 6 on the beach
def beach():
    w,h=420,170; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,C('101828','1e2c44','38506a','6a8694','a0b8ba'),.9,np.clip(Y/96.,0,1)**1.3); stars(o,40,6,C('6a86a8','ffffff'),36); halo(o,250,40,70,H('c8e4e4'),.30,6)
    t=74-22*noise1(w,3,((60,1),(22,.5))); m=(Y>=t[None])&(Y<104); o[m,:3]=ramp_at([mixc_(c,'6a8694',.45) for c in MI[1:4]],.6-(Y-t[None])/60.,bayer(h,w),.7)[m]; [ruin(o,x,t[x]+6,12*s,44*s,mixc_(MI[2],'6a8694',.35)) for x,s in((60,1.2),(330,1.),(372,.7))]; [dead(o,x,92,s,i+3) for i,(x,s) in enumerate(((112,1.5),(296,1.7),(398,1.1)))]
    L=OLD['idle_down']; r=rnd(5)
    for i,(x,y) in enumerate(((30,98),(66,102),(92,97),(128,103),(160,98),(192,101),(270,99),(304,103),(338,98),(362,102),(396,98))): z=L[i%len(L)]; q=tint(z,'3e566c' if y<100 else '4a6478',.72 if y<100 else .62); at(o,q,x,y,OF)
    g=Y>=100; e=fbm(h,w,12,4,40); o[g,:3]=ramp_at(C('141c2c','24324a','3a4e66','5a7288','86a0aa'),.70-(Y-100)/110.+(e-.5)*.7,bayer(h,w),.7)[g]; save('s6_back',o)
    q=cv(w,60); Y2,X2=np.mgrid[0:60,0:w]; t=20+np.interp(np.arange(w),[0,150,230,420],[60,44,16,-6])+noise1(w,7,((30,1),(9,.4)))*5; m=Y2>=t[None]; q[m,:3]=ramp_at(C('3a5a72','22384e','142236','0c1424'),(Y2-t[None])/46.+(fbm(60,w,9,5,20)-.5)*.4,bayer(60,w),.7)[m]; q[m,3]=255; e=m&(Y2<t[None]+2); q[e,:3]=H('dff0ee')[:3]; save('s6_sea',q)
    z=cv(300,170); over(z,hull(300,170,150,120,1.,'9fb8c0',near=False),0,0); over(z,hull(300,170,150,120,1.,'9fb8c0'),0,0); lamp(z,22,92,0); save('s6_boat',z)
    L=YOU['idle_right']; save('s6_you',frames([edge(q,'cfeeee',0,1,.7) for q in L]),len(L)); 
    for n,R_ in(('s6_az',range(12)),('s6_open',range(12,20)),('s6_fly',range(20,30))): L=[edge(az(i),'e6f6f4',0,1,.5) for i in R_]; save(n,frames(L),len(L))
    save('s6_mist',fog(560,64,12,MI[3:],.5))
if __name__=='__main__':
    for f in(quay,wide,close_by,face,island,beach): f()
    for n,(o,_) in LAY.items(): Image.fromarray(o).save(f'{OUT}/{n}.png')
    print(len(LAY),'pictures',sum(os.path.getsize(f'{OUT}/{n}.png') for n in LAY)//1024,'KB'); print({n:(o.shape[1]//f,o.shape[0],f) for n,(o,f) in LAY.items()})
    if SHOW:
        from king_shots import KING; I=[]
        for s in KING['crossing']['shots']: I+=[still(s,s['time']*t) for t in(.18,.55,.92)]
        q=np.zeros((-(-len(I)//3)*140,3*322,3),np.uint8); [q.__setitem__((slice(i//3*140,i//3*140+138),slice(i%3*322,i%3*322+320)),a) for i,a in enumerate(I)]; Image.fromarray(q).resize((q.shape[1]*2,q.shape[0]*2),0).save('/tmp/k4/boat.png')
