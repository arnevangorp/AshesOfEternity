"""The film after the Magma Knight: the mountain breaks open, and far away on the next island somebody turns his head. 320 x 180, one pixel is two game pixels."""
import sys,os,math,pickle; H_=os.path.dirname(os.path.abspath(__file__)); sys.argv=sys.argv[:1]; sys.path[:0]=['/tmp/hold',H_]
import numpy as np, cv2; from PIL import Image; from scipy import ndimage as ndi; import film_kit as FK
from film_kit import H,sky,ramp_at,bayer,pm,lm,ink,over,cv
W,HT=320,180; R=lambda *a:[H(x) for x in a]
def puff(o,x,y,r,cols,light,seed=1):
    """one ball of ash; the side towards the fire is lit"""
    Y,X=np.mgrid[0:HT,0:W]; d=np.hypot(X-x,(Y-y)*1.12); m=d<r+np.sin(np.arctan2(Y-y,X-x)*5+seed)*r*.10; lx,ly=light[0]-x,light[1]-y; n=math.hypot(lx,ly)+1e-3; v=((X-x)*lx+(Y-y)*ly)/(n*r)*.5+.42-.0009*n*n/20.; o[m,:3]=ramp_at(cols,np.clip(v,0,1),bayer(HT,W),.8)[m]; o[m,3]=255
ASH_=R('1c1428','2c1d38','46283f','7a3440','c4502f','f59a42')
def cloud(o,cx,cy,light,seed=2,n=90,wide=120,top=0):
    r=np.random.RandomState(seed); P=[]
    for i in range(n): k=i/n; a=r.rand(); x=cx+(r.rand()-.5)*2*(16+wide*(1-k)**1.1); y=top+(cy-top)*(k**1.15)+r.randint(-7,8); P.append((abs(x-cx)*-.35-k*40+r.rand()*12,x,y,(26-15*k)*(.7+.5*r.rand())))
    for _,x,y,q in sorted(P): puff(o,x,y,q,ASH_,light,int(x))
def mountain(o,cx,top,base,w0,w1,seed=3):
    r=np.random.RandomState(seed); L=[(cx-w0,top)]; Rr=[(cx+w0,top)]
    for i in range(1,8): k=i/7.; L.append((cx-w0-(w1-w0)*k**1.22+r.randint(-3,4),top+(base-top)*k)); Rr.append((cx+w0+(w1-w0)*k**1.22+r.randint(-3,4),top+(base-top)*k))
    m=pm(W,HT,L+[(L[-1][0]-4,base+6),(Rr[-1][0]+4,base+6)]+Rr[::-1],False); Y,X=np.mgrid[0:HT,0:W]; nz=ndi.zoom(r.rand(24,40),(HT/24,W/40),order=1)[:HT,:W]; v=.30+.34*np.sin((X-cx)*.14/(1+np.clip(Y-top,0,200)/70.)+nz*5)*.6-(X-cx)/(w1*3.)+(nz-.5)*.4+.28*np.clip(1-(Y-top)/46.,0,1); o[m,:3]=ramp_at(R('1a1226','2a1a34','42283f','6a3844','a04a3e'),np.clip(v,0,1),bayer(HT,W),.8)[m]; o[m,3]=255; return m
def rivers(o,cx,top,base,seed=5,n=5,spread=88):
    r=np.random.RandomState(seed)
    for i in range(n):
        x=cx+(i-(n-1)/2)*7; p=[(x,top+2)]; dx=(i-(n-1)/2)*spread/n/5.
        for j in range(6): x+=dx+r.randint(-6,7); p.append((x,top+(base-top)*(j+1)/6.*(1 if i%2==0 else .8)))
        for w,c in((7,'8a2430'),(5,'e2491f'),(3,'ff9a34'),(1.4,'ffe9a0')): ink(o,lm(W,HT,p,w,w*.7),H(c))
