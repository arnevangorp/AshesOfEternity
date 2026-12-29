"""The two films with the first star, made like the films of King Gorath: painted scenes in layers that move at their own speed (Film), big front views, you small in the picture, his name when he roars.
Vorath himself is painted in vorath_paint.py; times, words and places of the layers in star_shots.py. python3 build_star_film.py [gif | show]"""
import sys; ARG=sys.argv[1:]; sys.argv=sys.argv[:1]
from vorath_paint import *; import build_films as BF; from star_shots import STAR
LAY={}
def save(n,o,fr=1): LAY['fs'+n]=(o,fr)
EDGE=HAR[3]; NGT=C('05030f','0c0a22','191440','2e2468','4c3c94'); RAY=C('07040f','170a34','35147c','6a2cc4','b060ff','f0c8ff'); RAY2=C('100420','3a1060','7a1f98','c048c8','ff8ae0','ffe0ff')
def star4(o,x,y,r,k=0.,c=None):
    """the first light: a star with four long points and small ones between them"""
    h,w=o.shape[:2]; Y,X=np.mgrid[0:h,0:w]; X=X+.5-x; Y=Y+.5-y; c=c or [VIO[2],VIO[3],VIO[4],H('fff4ea'),H('ffffff')]
    for i,a in enumerate((1.,.80,.60,.40,.22)):
        u,v=np.abs(X),np.abs(Y); s=(u/(r*a*(1.6+.12*math.sin(k))))**.50+(v/(r*a*(1.6+.12*math.cos(k))))**.50; g=(np.abs(X+Y)/1.414/(r*a*.8))**.50+(np.abs(X-Y)/1.414/(r*a*.8))**.50; ink(o,(s<1)|(g<1),c[i])
def dark(o,f,add='0a0620',k=.5): m=o[...,3]>0; o[m,:3]=np.clip(o[m,:3]*f+H(add)*k,0,255); return o
def stone(s,seed,c=None): r=rnd(seed); q=cv(int(s*3),int(s*3)); form(q,pm(q.shape[1],q.shape[0],[(s*1.5+math.cos(t)*s*r.uniform(.8,1.3),s*1.5+math.sin(t)*s*r.uniform(.6,1.1)) for t in np.arange(0,6.2,.9)],False),c or PLT,s*.6,(.2,-.9),1.7,.55,.2,seed); return rim(q,VIO[4],0,1,.6)
# ================================================================== A  you touch the star
def a1():
    """you walk to a light, between pillars that hang in the night"""
    w,h=400,190; o=glass(w,h,112,3); Y,X=np.mgrid[0:h,0:w]; r=rays(w,h,200,52,NGT,18,.2,'8a5ce0',.36); m=Y<112; q=np.clip(1-np.hypot((X-200)/150.,(Y-52)/80.),0,1); z=m&(bayer(h,w)<q*1.5); o[z,:3]=np.maximum(o[z,:3],r[z,:3])
    m=(Y>=113)&(np.abs(X-200)<(Y-112)*.34+3); o[m&(bayer(h,w)<.62),:3]=VIO[3]; m=(Y>=113)&(np.abs(X-200)<(Y-112)*.16+1); o[m&(bayer(h,w)<.7),:3]=VIO[4]; save('a_far',o)
    f=[]
    for k in range(6): q=cv(130,130); star4(q,65,65,30,k*1.047); f.append(q)
    save('a_star',frames(f),6); save('a_glow',light(300,200,150,100,140,(120,70,220),96,1.5,7))
    for i,(hh_,ww) in enumerate(((150,30),(230,56),(330,92))):
        c=column(hh_,ww,-1,C('0a0820','1a1644','342c78','5c50a8','9484d4','d4c8f8'),False); r=rnd(i+3); top=(noise1(ww,i+4,((9,1),(4,.6)))*9+hh_*.80).astype(int)
        Yc=np.mgrid[0:hh_,0:ww][0]; c[Yc>top[None]]=0; e=(c[...,3]>0)&(np.roll(c[...,3],-1,0)==0); c[e]=(*VIO[3].astype(int),255); c[...,:3]=np.clip(c[...,:3]*(.9-.30*i),0,255).astype(np.uint8); save(f'a_r{i}',c); save(f'a_l{i}',c[:,::-1].copy())
    save('a_you',frames([hero(k,.62,.62,H('c8b4ff')) for k in range(6)]),6)
