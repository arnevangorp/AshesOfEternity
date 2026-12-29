"""Volcano, level 4, place 2: inside the castle of the King of the Volcano, after ConceptArt/Volcano_level9_castle_inside.png. The biggest place of the game so far:
hall, forge, barracks, training room, stores, armoury, map room, and at the end the arena in front of the throne. Coordinates are those of his picture."""
import os; os.environ.setdefault('PLACE','190x108x3.64')
from castle import *; from palace_kit import *; import castle as CA, pickle, math
IN_GAME=False      # build_king2.py sets this: the rock, the people, the hole behind the rock and the door beside the throne are things of their own there
def setc(L,*c): L[:]=[H(x) for x in c]
setc(CA.WAL,'1d1428','2c1e39','3b2948','503a5b','6b5070','8a6b88'); setc(CA.TOP,'3a2745','553c5c','735472','937089','b8929f','e0bfb8'); setc(CA.FLO,'46344f','584260','6a5170','7c617d','8f738a','a88a98'); setc(CA.RUG,'3c1422','5f1f2a','8a2c33','a83c3a'); setc(CA.GOL,'8a3c22','e0762e','ffb545'); CA.NIGHT[:]=H('120a1c')
FIRE=[H(c) for c in('c8401e','f07a2a','ffb545','fff0b0')]; RCK=[H(c) for c in('150e1f','221730','33233f','483250','604462','7e5b70','a27c84')]
ARENA=[(1236,268),(1600,268),(1650,318),(1650,510),(1604,556),(1236,556),(1196,516),(1196,318)]; THRONE=(1418,236)
def flames(o,x,y,w,h,ph=0.):
    for c,f in enumerate((1.,.74,.48,.24)):
        for i in range(int(h*(.16+.84*f))): t=i/(h*(.16+.84*f)); ww=w*.5*(.25+.75*f)*(1-t)**.7*(1+.3*math.sin(t*3.1)); xx=x+math.sin(ph+t*5.2)*w*.2*t; rect(o,int(round(xx-ww)),int(y-i),max(int(round(xx-ww))+1,int(round(xx+ww))),int(y-i)+1,FIRE[c])
def brazier(ph=0.):
    o=cv(44,96); T=CA.TOP; rect(o,8,78,36,95,T[1]); rect(o,8,78,36,81,T[4]); rect(o,8,92,36,95,T[0]); rect(o,12,54,32,79,T[2]); rect(o,12,54,16,79,T[4]); rect(o,28,54,32,79,T[1]); rect(o,4,42,40,55,RCK[3]); rect(o,4,42,40,45,RCK[6]); rect(o,6,52,38,55,RCK[1]); rect(o,8,40,36,43,FIRE[2]); flames(o,22,41,24,36,ph); flames(o,14,41,11,20,ph+2); flames(o,30,41,11,22,ph+4); return o
def furnace(k=0):
    """one of the three great ovens, with a chimney in which it glows"""
    o=cv(96,150); C=CA.WAL; r=rnd(k+3)
    def br(x0,y0,x1,y1,c):
        for j,y in enumerate(range(y0,y1,7)):
            for x in range(x0-(j%2)*6,x1,12): q=c+(r.rand()<.2)-(r.rand()<.2); a,b=max(x0,x),min(x1,x+12); rect(o,a,y,b,min(y1,y+7),C[q]); rect(o,a,y,b,y+1,C[min(5,q+1)]); rect(o,b-1,y,b,min(y1,y+7),C[max(0,q-1)])
    br(30,0,66,62,2); rect(o,26,0,70,6,CA.TOP[3]); rect(o,26,0,70,1,CA.TOP[5]); rect(o,42,14,54,52,RCK[0]); rect(o,44,16,52,50,FIRE[1]); rect(o,46,20,50,49,FIRE[3]); [br(30-i*3,60+i*5,66+i*3,66+i*5,3) for i in range(6)]; br(6,90,90,149,2); rect(o,2,88,94,94,CA.TOP[3]); rect(o,2,88,94,89,CA.TOP[5]); Y,X=np.mgrid[0:150,0:96]
    a=lambda q:((np.abs(X-48)<26+q)&(Y>=122)&(Y<149))|(np.hypot(X-48,Y-122)<26+q)&(Y<122); o[a(5)]=(*CA.TOP[2],255); o[a(1)]=(*RCK[0],255); m=a(0); o[m]=(*H('5a1c1c'),255); o[m&(Y>128)]=(*FIRE[0],255); flames(o,48,148,44,42,k); flames(o,32,148,20,28,k+2); flames(o,64,148,20,30,k+4); [rect(o,x,140,x+4,149,RCK[1]) for x in range(24,74,9)]; return o
