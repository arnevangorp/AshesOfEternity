"""Design of level 2, room 2: the wooden fortress and the gold cave. Layout after ConceptArt/level_5_goldcave.png."""
from plan import *; from design_camp import tallgrass
def recolor(im,cols):
    """same picture in other colours, by how light every pixel is"""
    o=im.copy(); m=o[...,3]>0; l=(o[...,:3]*[.3,.59,.11]).sum(2); v=(l-np.percentile(l[m],3))/(np.percentile(l[m],98)-np.percentile(l[m],3)); i=np.clip(np.round(np.clip(v,0,1)*(len(cols)-1)),0,len(cols)-1).astype(int); o[m,:3]=np.array(cols,np.uint8)[i][m]; return o
def voro(h,w,seed,n,sx=1.,sy=.62):
    from scipy.spatial import cKDTree
    r=rnd(seed); p=np.stack([r.uniform(0,w,n),r.uniform(0,h,n)],1); Y,X=np.mgrid[0:h,0:w]; d,i=cKDTree(p*[sx,sy]).query(np.stack([X.ravel()*sx,Y.ravel()*sy],1),k=2); return (d[:,1]-d[:,0]).reshape(h,w),r.rand(n)[i[:,0].reshape(h,w)]
CAVEP=[(742,214),(752,150),(815,104),(930,88),(1040,58),(1160,28),(1300,8),(1480,4),(1604,34),(1654,104),(1652,180),(1640,260),(1600,330),(1500,386),(1400,424),(1300,440),(1150,448),(1010,444),(900,424),(830,392),(780,346),(750,292)]
def daylight():
    """way out of the cave: evening light at the end of a short tunnel"""
    o=cv(58,62); Y,X=grid(o); m=(np.abs((X-28.5)/28)**2.4+np.clip((61-Y)/58.,0,9)**2.4<1); z=np.hypot((X-28.5)/28,(48-Y)/50.); tone(o,m,1.05-z,[CAV[0],CAV[1],H('4a5a5a'),H('8fb87a'),H('e8f0b0')],3,.14); return o