def claw(q):
    """his hand from below; q 0 open .. 1 shut"""
    w,h=340,210; o=cv(w,h); L=(-.2,-.9); e=lambda a,b:(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q)
    F_=[((116,132),(88,92),(80,52),(92,16),(98,84),(106,42),(150,40)),((146,120),(130,72),(128,34),(140,-6),(134,66),(140,26),(170,34)),((180,118),(192,70),(198,32),(190,-8),(190,66),(188,24),(166,40)),((212,126),(234,84),(244,46),(236,12),(226,80),(224,40),(184,50))]
    form(o,pm(w,h,[(128,176),(118,214),(222,214),(208,176),(168,166)]),PLT,24,L,1.6,.46,.12,3)
    for i in(0,3,1,2):
        b,k0,j0,t0,k1,j1,t1=F_[i]; kn,jo,ti=e(k0,k1),e(j0,j1),e(t0,t1); form(o,lm(w,h,[b,kn,jo,(jo[0]*.6+ti[0]*.4,jo[1]*.6+ti[1]*.4)],19,7,False),PLT,8,L,1.7,.36,.08,i)
        for a,c_,w0,w1 in((b,kn,25,19),(kn,jo,20,14)): d=[a[0]+(c_[0]-a[0])*.14,a[1]+(c_[1]-a[1])*.14],[a[0]+(c_[0]-a[0])*.84,a[1]+(c_[1]-a[1])*.84]; form(o,lm(w,h,d,w0,w1,False),BNE,8,L,1.9,.50,.10,8+i); ink(o,lm(w,h,[(d[0][0]+3,d[0][1]),(d[1][0]+2,d[1][1])],1.1,.6,False),BNE[1])
        form(o,em(w,h,kn[0],kn[1],10,8.5),BNE,6,L,1.8,.64,.06,3); form(o,em(w,h,jo[0],jo[1],7.5,6.5),BNE,5,L,1.8,.64,.06,3); a=math.atan2(ti[1]-jo[1],ti[0]-jo[0]); n=(-math.sin(a),math.cos(a)); form(o,pm(w,h,[(jo[0]+n[0]*6.5,jo[1]+n[1]*6.5),((jo[0]*.45+ti[0]*.55)+n[0]*6,(jo[1]*.45+ti[1]*.55)+n[1]*6),ti,((jo[0]*.5+ti[0]*.5)-n[0]*5,(jo[1]*.5+ti[1]*.5)-n[1]*5),(jo[0]-n[0]*6.5,jo[1]-n[1]*6.5)]),BNE[1:],5,L,1.8,.60,.05,4)
    form(o,pm(w,h,[(104,128),(130,112),(168,106),(206,112),(232,126),(228,160),(206,186),(132,186),(108,162)]),BNE,30,L,1.8,.46,.14,5); [ink(o,lm(w,h,p,2.2,1.),BNE[1]) for p in([(132,120),(138,150),(146,178)],[(166,112),(168,146),(168,180)],[(202,118),(198,150),(190,178)])]; form(o,em(w,h,168,146,13,13),VIO[1:],9,L,1.7,.58,.05,6); ink(o,em(w,h,168,146,17,17)&~em(w,h,168,146,13.5,13.5),TRM[2]); ink(o,em(w,h,167,143,4,4),VIO[5])
    th=[(108,160),e((66,140),(84,130)),e((44,104),(100,92)),e((52,66),(138,66))]; form(o,lm(w,h,th[:3],26,17,False),PLT,9,L,1.7,.4,.1,7); form(o,lm(w,h,[(98,154),th[1]],26,20,False),BNE,9,L,1.9,.52,.1,8); form(o,em(w,h,*th[1],11,9),BNE,6,L,1.8,.64,.06,3); form(o,lm(w,h,th[1:3],18,13,False),BNE,8,L,1.9,.52,.1,9); form(o,lm(w,h,th[2:],15,2,False),BNE[1:],6,L,1.8,.60,.05,4)
    form(o,pm(w,h,[(112,184),(228,184),(238,200),(232,214),(108,214),(102,200)]),TRM,8,L,1.7,.55,.1,9); rim(o,VIO[4],0,1,.85); rim(o,VIO[3],1,0,.5); rim(o,VIO[3],-1,0,.5); return o