def fountain(o,cx,top,seed=4):
    r=np.random.RandomState(seed)
    for c,w,h in(('8a2430',26,1.),('d9421f',20,.92),('ff7a26',14,.80),('ffb84a',9,.66),('fff0b8',4,.5)): ink(o,pm(W,HT,[(cx-w*.44,top+5),(cx-w*.34,top-18*h),(cx-w*.62,top-34*h),(cx-w*1.15,top-50*h),(cx-w*.52,top-47*h),(cx-w*.42,top-64*h),(cx-w*.05,top-54*h),(cx+w*.10,top-76*h),(cx+w*.40,top-52*h),(cx+w*1.05,top-58*h),(cx+w*.62,top-36*h),(cx+w*.36,top-20*h),(cx+w*.44,top+5)]),H(c))
    for i in range(34):
        a=math.radians(r.randint(200,341)); s=r.randint(30,118); x=cx+math.cos(a)*s*1.15; y=top-10+math.sin(a)*s+(s/11.)**2*.5; k=2 if s<70 else 1
        if y<2 or x<2 or x>W-4: continue
        ink(o,lm(W,HT,[(x,y),(x-math.cos(a)*7,y-math.sin(a)*7-1)],k*1.6,1),H('ff8a2a')); o[max(0,int(y)):int(y)+k,max(0,int(x)):int(x)+k]=(255,240,170,255)
def sea(o,hz,cx,cols=R('140f22','20183a','2c2246'),fire=1.,wide=60):
    r=np.random.RandomState(9)
    for y in range(hz,HT):
        k=(y-hz)/(HT-hz); v=.5+.5*np.sin(np.arange(W)*(.5-.34*k)+y*2.1+r.rand()*6); c=ramp_at(cols,np.clip(.25+k*.5+v*.25,0,1),bayer(HT,W)[y%4],.8); o[y,:,:3]=c; o[y,:,3]=255; w=(10+wide*k)*(.6+.8*r.rand()); m=(np.abs(np.arange(W)-cx-r.randint(-4,5))<w)&(np.sin(np.arange(W)*.55+y*3.3+r.rand()*3)>.1+.5*k); o[y,m,:3]=H('c8401e') if k<.5 else H('8a2a30'); m2=m&(np.abs(np.arange(W)-cx)<w*.4); o[y,m2,:3]=H('ff9a42') if k<.4 else H('d9582a')
def two(o): return np.repeat(np.repeat(o,2,0),2,1)
def eruption():
    o=sky(W,HT,R('0f0a1c','1c1230','35183a','6a2438','b0402f')); cx=166; cloud(o,cx,54,(cx,56),2,130,170,-8); mountain(o,cx,60,141,15,126); rivers(o,cx,60,140,5,5,120); fountain(o,cx,62); sea(o,139,cx)
    ink(o,pm(W,HT,[(0,139),(26,133),(60,137),(84,140),(0,141)],False),H('1a1226')); 
    r=np.random.RandomState(3)
    for _ in range(90): x,y=r.randint(W),r.randint(HT); o[y,x]=(255,176,80,255) if r.rand()<.4 else (150,60,50,255)
    return two(o)