def cave(s):
    """the hill is cut open: a low floor in front, two high floors behind it with a bridge between, one ledge above"""
    o=s.o; cavem=F.pm(W,Hh,[(x*SN,y*SN) for x,y in CAVEP]); band=ndi.binary_dilation(cavem,ndi.generate_binary_structure(2,1),22); s.cavem,s.band=cavem,band
    g,t=voro(Hh,W,9,2300); L=.60+(t-.5)*.5; q=band&~cavem; o2=cv(W,Hh); tone(o2,q,L,ROCK,3,.05); e=q&(g<1.3); o2[e,:3]=np.array(ROCK[0]); e=q&(g>=1.3)&np.roll(g<1.3,1,0)&(L>.45); o2[e,:3]=np.array(ROCK[4]); edge=q&~ndi.binary_erosion(band,np.ones((3,3))); o2[edge,:3]=np.array(ROCK[0])
    A=atlas_of('cliff'); wall=recolor(A[3*96:4*96,3*128:4*128],CAV[:5]); yy,xx=np.mgrid[0:Hh,0:W]; wl=wall[yy%64,xx%128]; o2[cavem]=wl[cavem]; o2[cavem,:3]=mix(o2[cavem,:3].astype(float),CAV[0],.48).astype(np.uint8); qq=q|cavem; o[qq]=o2[qq]
    c=s.c=Plan(3); c.o=o; c.get('crate'); fl=recolor(atlas_of('path'),SAND[1:]); cl=recolor(A,[CAV[1],CAV[2],CAV[3],mixc(CAV[3],CAV[4],.6),CAV[5]]); low=recolor(atlas_of('path'),[CAV[2],CAV[3],mixc(CAV[3],CAV[4],.5),CAV[4],mixc(CAV[4],CAV[5],.6)])
    LOW=poly(new(),[(700,312),(1720,312),(1720,480),(700,480)]); HIGH=poly(new(),[(700,206),(1052,206),(1052,262),(700,262)]); poly(HIGH,[(1172,206),(1720,206),(1720,300),(1500,300),(1440,300),(1172,300)]); UP=poly(new(),[(1076,100),(1330,100),(1330,150),(1076,150)])
    z=new(); c.ground(z,z,z,[(LOW,0),(HIGH,3),(UP,3)]); c.stair(862,262,1,3,1,1); c.stair(1330,300,1,3,1,1); c.stair(1244,150,2,3,1,1); gap=np.zeros_like(c.Vw); j0=int(round(236*G_-1)); h=c.L[1][0]; row=h[j0+1]; xs=[i for i in range(int(1000*G_),int(1220*G_)) if not row[i]]; a,b=xs[0],xs[-1]; br=(j0,a,b)
    keepo=o.copy(); ml=[m for m,_ in c.L]; f=np.zeros_like(c.Vw); c.tiles('',ml[0],None,8,low)
    for m,k in c.L[1:]: d=drop(m,k,np.zeros_like(m)); c.tiles('',(d>0)|(m&ndi.binary_dilation(d>0,K8)),rows_of(d),6,cl); c.tiles('',m,None,8,fl); f=(f|(d>0))&~m
    c.facef=full(f); o[~cavem]=keepo[~cavem]; c.zones=np.zeros((Hh,W),bool); SC=[CAV[1],SAND[1],SAND[2],SAND[4],SAND[5]]
    for i0,j,w,k,*_ in c.stairs: p=stair_pic(w*16,k*16,SC,[CAV[0],CAV[2],CAV[3],CAV[4],CAV[5]],i0+j); x,y=(i0+(w-1)/2)*16,j*16+8; s.dec.append((p,x-p.shape[1]/2,y-3)); s.rec.append(('dec','stair',p,x-p.shape[1]/2,y-3)); s.block(x-w*8-10,y-12,x+w*8+10,y+k*16+22)
    LL=(b-a+1)*16+28; d,fr=bridge_h(LL,46); x,y=a*16-24,j0*16-7; s.dec.append((d,x,y-16)); s.props.append((y+54,x+d.shape[1]/2,y+52,fr,0)); s.rec+=[('dec','deck',d,x,y-16),('rail',fr,x+d.shape[1]/2,y+52,y+54)]; s.block(x-20,y-18,x+LL+24,y+66)
    s.facef|=c.facef&cavem; s.facef|=full(~(ml[0]|ml[1]|ml[2]|f))&cavem; s.walk&=~band; s.pathf&=~band; s.wet&=~band
    for x,y,r,a in((1490,160,230,.42),(870,170,110,.36),(1060,380,150,.30),(1330,230,150,.26),(1200,110,120,.24)): z=s.o.copy(); F.halo(z,x*SN,y*SN,r,np.array((255,176,70),float),a,6,m=cavem); s.o[cavem]=z[cavem]
    r=rnd(8); x=0
    while x<W:                                                       # gold teeth from the roof
        col=np.where(cavem[:,x])[0]
        if len(col) and col[0]<205*SN:
            w_=r.randint(7,14); L_=r.randint(20,46) if r.rand()<.4 else r.randint(6,20); y=col[0]-3; m=F.pm(W,Hh,[(x-w_/2,y),(x+w_/2,y),(x+1,y+L_)],False); s.o[m]=(*GOL[2],255); s.o[m&(xx<x-1)]=(*GOL[3],255); s.o[m&(xx>x+w_*.2)]=(*GOL[1],255); s.o[m&(yy<y+4)]=(*GOL[1],255); x+=int(w_*.62)
        x+=1
    # for the game: the picture of the inside, and where you can walk in there
    ys=np.where(band.any(1))[0]; xs=np.where(band.any(0))[0]; y0,y1,x0,x1=ys[0]//2*2,ys[-1]+1,xs[0]//2*2,xs[-1]+1; pic=s.o[y0:y1,x0:x1].copy(); pic[...,3]=np.where(band[y0:y1,x0:x1],255,0); s.under=[(pic,x0,y0)]
    ok=ndi.binary_erosion(cavem,np.ones((3,3)),iterations=5); at_=lambda m:np.array([[m[min(Hh-1,j*16),min(W-1,i*16)] for i in range(TW+1)] for j in range(TH+1)]); w=(ml[0]|ml[1]|ml[2])&~f&at_(ok)
    for i0,j,ww,k,*_ in c.stairs: w[j:j+k+2,i0:i0+ww]=True
    j0,a,b=br; w[j0:j0+3,a-1:b+2]=True; s.cave_walk=w; s.band_grid=at_(band)