def a2():
    o=rays(400,190,196,82,NGT,20,.25,'8a5ce0',.40); stars(o,120,4,[HAR[3],HAR[4],VIO[4]],188); save('b_back',o); save('b_hand',frames([claw(ease(k/8.)) for k in range(9)]),9); f=[]
    for k in range(6): q=cv(170,170); star4(q,85,85,44,k*1.047); f.append(q)
    save('b_star',frames(f),6); save('b_glow',light(340,260,170,130,165,(150,90,255),128,1.5,7)); f=[]
    for k in range(4):
        q=light(400,190,200,86,230,(230,190,255),None,.9,6); Y,X=grid(q); an=np.arctan2(Y-86,X-200); m=(np.sin(an*13+k*1.571)*.6+np.sin(an*7-k*1.571)*.5)-.55; q[(m*2.2+.15)<bayer(190,400)]=0; q[...,:3]=(q[...,:3]*.62).astype(np.uint8); f.append(q)
    save('b_rays',frames(f),4); q=cv(400,190); Y,X=grid(q); d=np.hypot(X-200,Y-86); f=[]
    for k in range(7): r=4+(k/6.)**1.7*250; q=cv(400,190); ink(q,d<r+4,VIO[5]); ink(q,d<r+1,VIO[3]); ink(q,d<r-1,C('03020a')[0]); f.append(q)
    save('b_dark',frames(f),7)
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def a3():
    """a mask comes out of the dark, and then its eyes open"""
    fr=[]
    for i,(e,b,m) in enumerate(((0,.10,0),(0,.20,0),(0,.30,0),(.3,.36,0),(.7,.50,0),(1.,.66,0),(1.,.80,.06),(1.,.86,.14))):
        k=K_(330,250,165,88,1.75); body(k); hair(k,.2); head(k,e,m,False,(-.3,-.9),e); o=k.o; a=o[...,3]>0; Y,X=grid(o); f=np.clip(b*1.3-np.hypot((X-165)/150.,(Y-92)/120.)*.55,.05,1.); f=np.floor(f*8+bayer(*f.shape))/8.; keep=(o[...,2]>225)&(o[...,0].astype(int)<o[...,2]-18)&(o[...,1].astype(int)<o[...,0])&(np.abs(Y-76)<34)&(np.abs(X-165)<60)&(e>0); f=np.where(keep,1.,f); o[...,:3]=np.where(keep[...,None],o[...,:3],np.clip(o[...,:3]*f[...,None]*(.90,.84,1.06),0,255)); o[~a]=0; fr.append(o)
    save('c_face',frames(fr),8); save('c_back',sky(400,170,C('03020a','080616','100a26','1c1040'),.8,np.clip(np.mgrid[0:170,0:400][0]/190.,0,1))); save('c_glow',light(330,130,165,65,130,(110,40,200),56,1.5))