def lavathrone():
    """the seat of the King: stone as the mountain made it, with fire running down on both sides"""
    w,h=330,250; o=cv(w,h); r=rnd(6); cx=w//2
    for lay in(0,1):
        for x in range(4,w-10,11):
            d=abs(x+5-cx); t=(24+d*.95+r.randint(-14,15)) if lay==0 else (110+d*.60+r.randint(-10,11)); t=max(4,t)
            if d>158 or (lay==1 and d<46): continue
            c=2+(lay==1); y1=h-int(26*(d/158.)) if lay==0 else h-2; rect(o,x,t,x+11,y1,RCK[c]); rect(o,x,t,x+4,y1,RCK[c+1]); rect(o,x+8,t,x+11,y1,RCK[c-1]); rect(o,x,t,x+11,t+4,RCK[c+3]); rect(o,x,t,x+11,t+1,RCK[min(6,c+4)])
    for sx in(-1,1):
        for q,(x0,y0,pts) in enumerate((((cx+sx*30),0,((0,0),(0,40),(34,78),(34,118),(74,150),(74,196),(112,228))),((cx+sx*98),88,((0,0),(0,52),(30,86),(30,130))))):
            p=[(x0+sx*a,y0+b) for a,b in pts]
            q_=[]
            for (a,b),(c,d) in zip(p,p[1:]): n=max(2,int(max(abs(c-a),abs(d-b)))); q_+=[(a+(c-a)*i/n,b+(d-b)*i/n) for i in range(n)]
            wd=[2.6+1.9*math.sin(i*.13+q*2+sx)+1.4*math.sin(i*.37)+i/len(q_)*2.4 for i in range(len(q_))]
            for k,col in((1.9,FIRE[0]),(.8,FIRE[1]),(-.5,FIRE[2]),(-2.3,FIRE[3])):
                for i,((x,y),v) in enumerate(zip(q_,wd)):
                    z=v+k; x=round(x+1.6*math.sin(i*.21)); z>.5 and rect(o,int(x-z),int(y),int(x+z)+1,int(y)+1,col)
            for i in range(14,len(q_),23): x,y=q_[i]; L=5+(i*7)%15; rect(o,int(x)-1,int(y),int(x)+2,int(y)+L,FIRE[0]); rect(o,int(x),int(y),int(x)+1,int(y)+L-2,FIRE[2])
    B=CA.TOP; rect(o,cx-42,60,cx+42,h-4,RCK[2]); rect(o,cx-42,60,cx-34,h-4,RCK[5]); rect(o,cx+34,60,cx+42,h-4,RCK[1]); [rect(o,cx-42+i*14,60-(18 if i in(0,5) else 34 if i in(1,4) else 48),cx-42+i*14+14,62,RCK[3+(i%2)]) or rect(o,cx-42+i*14,60-(18 if i in(0,5) else 34 if i in(1,4) else 48),cx-42+i*14+14,64-(18 if i in(0,5) else 34 if i in(1,4) else 48),RCK[6]) for i in range(6)]
    rect(o,cx-26,84,cx+26,190,RCK[1]); rect(o,cx-22,88,cx+22,188,H('5f1f2a')); rect(o,cx-22,88,cx+22,91,H('a83c3a')); rect(o,cx-60,150,cx-30,h-4,RCK[4]); rect(o,cx-60,150,cx-30,156,RCK[6]); rect(o,cx-60,150,cx-55,h-4,RCK[5]); rect(o,cx+30,150,cx+60,h-4,RCK[3]); rect(o,cx+30,150,cx+60,156,RCK[6]); rect(o,cx-30,186,cx+30,h-4,RCK[4]); rect(o,cx-30,186,cx+30,193,RCK[6]); rect(o,cx-30,h-12,cx+30,h-4,RCK[2]); return o