HIDE=((200,844,3),(520,818,5),(880,784,3),(940,652,4),(1060,664,3),(1452,800,3),(1496,548,3),(470,444,4),(196,452,3),(850,584,0),(96,640,2),(96,470,2),(150,250,2),(1636,700,2),(560,330,2),(250,330,0),(1530,600,0),(1130,650,2))      # patches of high grass: x, y, how many tufts wide
def plan():
    """the whole place, not painted yet. build_cave.py turns this into the level"""
    s=Plan(12); s.add(CAMP); s.add(CAVE)
    START=[(-20,925),(60,884),(130,842),(220,800),(300,776),(384,772),(500,772),(620,772),(790,772),(860,744),(900,712),(985,692),(1050,716),(1110,764),(1240,800),(1400,786),(1500,736),(1566,690),(1580,640),(1580,560),(1562,500),(1600,460),(1700,448)]
    GATE=[(384,772),(384,556)]; CAVEW=[(735,480),(752,530),(752,650),(820,676),(890,710)]; SNEAK=[(60,884),(44,790),(52,700),(52,540),(60,430),(100,330),(150,300),(236,316),(300,340)]
    path=new()
    for p,w in((START,46),(GATE,46),(CAVEW,46),(SNEAK,38),([(1110,752),(1150,716),(1230,700)],40),([(752,540),(860,548),(1000,540),(1086,536)],34)): stroke(path,p,w)
    for a in((384,372,150,66),(1290,694,112,44),(735,496,60,20),(1086,536,40,16)): ell(path,*a)
    water=new(); poly(water,[(120,664),(180,646),(300,644),(480,644),(620,650),(720,650),(744,690),(728,728),(640,734),(500,732),(300,734),(200,728),(140,704)]); stroke(water,[(700,690),(700,830),(716,880),(760,980)],58); stroke(water,[(420,-20),(420,190)],56); ell(water,420,196,86,30)
    BASE=poly(new(),[(-20,-20),(1720,-20),(1720,574),(-20,574)]); HILL=poly(new(),[(-20,-20),(740,-20),(740,170),(640,160),(560,110),(480,88),(300,88),(200,120),(120,134),(-20,134)])
    keep=new(); [stroke(keep,p,w) for p,w in((START,100),(GATE,100),(CAVEW,96),(SNEAK,84))]
    for a in((380,350,270,130),(1290,690,200,96),(1080,524,170,50),(740,470,100,50),(90,770,70,50),(470,850,90,50),(1610,400,80,60),(1350,530,90,44),(560,790,120,40),(420,200,130,50),(380,460,262,96),(560,600,200,40),(220,600,200,30),(960,610,120,40)): ell(keep,*a)
    for x,y,w in HIDE: w and ell(keep,x+w*13-6,y,w*13+34,38)          # you must be able to stand in all of it
    s.ground(path,water,keep,[(BASE,2),(HILL,4)]); s.fall(420,88,1); s.stair(384,574,0,3); s.stair(752,574,0,3); s.stair(52,574,0,3); s.stair(1580,574,0,3); s.vbridge(384,690,3); s.hbridge(700,772,3)
    s.paint(); top=s.top_.copy(); cave(s); s.noforest[:]=s.band
    # things in the cave: gold along the walls, the ways stay free
    s.P('golddoor',1500,238,0,0); s.light(1500,150,120,(255,196,90),.32); s.put(daylight(),900,214,0,0,False); s.put('mineframe',900,222); s.light(886,184,46,(255,210,110),.4)
    for n,x,y in(('crate',800,226),('goldtable',990,220),('crystal_b',1212,222) if 0 else ('crystal_a',796,256) if 0 else ('barrel',822,224),('crystal_c',1384,228),('crystal_c',1618,232),('orecart',1250,258),('goldpile_a',1410,250),('goldpile_a',1600,262),('goldpile_a',1160,142),('barrel',1312,140),('mineframe',1130,400),('orecart',1200,404),('goldpile_b',980,414),('crystal_a',960,344),('crystal_b',1040,348),('crystal_b',1226,372),('goldpile_a',1010,362),('crystal_c',1450,404),('goldpile_b',1504,366),('crystal_a',1560,364),('goldpile_b',800,356) if 0 else ('crate',930,408)): s.P(n,x,y,0,.7)
    s.light(1120,370,46,(255,210,110),.4)
    s.P('cavemouth',735,488,0,0,road=False); s.light(735,442,70,(255,180,80),.35); s.P('flagpole',846,500); s.P('barrel',640,496)
    # the fortress: one closed wall, gate in front, a gap at the back
    s.pale([(112,552),(150,556),(214,556)],1,48); s.pale([(300,556),(330,556)],2,48); s.pale([(438,556),(462,556)],3,48); s.pale([(550,556),(600,552),(634,520),(640,484)],4,48)
    s.pale([(112,552),(106,500),(108,440),(124,390),(150,350)],5,32); s.pale([(200,290),(240,280),(330,276),(430,276),(520,282),(590,308),(622,360),(630,430)],7,32)
    s.P('logtower',258,560,0,.7); s.P('logtower',506,560,0,.7); s.P('biggate',384,558,0,.5,road=False); s.P('firebowl',312,574,road=False); s.P('firebowl',456,574,road=False); s.light(312,540,36,(255,150,70),.42); s.light(456,540,36,(255,150,70),.42)
    s.P('cookfire',384,392,road=False); s.light(384,370,80,(255,150,70),.42); s.P('log',310,384,road=False); s.P('log',458,384,road=False); s.P('awning_w',300,312); s.P('awning_r',372,308); s.P('awning_w',560,368); s.P('awning_r',170,440)
    for n,x,y in(('crate',296,314),('barrel',384,310),('crate',554,370),('crate',166,442),('crate',592,384),('barrel',146,446)): s.put(n,x,y,0,.8)
    for n,x,y,f in(('arch_small',470,880,0),('column_a',530,876,0),('blocks_a',420,884,0),('arch_small',1010,508,0),('arch_small',1160,508,0),('column_a',950,508,0),('blocks_c',1220,530,0)): s.P(n,x,y,f)
    s.flat(KK.arena(120,44),1086,536); s.P('watchpost',1370,556)
    # training ground of the ogres
    s.pale([(1172,664),(1200,630),(1290,620),(1380,630),(1420,670),(1420,712)],11,22); s.pale([(1180,738),(1240,752),(1320,752),(1390,742)],12,22)
    for x,y in((1218,664),(1366,664)): s.P('flagpole',x,y,road=False)
    for n,x,y in(('rock_big',1290,684),('blocks_a',1240,716),('blocks_c',1350,712)): s.P(n,x,y,road=False)
    for l,k,g in(([(150,630),(260,630)],1,40),([(120,700),(150,740),(250,756)],2,32),([(580,632),(660,632)],3,60),([(560,690),(600,690)],4,40),([(764,650),(770,720)],5,30),([(640,830),(650,900)],6,32),([(762,830),(800,910)],7,34),([(380,856),(420,860)],8,40),([(940,770),(1050,810)],9,44),([(1150,850),(1300,850)],10,50),([(1490,620),(1450,650)],11,34),([(1640,620),(1650,690)],12,40),([(860,620),(940,630)],13,40),([(1240,610),(1340,606)],14,60),([(560,210),(660,250)],15,40),([(1470,520),(1500,470)],16,34)): s.rocks(l,k,g,.3)
    s.P('firebowl',1606,414); s.P('firebowl',1606,500); s.pic['logbar']=logbar(0); s.put('logbar',1640,482,0,0); s.light(1606,382,34,(255,150,70),.4); s.light(1606,468,34,(255,150,70),.4)
    s.water_rock=[s.put('rock_a',560,694,0,.8),s.put('rock_c',600,706,0,.8)]
    for x,y,w in HIDE: tallgrass(s,x,y,w)
    for i,(x,y) in enumerate(((220,722),(250,726),(520,664),(560,662),(470,726),(520,728))): s.put(reeds(i),x,y,0,0,False); s.put(reeds(i+4),x+14,y+3,0,0,False)
    s.pale([(1640,336),(1640,372),(1640,404)],21,30); s.pale([(1640,500),(1640,536),(1640,570)],22,30)      # nobody walks around the barrier
    # Death calls: lilies and small flames, from the road to the locked door
    for i,(x,y) in enumerate(((930,674),(816,640),(800,560),(684,520),(790,300) if 0 else (826,262),(1010,262),(1190,300),(1290,262),(1400,290),(1430,262),(1570,262))): s.pic[f'wisp_{i}']=wisp(i); s.put(f'wisp_{i}',x,y-12,0,0,False,z=6); s.light(x,y-24,20,(150,130,255),.55)
    for i,(x,y) in enumerate(((950,672),(836,636),(816,566),(664,518),(806,266),(1030,264),(1210,302),(1390,262),(1456,294),(1550,264),(1590,292),(1420,298))): s.put(f'lilies_{"ab"[i%2]}',x,y,0,0,False)
    s.actor('ogre_brute',430,342)
    for x,y,f in((62,470,0),(280,352,0),(314,350,1),(930,254,0),(1190,146,0),(1470,284,0),(1070,420,0),(812,690,0),(960,712,1),(1576,508,0),(1300,716,0)): s.actor('ogre_raider',x,y,0,f)
    s.hero=(72,896); s.report(); s.goals((20,905),[(384,574),(384,372),(735,496),(1086,536),(1290,700),(1690,448),(52,540)])
    s.forest(s.walk|s.zones|s.pathf,s.wet|s.facef|s.band,.9,(27,17),.42); s.scatter(s.walk&~s.pathf&~s.zones&~s.band,170,130); return s
def make(out='/home/claude/v/d2.png'): return plan().preview(out)
if __name__=='__main__': make()