def a4():
    """he rises before a black sun, and you are very small"""
    w,h=400,190; Y,X=np.mgrid[0:h,0:w]; o=rays(w,h,200,70,RAY,18,.26,'c890ff',.36); d=np.hypot(X-200,Y-70); an=np.arctan2(Y-70,X-200); c=74+5*np.sin(an*9)+3*np.sin(an*23+1)
    for r,cc in((c+9,VIO[2]),(c+4,VIO[3]),(c-1,VIO[4]),(70,VIO[5]),(66,C('04020c')[0])): o[d<r,:3]=(cc if np.ndim(r)==0 else cc)
    save('d_back',o); f=[]
    for p in range(6):
        k=K_(330,460,165,140,1.12); hair(k,p/6.,wind=.15); body(k,False,(0,-1)); head(k,1.,0,False,(0,-1)); o=k.o; a=o[...,3]>0; Yk,Xk=grid(o); eye=(o[...,2]>220)&(o[...,0].astype(int)<o[...,2]-14)&(o[...,1].astype(int)<o[...,0])&(np.abs(Yk-132)<30)&(np.abs(Xk-165)<38); o[...,:3]=np.where(eye[...,None],o[...,:3],np.clip(o[...,:3]*(.24,.17,.38)+np.array(H('140a34'))*.6,0,255)); o[~a]=0; rim(o,H('b45cff'),1,1,.95); rim(o,H('b45cff'),-1,0,.95); rim(o,H('f0d0ff'),0,1,.85); f.append(o)
    save('d_him',frames(f),6); save('d_you',frames([hero(k,.72,.72,H('d8a8ff')) for k in range(6)]),6); f=cv(400,60); f[14:,...,:3]=C('05030f')[0]; f[14:,...,3]=255; f[14:15,:,:3]=VIO[4]; f[17:18,:,:3]=VIO[1]; r=rnd(4); [f.__setitem__((slice(16+int(y),17+int(y)),slice(x,x+r.randint(2,14)),slice(0,3)),VIO[2]) for x,y in zip(r.randint(0,390,60),r.rand(60)*40)]; save('d_floor',f)
    for i,s in enumerate((13,9,6)): save(f'd_stone{i}',stone(s,i+7))
def a5():
    """the sword comes down and the floor of the night breaks"""
    w,h=420,190
    def cracked(o):
        r=rnd(8); fl=np.mgrid[0:h,0:w][0]>=62; ends=[]
        for i in range(15):
            a=i*.419+r.uniform(-.2,.2); x,y=210,140; P=[(x,y)]
            for j in range(8): a+=r.uniform(-.55,.55); x+=math.cos(a)*24; y+=math.sin(a)*9.5; P.append((x,y))
            for ww,c in((7,VIO[1]),(4.4,VIO[3]),(2.,VIO[5])): ink(o,lm(w,h,P,ww,ww*.3,False)&fl,c)
        for rx,ry in((60,15),(112,29)): m=np.abs(np.hypot((np.mgrid[0:h,0:w][1]-210)/rx,(np.mgrid[0:h,0:w][0]-141)/ry)-1)<.035; ink(o,m&fl&(bayer(h,w)<.8),VIO[4])
        ink(o,em(w,h,210,141,34,9),VIO[4]); ink(o,em(w,h,210,141,29,7),C('04020a')[0]); return o
    save('e_floor',glass(w,h,62,9)); save('e_crack',cracked(glass(w,h,62,9))); f=[]
    for k in range(6): o=sword(150,330,k/6.); f.append(o)
    save('e_sword',frames(f),6); f=[]
    for k in range(6):
        o=cv(420,120); Y,X=grid(o); q=(k+1)/6.; r=rnd(3)
        for i in range(46): a=r.uniform(-1,1); x=210+a*(40+190*q); y=98-r.rand()*80*q*(1-abs(a)*.5); s=r.uniform(3,9)*(1.15-q*.75); ink(o,pm(420,120,[(x-s,y),(x-s*.2,y-s*1.5),(x+s,y-s*.3),(x+s*.2,y+s)],False),VIO[3+i%3] if i%3 else BNE[4])
        f.append(o)
    save('e_dust',frames(f),6); save('e_glow',light(420,190,210,140,190,(170,90,255),70,1.4,6)); [save(f'e_shard{i}',shard(s,i)) for i,s in enumerate((16,11,7))]