def lancet(w=16,h=42,two=False):
    """a narrow window with the fire of the mountain behind it"""
    n=2 if two else 1; g=w+6; o=cv(g*n+4,h+10); T=CA.TOP
    for k in range(n):
        x=2+k*g; Y,X=np.mgrid[0:h+10,0:g*n+4]; cx=x+g/2-.5; a=lambda q:((np.abs(X-cx)<w/2-2+q)&(Y>=12)&(Y<h+3+min(q,1)))|((np.hypot(X-cx,(Y-12)*.8)<w/2-2+q)&(Y<12)); o[a(3)]=(*T[2],255); o[a(3)&~np.roll(a(3),1,0)]=(*T[4],255); o[a(1)]=(*RCK[0],255); m=a(0); o[m]=(*FIRE[1],255); o[a(-2)]=(*FIRE[2],255); o[a(-4)&(Y>14)]=(*FIRE[3],255); o[m&(np.abs(X-cx)<1)]=(*H('7c2f1c'),255); o[m&(Y==h//2+4)]=(*H('7c2f1c'),255); rect(o,x-1,h+4,x+g,h+8,T[3]); rect(o,x-1,h+4,x+g,h+5,T[5])
    return o
def firebanner(w=38,h=104):
    o=cv(w+8,h); R=[H(c) for c in('5c1c2c','822833','a83a3c','cc5a48')]; rect(o,0,0,w+8,5,CA.TOP[3]); rect(o,0,0,w+8,1,CA.TOP[5])
    for x in range(w): e=h-18+int(16*(1-abs(x-w/2)/(w/2))); rect(o,4+x,5,5+x,e,R[2]); rect(o,4+x,e-4,5+x,e-2,FIRE[1]); (x<2 or x>w-3) and rect(o,4+x,5,5+x,e,FIRE[1]); (x in(3,4,w-5,w-6,13,25)) and rect(o,4+x,6,5+x,e-5,R[1])
    c=4+w//2; rect(o,c-1,26,c+1,h-26,FIRE[2]); [rect(o,c+d*i-(1 if d<0 else 0),y-i,c+d*i+(1 if d>0 else 2),y-i+2,FIRE[2]) for y in(h-40,h-52,h-64) for i in range(9) for d in(-1,1)]; return o
def post(h=92):
    o=cv(40,h+22); T=CA.TOP; rect(o,2,h+8,38,h+21,T[1]); rect(o,2,h+8,38,h+11,T[3]); rect(o,5,24,35,h+9,T[2]); rect(o,5,24,11,h+9,T[4]); rect(o,29,24,35,h+9,T[1]); rect(o,2,20,38,28,T[4]); rect(o,2,20,38,21,T[5]); rect(o,13,38,27,h-6,RCK[0]); rect(o,15,40,25,h-8,FIRE[1]); rect(o,17,45,23,h-9,FIRE[2]); rect(o,19,52,21,h-10,FIRE[3]); flames(o,20,21,18,20,1.); return o
def maptable():
    """the table with the map of the five islands"""
    o=cv(170,96); D=[H(c) for c in('2c1a22','4a2c2c','6e4436','916048','b98662')]
    for x in(18,58,98,138): rect(o,x-9,2,x+9,14,D[2]); rect(o,x-9,2,x+9,4,D[4]); rect(o,x-9,80,x+9,95,D[2]); rect(o,x-9,80,x+9,83,D[3]); rect(o,x-9,92,x+9,95,D[0])
    rect(o,4,12,166,82,D[1]); rect(o,4,12,166,72,D[3]); rect(o,4,12,166,14,D[4]); rect(o,4,70,166,72,D[0]); rect(o,20,18,150,66,H('d9b98c')); rect(o,20,18,150,20,H('f0d8ae')); r=rnd(5)
    for x,y,a in((40,48,9),(66,32,10),(92,50,8),(112,30,9),(134,48,8)): Y,X=np.mgrid[0:96,0:170]; m=np.hypot((X-x)/1.4,Y-y)+r.rand(96,170)*2<a; o[m]=(*H('9c7450'),255); o[m&(np.hypot((X-x)/1.4,Y-y)<a*.5)]=(*H('7a5638'),255)
    for a,b in(((44,46),(62,36)),((72,34),(88,48)),((96,46),(108,34)),((118,32),(130,46))): cv2.line(o,a,b,(*map(int,H('b8361c')),255),1)
    return o
def warm(o):
    """stone of the ogre palace in the colours of this castle"""
    o=o.copy(); r,g,b=[o[...,i].astype(int) for i in range(3)]; m=(o[...,3]>0)&(b>r-4)&(b>=g); l=(r*.3+g*.59+b*.11); L=[np.array(c)@[.3,.59,.11] for c in CA.TOP]; o[m,:3]=np.stack([np.interp(l*.86,L,[c[i] for c in CA.TOP]) for i in range(3)],-1)[m]; return o
def steps(w,h,n):
    o=cv(int(w),int(h)); hs=h/n
    for i in range(n): a,b=int(i*hs),int((i+1)*hs); c=CA.TOP; rect(o,0,a,w,b,c[3]); rect(o,0,a,w,a+1,c[5]); rect(o,0,a+int(hs*.55),w,b,c[1]); rect(o,0,b-1,w,b,c[0]); [rect(o,x,a+1,x+1,b-1,c[2]) for x in range(9+(i*7)%13,int(w),23)]
    return o
def lavapic(m):
    """lava in the stone gutters of the forge"""
    h,w=m.shape; r=rnd(4); P_=[(r.rand()*w,r.rand()*h) for _ in range(max(6,m.sum()//260))]; Y,X=np.mgrid[0:h,0:w]; d1=np.full((h,w),1e9); d2=d1.copy()
    for x,y in P_: d=np.hypot(X-x,Y-y); d2=np.where(d<d1,d1,np.minimum(d2,d)); d1=np.minimum(d1,d)
    e=d2-d1; o=cv(w,h); o[m]=(*FIRE[0],255); o[m&(e<9)]=(*FIRE[1],255); o[m&(e<4.5)]=(*FIRE[2],255); o[m&(e<1.8)]=(*FIRE[3],255); rim=ndi.binary_dilation(m,np.ones((3,3)),iterations=5)&~m; o[rim]=(*CA.TOP[3],255); o[rim&~np.roll(rim,1,0)]=(*CA.TOP[5],255); o[rim&np.roll(m,1,0)]=(*CA.TOP[5],255); in_=m&~np.roll(m,4,0); o[in_]=(*RCK[1],255); return o
def rooms(s):
    B=s.box; Wy=s.way
    B(662,834,870,918,34,8); B(556,408,954,722,46,12); Wy(716,716,800,840)                                  # way in, great hall
    B(696,124,822,250,34,10); Wy(722,246,796,412)                                                            # the balcony behind the hall
    B(92,600,562,642,28); B(164,694,466,792,30,6); Wy(246,638,312,698); B(476,746,720,786,24); Wy(460,748,482,784); Wy(486,638,526,750)    # the long hallway, training
    B(116,420,236,524,28,4); B(320,420,440,524,28,4); B(252,346,306,604,0); Wy(232,474,256,508); Wy(302,474,324,508)            # barracks
    B(82,310,478,350,28); B(62,180,446,268,50,8); Wy(246,264,310,314); B(480,164,526,482,26); Wy(474,312,484,348); B(480,442,560,482,0)  # forge
    B(552,152,662,236,30,4); Wy(522,196,556,228)                                                             # stores
    B(866,156,1070,236,30,6); Wy(966,232,1008,306); B(966,302,1010,478,28); Wy(950,434,970,474)                # armoury
    B(1006,350,1186,392,28); B(1100,176,1150,354,28)                                                          # side corridor
    B(970,592,1094,722,30,4); Wy(950,660,974,700)                                                             # map room
    B(1006,440,1164,480,24); B(1118,476,1164,642,0); B(1118,602,1470,644,24); Wy(1386,552,1452,606)            # to the arena
    B(796,746,1330,788,24); B(1286,640,1330,750,0)                                                            # long way round
    s.room(ARENA,70); s.box(1312,214,1524,272,96)
def plan():
    s=Castle(29); s.add(CAMP); s.add(CAVE); s.add(FORT); s.add(PAL); s.pic.update(brazier=brazier(),oven_0=furnace(0),oven_1=furnace(1),oven_2=furnace(2),lavathrone=lavathrone(),litwindow=lancet(12,24),bigwindow=lancet(20,64,True),wallbanner=firebanner(),stairpost=post(),maptable=maptable()); [s.pic.__setitem__(k,warm(s.get(k))) for k in('pilaster','pilaster_l','shelf_a','shelf_b','shelf_c','armorrow')]
    rooms(s); s.build(thick=16); wall=[]; O=lambda n,x,y,dy=0: wall.append((n,x,y,dy)); K=CA.KK
    def torch(x,y,r=110,a=.85): s.props.append((y*SN,x*SN,(y-9)*SN,K.walltorch(1),0)); s.lamp(x,y-10,r,a)
    def fire(x,y,r=170): s.P('brazier',x,y,0,.6); s.lamp(x,y-34,r,1.,(255,160,84))
    def win(x,y,big=False,dy=None): O('bigwindow' if big else 'litwindow',x,y,-13 if not big else -30); s.lamp(x,y-20,70 if not big else 100,.62,(255,176,90))
    def stair(x0,y0,x1,y1,n): s.dec.append((steps((x1-x0)*SN,(y1-y0)*SN,n),x0*SN,y0*SN))
    def wins(y,xs,big=False): [win(x,y,big) for x in xs]
    def pil(y,xs,l=False): [O('pilaster_l' if l else 'pilaster',x,y) for x in xs]
    # rugs with his arrows
    s.rug([(758,914),(758,300)],74); s.rug([(1418,330),(1418,262)],70); s.rug([(1032,664),(1032,650)],96) ; s.rug([(280,750),(360,750)],50)
    # --- way in and the great hall
    stair(720,752,796,812,8); stair(724,262,794,376,14); [torch(x,834) for x in(684,848)]; wins(834,(702,830)); O('wallbanner',690,834,-40) if 0 else None
    for y in(486,588,690): [fire(x,y) for x in(660,856)]
    pil(408,(576,640,700,816,876,936),True); [O('wallbanner',x,408,-14) for x in(670,846)]; wins(408,(606,906),True); [torch(x,408) for x in(626,890,712,804)]
    for x in(712,804): s.P('stairpost',x,412,0,.4); s.P('stairpost',x,838,0,.4)
    wins(124,(738,780),True); [torch(x,124) for x in(712,806)]; [fire(x,176,130) for x in(714,804)]
    # --- the long hallway and what lies on it
    pil(600,(150,200,250,310,360,410,460,530)); IN_GAME or pil(600,(100,)); wins(600,(175,) if IN_GAME else (125,175)); wins(600,(335,385,435)); [torch(x,600) for x in(225,485)]; [O('wallbanner_s',x,600,-8) for x in(280,)] if 0 else None
    stair(248,646,310,690,5); pil(694,(172,240,318,390,458)); wins(694,(424,)); O('wallbanner_s',280,694,-6) if 0 else None; [torch(x,694) for x in(206,352)]
    for n,x,y in(('spears',186,706),('spears',214,706),('armorrow',196,752),('weaponrack',196,786),('effigy',356,722),('effigy',400,722),('cratepile_a',446,776),('cratepile_b',446,744),('barrel',424,786)): s.P(n,x,y,0,.5)
    pil(746,(484,540,600,660)); torch(570,746); win(630,746)
    # --- barracks
    for cx,q in((176,1),(380,-1)):
        a=cx-44*q
        for y,b in((452,'bunk_a'),(506,'bunk_c')): s.P(b,a,y,0,.5); s.P(('bunk_b'),a+44*q,y,0,.5)
        wins(420,(cx-20,cx+12)); torch(cx+42,420); s.P('eattable',cx+30*q,518,0,.5) if q>0 else s.P('crate',cx+38,518,0,.5)
    pil(310,(90,150,210,330,390,450)); [torch(x,310) for x in(120,360)]; wins(310,(180,420)); stair(254,552,304,592,4)
    # --- forge
    for i,x in enumerate((180,276,362)): s.P(f'oven_{i}',x,182,0,0); s.lamp(x,170,190,1.,(255,130,60))
    m=np.zeros((int(92*SN),int(388*SN)),bool)
    for x0,y0,x1,y1 in((14,8,26,84),(14,54,110,66),(98,8,110,66),(290,4,302,66),(224,54,302,66),(352,0,364,84),(290,30,364,42)): m[int(y0*SN):int(y1*SN),int(x0*SN):int(x1*SN)]=True
    s.dec.append((lavapic(m),62*SN,178*SN)); [s.lamp(x,y,120,.8,(255,120,50)) for x,y in((82,220),(120,240),(166,210),(360,220),(300,240),(420,220))]
    s.P('anvil',222,232,0,.5); s.P('smithtable',262,218,0,.5); s.P('orecart',206,256,0,.5); s.P('cratepile_a',430,262,0,.5); s.P('barrel',404,262,0,.5); torch(90,180); torch(430,180)
    # --- corridor, stores
    pil(164,(488,518)); torch(503,164); s.P('smalldoor',503,164,0,0) if 0 else None
    for n,x,y in(('barrel',562,168),('barrel',576,168),('cratepile_a',606,170),('cratepile_b',642,172),('shelf_a',566,200),('shelf_b',640,206),('cratepile_b',570,232),('sack_a',596,230),('sack_b',610,232),('crate',652,234)): s.P(n,x,y,0,.5)
    wins(152,(584,628)); torch(606,152)
    # --- armoury
    for n,x,y in(('spears',884,168),('spears',906,168),('weaponrack',938,170),('armorrow',1036,170),('spears',986,168),('smithtable',890,226),('cratepile_a',1052,228)): s.P(n,x,y,0,.5)
    wins(156,(912,962,1018)); [torch(x,156) for x in(872,938,990,1060)]; torch(988,302); pil(350,(1030,1070,1170)); torch(1050,350); win(1090,350) if 0 else None; torch(1125,176); win(1112,176); win(1138,176); s.P('chest' if 'chest' in s.pic else 'goldpile_a',1125,200,0,.4) if 0 else None
    # --- map room
    s.P('maptable',1032,684,0,.4); [s.P(n,x,606,0,.4) for n,x in(('shelf_a',992),('shelf_b',1032),('shelf_c',1072))]; wins(592,(1010,1052)); [torch(x,592) for x in(982,1032,1084)]
    pil(440,(1012,1066,1110,1150)); wins(440,(1040,)); torch(1088,440)
    pil(602,(1170,1226,1282,1338,1376,1462)); wins(602,(1198,1310)); [torch(x,602) for x in(1254,1358)]; s.P('shelf_c',1326,612,0,.4) if 0 else None
    pil(746,(880,940,1000,1060,1120,1180,1240)); wins(746,(910,1030,1150)); [torch(x,746) for x in(970,1090,1210,1270)]
    # --- the arena
    stair(1388,560,1450,600,5); stair(1330,246,1506,274,4); s.P('lavathrone',*THRONE,0,0); s.lamp(1418,190,330,1.,(255,140,64)); s.lamp(1418,428,420,.55,(255,190,140))
    pil(268,(1212,1268,1624) if IN_GAME else (1212,1268,1556,1624),True); wins(268,(1240,1296) if IN_GAME else (1240,1296,1540,1596),True); wins(214,(1324,1512),True) if 0 else None
    for x,y in((1222,356),(1624,356),(1240,520),(1604,520),(1318,292),(1518,292)): fire(x,y,200)
    s.sign=True
    # --- the rock in the long hallway
    s.lamp(100,622,60,.7,(150,220,255)); s.walls_=wall; pt=s._tops
    def sign():
        """the sign in the floor of the arena, after his picture"""
        cx,cy=1418*SN,428*SN; Y,X=np.mgrid[0:Hh,0:W]; d=np.hypot(X-cx,(Y-cy)*1.12); c=H('d8a890'); e=(np.abs(X-cx)/(26*SN))**.62+(np.abs(Y-cy)/(26*SN))**.62; m=((d>62*SN)&(d<67*SN)&(np.abs(((np.degrees(np.arctan2(Y-cy,X-cx))+360)%90)-45)<37))|((e<1)&(e>.52))|((np.abs(X-cx)<2)&(d>34*SN)&(d<100*SN))|((np.abs(Y-cy)<2)&(d>34*SN)&(d<112*SN))
        for sx in(-1,1):
            for sy in(-1,1): a=np.abs(X-(cx+sx*136*SN)); b=np.abs(Y-(cy+sy*86*SN)); m|=(np.maximum(a,b)>9*SN)&(np.maximum(a,b)<13*SN); q=np.abs((X-(cx+sx*136*SN))*sy*sx-(Y-(cy+sy*86*SN))); m|=(q<3)&(np.maximum(a,b)>13*SN)&(np.maximum(a,b)<34*SN)
        m&=s.F&(rnd(3).rand(Hh,W)>.04); s.o[m,:3]=(s.o[m,:3]*.10+np.array(c)*.90).astype(np.uint8)
    def with_walls():
        sign()
        for n,x,y,dy in wall: p=s.get(n); paste(s.o,p,int(round(x*SN-p.shape[1]/2)),int(round(y*SN+dy-p.shape[0]+(1 if dy==0 else 0))))
        for p,x,y in s.dec: paste(s.o,p,int(round(x)),int(round(y)))
        pt()
    s._tops=with_walls; s.dec_=s.dec; s.paint(); s.dec=[]; outside(s); arrows(s); IN_GAME or (rock(s),people(s)); s.hero=(758,892); return s
def outside(s):
    """the outer wall below, with light behind its windows and heavy pillars"""
    w=lancet(16,46); t=s.T|s.F|s.face; od=np.zeros((Hh,W),np.int32)
    for k in range(1,104): q=shift(t,k)&~t&(od==0); od[q]=k
    X=np.mgrid[0:Hh,0:W][1]; m=od>4; below=~shift(t,-104)&m; s.bricksof(m,CA.WAL,5); p=m&(X%92<26); s.o[p&(X%92<4),:3]=CA.WAL[4]; q=p&(X%92>22); s.o[q,:3]=CA.WAL[0]; B=F.bayer(Hh,W); f=np.clip(.30+od/112.,0,1); f=np.floor(f*8+B)/8; s.blend(m,CA.NIGHT,np.clip(f,0,1)); q=(od>0)&(od<=4); s.o[q,:3]=CA.TOP[0]
    for y,xs in((807,(196,250,310,372,430,820,880,960,1050,1130,1210,1290)),(660,(1360,1420)),(574,(1480,1540))):
        for x in xs: s.dec.append((w,x*SN-w.shape[1]/2,y*SN)); F.halo(s.o,int(x*SN),int(y*SN+28),34,np.array((255,150,70.)),.35,5)
def arrows(s):
    """the arrows on the long rug"""
    o=cv(44,26); [rect(o,22+d*i*2-1,2+i,22+d*i*2+2,5+i,FIRE[1]) for d in(-1,1) for i in range(11)]; [rect(o,22+d*i*2-1,12+i,22+d*i*2+2,14+i,H('e0762e')) for d in(-1,1) for i in range(11)]
    for y in(690,640,590,540,490,440,892,860): s.dec.append((o,758*SN-22,y*SN-13))
def rockpic():
    """a rock at the end of the long hallway, and the cold that comes from behind it"""
    o=cv(110,92); r=rnd(12); 
    for i,(x,y,w,h) in enumerate(((18,30,50,60),(50,18,44,72),(4,56,34,34),(74,52,34,38),(36,56,40,34))):
        p=[(x+w*.5+math.cos(a)*w*.52*(.86+r.rand()*.2),y+h*.5+math.sin(a)*h*.5*(.86+r.rand()*.2)) for a in np.linspace(0,6.28,8)[:-1]]; m=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],1); m=m>0; Y,X=np.mgrid[0:92,0:110]; t=(X-x)/w*.8+(Y-y)/h*1.1; c=[RCK[5],RCK[4],RCK[3],RCK[2],RCK[1]]; k=np.clip((t*3.1).astype(int),0,4); o[m]=np.dstack([np.array(c)[k],np.full(k.shape,255)])[m]; e=m&~np.roll(m,1,0); o[e]=(*RCK[6],255)
    fr=(o[...,3]>0)&(rnd(5).rand(92,110)<np.clip(.75-np.arange(110)/60.,0,1)[None,:]); o[fr]=(*H('bfe6f4'),255); return o
def rock(s):
    s.P(rockpic(),102,634,0,.4); g=cv(30,50); [rect(g,rnd(i).randint(0,26),rnd(i+40).randint(0,46),rnd(i).randint(0,26)+3,rnd(i+40).randint(0,46)+2,H('9fdcf0')) for i in range(16)]; s.dec.append((g,92*SN,606*SN))
def people(s):
    F_=pickle.load(open('/home/claude/v/foes.pkl','rb')); f=lambda k,x,y,fl=0:s.put(F_[k],x,y,fl,.6)
    for k,x,y,fl in(('spearman',690,540,0),('spearman',830,540,1),('ashbound',650,640,0),('ashbound',866,640,1),('golem',758,470,0),('magma_ball',700,690,0),('magma_ball',820,690,0),('spearman',726,200,0),('spearman',792,200,1),
        ('ashbound',420,626,0),('spearman',330,628,0),('lizard',200,628,0),('ashbound',280,480,0),('spearman',280,400,0),('ashbound',290,730,0),('ashbound',330,770,1),('spearman',380,760,1),('worker',170,226,0),('worker',246,250,1),('furnace',330,240,0),('worker',380,246,1),('magma_ball',140,336,0),('ashbound',420,336,0),('magma_ball',503,280,0),('spearman',503,400,0),('lizard',610,214,0),
        ('ashbound',930,214,0),('ashbound',1010,214,1),('spearman',988,380,0),('magma_ball',1090,376,0),('spearman',1130,280,0),('ashbound',1070,466,0),('spearman',1140,540,0),('ashbound',1220,630,0),('golem',1310,630,1),('magma_ball',1150,630,0),('lizard',1000,772,1),('spearman',1110,774,0),('ashbound',1200,774,1),('magma_ball',930,774,0),('magma_ball',1308,700,0),('ashbound',996,712,0),('worker',620,772,0)): f(k,x,y,fl)
    import volcano_king as V; k=V.rgba(V.small(V.KING['front'])); a=k[...,3]>0; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; s.put(k[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],1418,300,0,.6)
def make(out='/home/claude/v/k2.png'): s=plan(); return s.preview(out)
if __name__=='__main__': make()