def azback():
    """Azrael from behind. he keeps his whole wing on his own right side"""
    import azrael_kit as K; c=K.new(); f='/home/claude/v/azback.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    K.halo(c,K.X-10,K.Y-10,100,((-196,-72,0,0,-14),),hot='fff6da',mid='e6cf9c',dk='a08660'); [K.shard(c,K.X+a,K.Y+b,t,k,('a08660','fff0c8')) for a,b,t,k in((70,-100,30,1.1),(108,-44,-50,.9),(134,22,10,.8))]
    K.blade(c,(258,424),126,640); K.own(c,[(505,290),(560,300),(640,400),(640,460),(600,470),(560,460),(556,560),(530,560),(524,340)]); K.own(c,[(345,290),(372,300),(360,560),(325,640),(300,640),(318,440),(300,400),(262,420),(270,360),(306,300)]); K.pauldrons(c); K.cloak(c,'1d1a2c'); K.own(c,K.SKIRT)
    r=np.random.RandomState(4)                                              # the back of the robe: long folds from the shoulders to the ground
    K.P_(c,[(372,214),(514,214),(552,420),(590,640),(610,800),(300,800),(320,620),(344,420)],'221e33')
    for i in range(15): k=(i-7)/7.; K.feather(c,(444+k*58,226+abs(k)*16),k*13,560-abs(k)*70,20,[('2b2740','37314f','453d63','5a5080')[(i*3)%3],'2b2740','37314f','4a4270' if i%3 else '6b5f9a','6f86b4'],1 if k>=0 else 1,1,r,curl=-abs(k)*6)
    K.wing(c,(404,262),-1,K.BLUE,1.16,7,rag=2,gone=(2,9),spread=1.1); K.bones(c,(492,266),1,K.BLUE,1.12); K.L_(c,(410,250),(396,300),20,'3a3458'); K.L_(c,(486,250),(500,300),20,'3a3458')
    K.P_(c,[(K.X-36,K.Y-10),(K.X-30,K.Y-40),(K.X,K.Y-58),(K.X+30,K.Y-40),(K.X+36,K.Y-10),(K.X+34,K.Y+60),(K.X-34,K.Y+60)],'aab1cc'); K.hair_back(c,K.X,K.Y,K.SILV,300,2,0,21,50); K.P_(c,[(K.X-24,K.Y-34),(K.X-8,K.Y-54),(K.X+12,K.Y-52),(K.X-6,K.Y-40),(K.X-14,K.Y-22)],'e2e7f3'); K.P_(c,[(K.X-39,K.Y-14),(K.X+39,K.Y-14),(K.X+38,K.Y+8),(K.X-38,K.Y+8)],'2b2740'); K.L_(c,(K.X-37,K.Y-10),(K.X+36,K.Y-10),5,'4f486e'); K.P_(c,[(K.X-4,K.Y-16),(K.X+12,K.Y-14),(K.X+12,K.Y+10),(K.X-4,K.Y+10)],'151320'); [K.P_(c,[(K.X+4+a,K.Y+b) for a,b in q],'2b2740') for q in(((-4,4),(8,4),(26,60),(40,130),(14,70)),((0,4),(10,0),(50,40),(92,96),(40,56)))]
    o=K.finish(c,48)[:,::-1].copy(); pickle.dump(o,open(f,'wb')); return o