def shard(s,i): r=rnd(i+30); w=int(s*3); o=cv(w,w); P=[(s*1.5+math.cos(t)*s*r.uniform(.6,1.4),s*1.5+math.sin(t)*s*r.uniform(.6,1.4)) for t in(0,1.4,2.9,4.6)]; form(o,pm(w,w,P,False),VIO[1:],s*.5,(-.5,-.8),1.7,.5,.3,i); return rim(o,VIO[5],1,1,.8)
def him(tag,sky,back,m_,edge,cy=66,sc=.84):
    """the picture with his name: light, cloak, ring, mane, plates and mask, each in its own layer"""
    save(tag+'_back',back); f=[]
    for p in range(8): k=K_(330,250,165,cy,sc); halo_ring(k,p/8.*math.pi*2/3,sky); f.append(rim(k.o,edge,1,1,.6))
    save(tag+'_ring',frames(f),8)
    for n,sg in(('l',-1),('r',1)): save(tag+'_cape'+n,frames([rim(cape(p/6.,sg,sky,170,230),edge,0,1,.8) for p in range(6)]),6)
    f=[]
    for p in range(10): k=K_(330,250,165,cy,sc); hair(k,p/10.,sky,.25); f.append(rim(k.o,edge,0,1,.5))
    save(tag+'_hair',frames(f),10); k=K_(330,250,165,cy,sc); body(k,sky,(.1,-.9)); rim(k.o,edge,1,0,.9); rim(k.o,edge,-1,0,.9); save(tag+'_body',k.o); f=[]
    for m in m_: k=K_(330,290,165,cy,sc); head(k,1.,m,sky,(.05,-.9)); rim(k.o,edge,1,0,.8); rim(k.o,edge,-1,0,.8); f.append(k.o)
    save(tag+'_head',frames(f),len(m_))
def a6(): him('f',False,rays(420,190,210,90,RAY),(0.,.35,.8,1.05,1.,1.08),H('c890ff'))
# ================================================================== B  he breaks
def kneels(p):
    """on one knee behind his sword, seen from the side"""
    Z=.70; w,h=int(330*Z),int(240*Z); o=cv(w,h); L=(.6,-.7); G=globals(); q_=lambda p_:[(x*Z,y*Z) for x,y in p_]; P=lambda p_,*a:pm(w,h,q_(p_),*a); LN=lambda p_,a,b=None:lm(w,h,q_(p_),a*Z,None if b is None else b*Z); E=lambda x,y,a,b:em(w,h,x*Z,y*Z,a*Z,b*Z); f=lambda m,c,R,*a:form(o,m,c,R*Z,L,*a); a=p*2*math.pi
    f(P([(98,60),(62,92),(36+math.sin(a)*4,150),(12+math.sin(a+1)*7,196),(4+math.sin(a+2)*9,218),(40,206),(52,220),(76,206),(98,218),(122,150)]),CLK,30,1.3,.46,.4,2); [ink(o,LN([(88,90),(60+i*14,150),(34+i*22+math.sin(a+i)*4,206)],2.4),CLK[1]) for i in range(3)]
    f(P([(92,150),(70,186),(60,216),(142,216),(150,176)]),PLT,24,1.6,.44,.1,3); f(P([(128,140),(188,132),(212,150),(206,176),(150,182),(120,170)]),PLT,22,1.7,.52,.1,4); f(P([(186,140),(216,146),(214,196),(226,216),(182,216),(184,176)]),PLT,16,1.7,.52,.1,5); f(E(204,148,17,15),BNE,12,1.8,.6,.1,6); [ink(o,LN(q,4),TRM[2]) for q in([(184,184),(216,184)],[(182,213),(228,213)])]
    f(P([(84,72),(104,46),(150,50),(166,84),(160,140),(136,170),(96,164),(80,120)]),PLT,36,1.7,.46,.12,7); [ink(o,LN([(104,y),(136,y+8),(162,y)],2.4),PLT[0]) for y in(112,134)]
    f(P([(176,38),(150,34),(122,48),(92,84),(66,128),(58+math.sin(a+2)*5,164),(84,152),(108,128),(140,104),(164,96)]),HAR[:4],16,1.5,.46,.25,31)
    for u,q in enumerate(([(170,40),(138,42),(104,70),(76,112),(56+math.sin(a+1)*5,158)],[(166,54),(136,58),(110,88),(88,126),(70+math.sin(a+1.6)*5,166)],[(166,70),(142,76),(120,104),(104,132),(90+math.sin(a+2.2)*5,168)])): f(LN(q,20-3*u,2),HAR[1:],9,1.7,.64-.07*u,.1,30+u); ink(o,LN([(x+1,y-4) for x,y in q[:4]],1.6),HAR[5]); ink(o,LN([(x+3,y+5) for x,y in q[:4]],1.4),HAR[1])
    for x,y in((160,30),(174,22),(188,24)): f(P([(x-4,y+18),(x-2,y-8),(x+5,y+16)],False),BNE[1:],4,1.6,.55)
    f(P([(152,48),(166,36),(188,36),(202,50),(204,66),(200,80),(206,92),(196,106),(178,100),(162,84)]),BNE,18,1.8,.52,.12,8); ink(o,P([(182,60),(196,58),(201,64),(194,70),(184,68)]),VIO[0]); ink(o,P([(187,62),(196,61),(198,65),(190,67)]),VIO[3]); ink(o,E(194,64,2,1.6),VIO[5]); ink(o,P([(178,80),(201,78),(203,88),(194,98),(182,94)],False),PLT[0]); [ink(o,P([(x,79),(x+5,79),(x+3,88)],False),BNE[4]) for x in(181,187,193)]; [ink(o,P([(x,96),(x+5,97),(x+2,88)],False),BNE[4]) for x in(184,190,196)]
    s=sword(110,330,p); s=cv2.resize(s,(int(110*Z*.66),int(330*Z*.66)),interpolation=cv2.INTER_AREA); s[...,3]=np.where(s[...,3]>120,255,0); y0=int(74*Z); s=s[:int(219*Z)-y0]; over(o,s,int(209*Z),y0); ink(o,E(245,218,26,4),VIO[3]); ink(o,E(245,218,17,2.4),VIO[5])
    for i,(x,y,a_,b_) in enumerate(((104,118,34,18),(108,98,38,20),(114,76,40,24))): f(E(x,y,a_,b_),PLT,16,1.8,.54+i*.03,.1,9+i); m=E(x,y,a_,b_)&~E(x-1,y-4,a_,b_); o[m]=(*TRM[2].astype(int),255)
    for q in([(98,58),(92,28),(78,6),(108,24),(118,54)],[(118,52),(122,28),(118,8),(134,30),(136,54)]): f(P(q),BNE[1:],7,1.5,.55)
    f(P([(104,120),(142,112),(196,98),(238,92),(242,106),(198,118),(146,140),(104,146)]),PLT,14,1.7,.54,.1,14); f(P([(160,106),(204,94),(230,92),(232,108),(204,116),(166,124)]),BNE,10,1.8,.5,.1,15); f(E(245,100,13,11),PLT,8,1.8,.5,.1,16); rim(o,VIO[4],-1,0,.7); rim(o,VIO[4],0,1,.5); return o
def b1():
    o=glass(420,190,128,14); Y,X=np.mgrid[0:190,0:420]; r=(np.abs((X-300)+(Y-20)*.8)<34)&(Y<150)&(bayer(190,420)<.26); o[r,:3]=lerp(o[r,:3],VIO[3],.4); save('g_back',o); save('g_him',frames([kneels(p/6.) for p in range(6)]),6); save('g_you',frames([hero(k,.8,.35,H('d8b4ff')) for k in range(6)]),6)
def b2():
    k=K_(360,300,180,132,2.5); hair(k,.4); head(k,1.,.05,False,(-.3,-.9)); o=k.o; o[...,:3]=(o[...,:3]*(.62,.56,.72)).astype(np.uint8); save('h_face',o); m=o[...,3]>0
    for i,(n,L_) in enumerate(((5,26),(9,44),(14,70))): z=K_(360,300,180,132,2.5); z.o[...]=o; z.o[...,3]=255; bolts(z,40+i,n,L_,(4,-6),m,VIO,1.0+i*.35); ch=np.abs(z.o[...,:3].astype(int)-o[...,:3]).sum(2)>0; q=cv(360,300); q[ch&m]=z.o[ch&m]; save(f'h_crack{i}',q)
    save('h_glow',light(360,300,190,117,130,(160,80,255),110,1.5,7)); save('h_core',light(360,300,190,117,44,(255,230,255),40,1.1,5))