def shore(him=True):
    """the cliff of the Hollow Crossing: cold blue stone and mist"""
    o=sky(W,HT,R('0b1024','141a38','232a50','3c3a64','7a4460','c05a4a')); r=np.random.RandomState(6)
    for _ in range(70): x,y=r.randint(W),r.randint(80); o[y,x]=(*((190,200,230) if r.rand()<.4 else (96,104,150)),255)
    cx=78; cloud(o,cx,92,(cx,98),7,60,46,30); mountain(o,cx,96,119,4,44,5)
    for c,w,h in(('d9421f',7,1),('ff9a34',4.5,.8),('fff0b8',2,.6)): ink(o,pm(W,HT,[(cx-w*.5,98),(cx-w,98-26*h),(cx,98-38*h),(cx+w,98-24*h),(cx+w*.5,98)]),H(c))
    [ink(o,lm(W,HT,p,2.4,1),H('ff8a2a')) for p in([(cx-1,97),(cx-7,106),(cx-9,118)],[(cx+2,97),(cx+7,108),(cx+13,118)])]
    sea(o,118,cx,R('0e1430','18204a','28305e'),1.,34)
    M=R('10142a','1a2142','28325a','3c4c78','6c8cb0'); Y,X=np.mgrid[0:HT,0:W]; nz=ndi.zoom(r.rand(20,40),(HT/20,W/40),order=1)[:HT,:W]
    cl=pm(W,HT,[(320,126),(250,128),(196,132),(150,134),(134,142),(140,156),(118,170),(112,184),(320,184)],False); v=.52-(Y-126)/80.+(nz-.5)*.7; o[cl,:3]=ramp_at(M,np.clip(v,0,1),bayer(HT,W),.8)[cl]; top=cl&~np.roll(cl,2,0); o[top,:3]=M[4]; e=cl&~np.roll(cl,-2,1)&0 if False else (cl&~np.roll(cl,3,1)); o[e,:3]=H('b0604e')
    for x,h,k in((300,34,1),(286,22,0),(272,14,2)): ink(o,pm(W,HT,[(x-5,130),(x-5,130-h),(x-1,130-h-4),(x+4,130-h),(x+5,130)],False),M[2]); ink(o,pm(W,HT,[(x-5,130),(x-5,130-h),(x-3,130-h-2),(x-3,130)],False),H('c06a54') if k<2 else M[4])
    for i in range(5):                                                       # the ones who only walk
        x=158+i*8+(i%2)*3; y=165+(i*5)%9; ink(o,pm(W,HT,[(x-2,y),(x-2,y-6),(x,y-9),(x+2,y-6),(x+2,y)],False),H('5a7aa0')); o[y-7,x-1:x+1]=(170,220,240,255)
    for y0,a,sp in((150,.55,.03),(172,.7,.045)): m=(np.abs(Y-y0-5*np.sin(X*sp+y0))<4+3*np.sin(X*.05+y0))&(bayer(HT,W)<a)&(X>104); o[m,:3]=H('6c84a8')
    if not him: return two(o)
    b=two(o); a=azback(); a=a.copy(); al=a[...,3]>0; rim=al&~np.roll(al,2,1); a[rim,:3]=(a[rim,:3]*.4+np.array((255,140,80))*.6).astype(np.uint8); over(b,a,446-150,264-(290+835)//5); return b
def close(at_sea=False):
    """he turns his face to the light he cannot see. at_sea: the same face in the boat, at night, without tears (build_boat_film.py)"""
    o=sky(W,HT,R('0b1024','131836','202650','383460','6e3c5c','b04e4c'),.9,np.clip(np.mgrid[0:HT,0:W][1]/W*-.8+.95,0,1)); cx,cy=176,100; r=np.random.RandomState(5); at_sea or cloud(o,8,150,(-4,140),9,46,40,70)
    A=lambda p,c,sm=True:ink(o,pm(W,HT,[(cx+x,cy+y) for x,y in p],sm),H(c)); Lz=lambda p,w0,w1,c:ink(o,lm(W,HT,[(cx+x,cy+y) for x,y in p],w0,w1),H(c))
    # the broken wing and the whole one, far behind him
    for i in range(11): x=70+i*8; Lz([(60+i*3,34-i),(x+6,20+i*7),(x+16+i*2,110+i*4)],13,3,('1d1a2c','2f2a48','3a3458')[i%3]); Lz([(62+i*3,34-i),(x+4,20+i*7),(x+14+i*2,100+i*4)],3,1,'5a5086')
    for p in([(-52,60),(-96,24),(-150,60)],[(-150,60),(-172,120)],[(-96,24),(-128,110)]): Lz(p,7,4,'6f6a88'); Lz([(a-1,b-1) for a,b in p],3,2,'cfcbdc')
    # halo
    for a0,a1,dx,dy in((176,292,0,0),): 
        q=[(math.cos(math.radians(a))*68+dx,-16+math.sin(math.radians(a))*68+dy) for a in range(a0,a1,6)]; Lz(q,7,7,'a08660'); Lz(q,4.4,4.4,'e6cf9c'); Lz([(x*.985,y*.985) for x,y in q],1.6,1.6,'fff6da')
        for a in range(a0+8,a1,18): u=(math.cos(math.radians(a)),math.sin(math.radians(a))); Lz([(u[0]*68,-16+u[1]*68),(u[0]*78,-16+u[1]*78)],4,1,'e6cf9c')
    A([(-5,-90),(0,-112),(5,-90),(22,-84),(5,-79),(0,-58),(-5,-79),(-20,-84)],'e6cf9c',False); A([(-2,-90),(0,-108),(2,-90),(2,-80),(0,-64),(-2,-80)],'fff6da',False)
    for x,y,a in((42,-74,20),(66,-54,60),(80,-22,95)): c_,s_=math.cos(math.radians(a)),math.sin(math.radians(a)); T=lambda P:[(x+p*c_-q*s_,y+p*s_+q*c_) for p,q in P]; A(T([(-10,-3),(0,-6),(10,-3),(8,4),(-7,5)]),'a08660',False); A(T([(-9,-3),(0,-5),(8,-3),(0,0)]),'fff0c8',False)
    # hair behind, body, collar
    for i in range(17): k=(i-8)/8.; Lz([(k*34,-50+abs(k)*16),(k*50,10),(k*(58+4*(i%3)),70),(k*62+(i%3)*3,120)],15,8,('4a4a68','5f6284','7d82a4')[i%3])
    A([(-110,110),(-84,74),(-46,62),(-18,54),(18,54),(46,62),(86,76),(112,110)],'221e33',False); A([(-22,30),(20,30),(26,72),(-26,72)],'5f617f',False); A([(-22,30),(-2,30),(2,72),(-26,72)],'8f94b4',False); A([(-14,46),(20,40),(24,66),(-6,70)],'4a4c69',False)
    for sd in(-1,1):
        A([(sd*12,72),(sd*34,58),(sd*84,72),(sd*118,100),(sd*60,104)],'3a3450',False); A([(sd*14,72),(sd*36,58),(sd*88,74),(sd*120,96),(sd*86,80),(sd*38,64)],'a9a4b8',False); A([(sd*30,78),(sd*60,76),(sd*96,98),(sd*58,88)],'8d889e',False)
    A([(-14,74),(0,64),(14,74),(6,98),(-6,98)],'a9a4b8',False); A([(-8,76),(0,68),(2,96),(-3,96)],'d8d4e2',False); A([(-3,80),(3,80),(1,98),(-1,98)],'8fd8e0',False)
    # face: the light of the fire comes from the left, the cold from the right
    F=[(-31,-36),(-33,-10),(-31,8),(-26,22),(-15,36),(-5,43),(5,43),(15,36),(25,22),(30,8),(32,-10),(30,-36),(0,-52)]; A(F,'7f86a8'); fm=pm(W,HT,[(cx+x,cy+y) for x,y in F]); Y,X=np.mgrid[0:HT,0:W]; v=.62-(X-cx)/74.-np.clip((Y-cy-20)/60.,0,1)*.5+.10*np.cos((X-cx)*.09); o[fm,:3]=ramp_at(R('4b4d6c','6d7294','9aa1bf','c3c9de','edf0f8'),np.clip(v,0,1),bayer(HT,W),.7)[fm]
    A([(-30,6),(-20,10),(-14,24),(-20,28),(-27,20)],'aeb4cf'); A([(20,8),(29,4),(25,22),(15,34),(17,20)],'5a5e7e')
    A([(-3,-8),(3,-8),(7,14),(4,18),(-6,17),(-7,13)],'d8dcea'); A([(2,-8),(5,-8),(9,14),(6,18),(3,16)],'6d7294'); A([(-6,16),(-2,18),(4,19),(7,16),(3,21),(-4,20)],'5a5e7e')
    A([(-11,28),(-4,26),(0,27),(4,26),(11,28),(4,31),(-4,31)],'7a6c8a'); A([(-11,28),(0,29),(11,28),(0,30)],'3f3a58',False); A([(-6,33),(6,33),(3,35),(-3,35)],'9aa1bf')
    # the cloth
    A([(-36,-26),(0,-30),(36,-26),(37,-4),(20,0),(0,2),(-20,0),(-36,-4)],'221f34'); A([(-36,-26),(0,-30),(20,-28),(14,-20),(-10,-20),(-35,-17)],'453f62'); [Lz(p,1.4,.8,c) for p,c in(([(-34,-14),(-10,-17),(16,-16),(34,-18)],'151320'),([(-34,-9),(-8,-10),(18,-8),(35,-10)],'3a3554'),([(-30,-4),(0,-3),(30,-5)],'151320'),([(-33,-21),(-6,-24),(24,-22)],'5d5680'))]; Lz([(-35,-24),(-20,-27),(0,-28)],1.6,.8,'c0705c')
    for q in(([(34,-22),(62,-30),(92,-20),(130,-34),(100,-10),(66,-16),(36,-8)]),([(34,-12),(58,0),(84,30),(96,62),(74,40),(50,16),(34,0)])): A(q,'2b2740'); Lz([q[0],q[1],q[2]],2.4,1,'453f62')
    # tears of light
    for x,l,c in(() if at_sea else ((-15,34,1),(14,24,0))): Lz([(x,0),(x-1,10),(x-(3 if c else -2),l)],3.4,1.8,'4fb0c0'); Lz([(x,0),(x-1,10),(x-(3 if c else -2),l-2)],1.8,1.,'c8fcff'); A([(x-5,l+4),(x-2,l),(x+1,l+4),(x-2,l+8)] if c else [(x-1,l+3),(x+2,l-1),(x+5,l+3),(x+2,l+7)],'9df4f4')
    # hair in front, parted
    A([(-2,-60),(-26,-54),(-40,-36),(-44,-6),(-42,20),(-34,-10),(-31,-20),(-16,-33),(0,-37)],'aab1cc'); A([(-2,-60),(24,-55),(39,-38),(44,-8),(43,20),(35,-10),(31,-20),(17,-33),(0,-37)],'7d82a4'); A([(-6,-58),(-24,-52),(-37,-34),(-40,-10),(-34,-32),(-18,-46)],'e2e7f3'); A([(6,-57),(22,-51),(34,-36),(28,-38),(14,-48)],'aab1cc'); Lz([(-1,-60),(0,-38)],1.6,1,'3b3a55')
    for i in range(7): s=-1; Lz([(s*(36+i),-24+i*4),(s*(41+i*1.5),14),(s*(38+i*2.6),56),(s*(34+i*4),104)],6,2.4,('aab1cc','e2e7f3','c3c9de','8d93b4')[i%4]); Lz([(-s*(35+i),-24+i*4),(-s*(40+i*1.5),14),(-s*(38+i*2.6),56),(-s*(34+i*4),104)],6,2.4,('7d82a4','aab1cc','6a6e90','8d93b4')[i%4])
    Lz([(-45,-20),(-48,16),(-46,56)],1.8,1.2,'ff9a62'); Lz([(-56,30),(-60,70),(-62,96)],1.6,1,'e07a56'); Lz([(-104,82),(-60,64)],1.6,1,'ff9a62'); Lz([(-32,-2),(-31,8),(-26,22)],1.4,1,'ffc09a')
    for _ in range(34): x,y=r.randint(W),r.randint(HT); o[y,x]=(255,150,80,255)
    return two(o)
if __name__=='__main__':
    os.makedirs('/home/claude/v/film',exist_ok=True)
    for n,f in(('eruption',eruption),('shore',shore),('close',close)): q=f(); Image.fromarray(q[...,:3]).save(f'/home/claude/v/film/{n}.png')
    w=Image.new('RGB',(1280,1080)); [w.paste(Image.open(f'/home/claude/v/film/{n}.png').resize(s,0),p) for n,s,p in(('eruption',(640,360),(0,0)),('shore',(640,360),(640,0)),('close',(1280,720),(0,360)))]; w.save('/tmp/v2/film.png')