PIECE=[]
def b3():
    save('i_back',rays(420,190,210,100,RAY2,22,.3,'ffd0ff',.45)); k=K_(360,330,180,92,1.6); hair(k,.2,True,.3); body(k,True,(0,-1)); head(k,1.,.9,True,(0,-.9)); rim(k.o,RAY2[4],1,0,.9); rim(k.o,RAY2[4],-1,0,.9); save('i_him',k.o); save('i_glow',light(420,190,210,105,150,(150,50,150),110,1.2,6))
    z=K_(360,330,180,92,1.6); body(z,False,(-.3,-.9)); head(z,0,.0,False,(-.3,-.9)); a=z.o; Y,X=grid(a); A=a[...,3]>0; pts=[(-22,-18),(20,-20),(0,6),(-26,14),(26,14),(-14,46),(16,46),(0,72),(-84,70),(84,70),(-90,120),(90,120),(-30,100),(30,100)]; D=np.stack([np.hypot(X-180-px*1.6,Y-92-py*1.6)+(fbm(330,360,14,i)-.5)*18 for i,(px,py) in enumerate(pts)]); w_=D.argmin(0)
    for i in range(len(pts)):
        m=A&(w_==i)
        if m.sum()<40: continue
        ys,xs=np.where(m); q=cv(xs.max()-xs.min()+1,ys.max()-ys.min()+1); q[ys-ys.min(),xs-xs.min()]=a[ys,xs]; rim(q,VIO[4],1,1,.8); save(f'i_p{i}',q); PIECE.append((f'fsi_p{i}',int(xs.min()),int(ys.min()),pts[i]))
def b4():
    him('j',True,rays(420,190,210,90,RAY2,24,.3,'ffd8ff',.45),(1.,1.12,1.04,1.15),H('ffc0ff')); f=[]
    for q in range(6):
        o=cv(420,150); Y,X=grid(o); t=q*1.047
        for c,hh in zip((C('2a0a5c')[0],C('4a1a9c')[0],C('8a3ce0')[0],C('e070e8')[0]),(130,98,66,36)): tg=lambda f_,p_:1-np.abs(np.sin(X*f_+p_))**.55; i=hh*.02; n=tg(.052,t*.5+i*.7)*34+tg(.11,-t*.5+i*1.9)*20+tg(.031,i*1.3)*22; ink(o,Y>150-hh*.62-n+18,c)
        f.append(o)
    save('j_sea',frames(f),6)
def make(): [g() for g in(a1,a2,a3,a4,a5,a6,b1,b2,b3,b4)]; pieces()
def pieces():
    s=STAR['star_breaks']['shots'][2]; at=(-20,-22); s['layers'][2:2]=[[n,('V',at[0]+x,at[1]+y),('V',at[0]+x,at[1]+y),{'go':1.5,'fly':('V',p[0]*1.5+(9 if i%2 else -9),-90-(i*37%60))}] for i,(n,x,y,p) in enumerate(PIECE)] if not any(l[0].startswith('fsi_p') for l in s['layers']) else []
def picture(s,t):
    """a still with the loops of Film (step, bob, beat, fade)"""
    B={**s,'layers':[]}
    for l in s['layers']:
        o=dict(l[3]) if len(l)>3 else {}
        if 'beat' in o and o.get('add'): b=.72+.28*math.sin(t*o['beat'][0]*6.283); LAY[l[0]+'~']=((LAY0[l[0]][0]*np.array([b,b,b,1.])).astype(np.uint8),LAY0[l[0]][1]); B['layers'].append([l[0]+'~',l[1],l[2],o])
        else: B['layers'].append(l)
    return BF.still(B,t)
if __name__=='__main__':
    make(); LAY0=dict(LAY); BF.LAY=LAY
    if 'show' in ARG:
        I=[]
        for f in STAR.values():
            for s in f['shots']: I+=[picture(s,s['time']*k) for k in(.25,.55,.88)]
        o=np.zeros((len(I)//3*140,3*322,3),np.uint8); [o.__setitem__((slice(i//3*140,i//3*140+138),slice(i%3*322,i%3*322+320)),a) for i,a in enumerate(I)]; Image.fromarray(o).resize((o.shape[1]*3//2,o.shape[0]*3//2),0).save('/tmp/k4/film.png'); sys.exit()
    import os; [Image.fromarray(o).save(f'{OUT}/{n}.png') for n,(o,_) in LAY0.items()]; BF.write(); print(len(LAY0),'pictures, films.gd written')
    if 'gif' in ARG: import star_gif; star_gif.make(STAR,picture)
