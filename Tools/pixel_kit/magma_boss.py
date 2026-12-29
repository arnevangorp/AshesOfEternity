"""The Magma Knight as the boss of volcano level 2. The armour is the owner's own drawing (ash_parts/magma_knight_74.npz), the burning horns, the glowing blade and the
orange cape come from his picture of the arena (ConceptArt/Volcano_level4.png). Seen from the front; painted large, S big pixels become one."""
from sylval import *
import sylval as SY, build_ashfoes as BF
W3,H3,G3=1500,1180,1040; S3=5; Kz=1.27                                                      # Kz: his drawing is 592 high
C2=lambda p,piv,t=(1.,1.,1.):cut(KN_,p,piv,t)
PT.update({'m_'+k:v for k,v in dict(
 head=C2([(300,40),(326,46),(376,46),(392,60),(384,122),(352,130),(326,122),(306,100)],(348,122),(1.14,1.02,.98)),
 torso=C2([(262,150),(300,122),(404,122),(440,150),(436,212),(414,268),(440,300),(262,306),(278,268),(286,210)],(356,130),(1.10,1.,.98)),
 paul=C2([(188,112),(240,86),(300,118),(334,146),(316,166),(262,166),(196,170)],(300,140),(1.18,1.02,.96)),paul2=C2([(400,140),(426,104),(446,98),(482,140),(484,214),(458,200),(432,170),(410,160)],(424,140),(1.18,1.02,.96)),
 up1=C2([(236,176),(290,166),(296,214),(268,256),(222,240)],(272,178)),fo1=C2([(188,240),(232,230),(262,246),(258,300),(250,318),(250,362),(222,378),(196,362),(194,318)],(236,246),(1.08,1.,.98)),
 up2=C2([(404,170),(446,180),(464,236),(440,258),(412,226)],(424,180)),fo2=C2([(430,250),(462,228),(490,252),(502,318),(508,352),(488,378),(462,366),(466,318),(446,296)],(456,250),(1.08,1.,.98)),
 belt=C2([(262,256),(440,256),(452,330),(440,392),(416,396),(414,280),(356,282),(350,400),(310,398),(250,400),(262,330)],(356,262),(1.06,1.,1.)),loin=C2([(354,280),(414,280),(416,440),(388,478),(358,460)],(385,284),(1.16,.92,.86)),
 cape=C2([(150,150),(250,160),(262,176),(244,236),(205,250),(176,300),(150,420),(95,440),(30,545),(0,540),(0,330),(30,320),(130,290),(90,290),(110,200)],(240,170),(1.62,.90,.62)),cape2=C2([(110,380),(176,300),(204,300),(224,450),(222,490),(186,540),(100,566),(80,510)],(196,316),(1.40,.82,.60)),
 thigh=C2([(262,380),(350,380),(346,432),(318,446),(262,446)],(306,384)),shin1=C2([(236,404),(290,384),(326,414),(318,470),(290,520),(292,592),(196,592),(208,556),(238,510),(252,470)],(284,424),(1.06,1.,1.)),
 thigh2=C2([(384,392),(444,392),(452,440),(416,446),(386,440)],(416,396)),shin2=C2([(414,424),(448,392),(478,410),(486,470),(476,520),(520,560),(520,592),(396,592),(400,556),(422,520),(428,470)],(448,424),(1.06,1.,1.))).items()})
ORA=('6a1e26','a83226','d9502a','f07a34','ffb25a')
def horns(c,h,r=0.,ph=0.,big=1.):
    """two horns of fire"""
    for sd in(-1,1):
        for k,col in((1.,'d8501e'),(.74,'ff9430'),(.44,'ffd968'),(.2,'fff4c0')):
            w=[math.sin(ph+i*1.4+sd)*3*(i/3.) for i in range(4)]; P=[(sd*30,-66),(sd*(52+w[1]),-84),(sd*(60+w[2]),-116*big),(sd*(48+w[3]),-150*big)]; L_=[];R_=[]
            for i,(x,y) in enumerate(P): t=(13,14,10,1)[i]*k; L_.append((x-t,y+(2 if i==0 else 0))); R_.append((x+t,y+(6 if i==0 else 0)))
            pg(c,[h+_rot(p,r) for p in F_curve(L_)+F_curve(R_)[::-1]],hx(col))
def F_curve(p): return [tuple(q) for q in FK_.curve(p,False,5)]
import film_kit as FK_
from sylval import _rot
FIREW=('1a1222','33202e','6a2a30','c8401e','ff8a2a','ffd968'); FIREB=('2a1a28','6a4450')
def fwings(c,neck,o=1.,ph=0.,tilt=0.):
    """wings of black stone and fire, made of what was his cape. o: 0 = folded, 1 = wide open; ph moves the fire in them"""
    import azrael_kit as K; q=np.array((K.OX,K.OY),float); k=int(ph*3)%3; F1=(FIREW,('1a1222','33202e','7a2e30','d9501f','ff9a34','ffe08a'),('1a1222','2e1c2c','5e262e','b83a20','ff7a26','ffc650'))[k]
    for sd in(-1,1): K.wing(c,neck-q+(sd*34,40),sd,F1,.62+.44*o,21+sd,spread=.35+1.05*o,low=.74+.12*o,span=.55+.50*o,lift=26*o+tilt,rag=1,gone=(4,) if sd<0 else (2,11),cov=('1a1222','33202e','5e262e','a8361e'),bone=FIREB)
    r=rnd_(int(ph*7)+3)
    for sd in(-1,1):                                                         # little flames along the upper edge
        w=neck+np.array((sd*(34+168*(.55+.5*o)*(.62+.44*o)),40-(168+26*o)*(.62+.44*o))); e=neck+np.array((sd*(34+262*(.55+.5*o)*(.62+.44*o)),40-(96+26*o)*(.62+.44*o))); s_=neck+np.array((sd*70,50))
        for a,b in((s_,w),(w,e)):
            for t in np.arange(.1,1.01,.16):
                p=a+(b-a)*t; h=(26+r.rand()*40)*(.4+.6*o)
                for kk,col in((1.,'c8401e'),(.66,'ff7a26'),(.34,'ffd968')): b_=11*kk; pg(c,[p+(-b_,4),p+(-b_*.9,-h*kk*.4),p+(r.randint(-6,7),-h*kk),p+(b_*.8,-h*kk*.45),p+(b_,4)],hx(col))
def bigblade(c,g,ang,L=470,ph=0.,hot=1.,sq=1.,flame=0.):
    """his sword: one broad straight blade that glows from the inside"""
    a=math.radians(ang); u=np.array([math.cos(a),math.sin(a)*sq]); n=np.array([-math.sin(a),math.cos(a)*sq]); g=np.array(g,float); B=g+u*64; T=g+u*L; w=38
    if flame:
        r_=rnd_(int(ph*10)+5)
        for i in range(13):
            t=.04+i*.078; sd=1 if i%2 else -1; p=B+(T-B)*t+n*sd*w*.55; h=(46+r_.rand()*44)*flame; up=np.array((0,-1.))*.75-u*.55+n*sd*.35; up/=np.hypot(*up); m=np.array([-up[1],up[0]])
            for k,col in((1.,'c8401e'),(.66,'ff7a26'),(.34,'ffc650')): b=13*k; pg(c,[p-m*b,p+up*h*k*.5-m*b*.8+m*5,p+up*h*k,p+up*h*k*.45+m*b*.9,p+m*b],hx(col))
    out=lambda k,e=0:[B-n*w*k,B+(T-B)*.80-n*w*k,T-u*e,B+(T-B)*.80+n*w*k,B+n*w*k]
    for k,e,col in((1.,0,'e2622a'),(.80,8,'ff9a34'),(.50,26,'ffc650')): pg(c,out(k,e),hx(col) if hot>.5 else tuple(int(v*.62+20) for v in hx(col)))
    pg(c,[B-n*w*.95,B+(T-B)*.80-n*w*.95,T,B+(T-B)*.78-n*w*.66,B-n*w*.62],hx('ffe9a0')); ln(c,B+u*8,B+(T-B)*.72,7,hx('fff6d0'))
    r=rnd_(int(ang)); [pg(c,[p-u*12-n*4,p+u*14-n*2,p+u*8+n*7,p-u*9+n*5],hx('d9501f')) for p in(B+(T-B)*t+n*w*o for t,o in((.18,.36),(.34,-.18),(.52,.40),(.64,-.05)))]
    ln(c,g-u*46,g+u*46,17,hx('2c1a26')); ln(c,g-u*44-n*3,g+u*44-n*3,6,hx('8a5a50')); q=g+u*56; pg(c,[q-n*76-u*14,q-n*70+u*14,q+n*70+u*14,q+n*76-u*14],hx('4a2a30')); pg(c,[q-n*74-u*12,q-n*70+u*4,q+n*70+u*4,q+n*74-u*12],hx('9c6250')); pg(c,[q-n*18-u*18,q-n*20+u*16,q+n*20+u*16,q+n*18-u*18],hx('c98a5e')); cv2.circle(c,tuple(int(v) for v in q),9,(*hx('ffd968'),255),-1); q=g-u*52; cv2.circle(c,tuple(int(v) for v in q),17,(*hx('4a2a30'),255),-1); cv2.circle(c,(int(q[0]-3),int(q[1]-3)),11,(*hx('b87a58'),255),-1)
def rnd_(s): return np.random.RandomState(abs(int(s))%9973)
def cape_(c,neck,sd,ph=0.,fly=0.,short=1.):
    fly=.34+.66*fly
    """the torn cape of his own drawing in the orange of the arena picture. fly 0 hangs, 1 blows far to the side"""
    w=math.sin(ph)*5; f=1 if sd>0 else 0; a=(-34+44*fly+w)*(-sd*-1); a=-a if sd<0 else a; put(c,'m_cape2',neck+(sd*30,30),sd*(8-30*fly)+w,Kz*1.2,Kz*1.75*short,f,(.74,.74,.86)); put(c,'m_cape',neck+(sd*40,20),sd*(30-62*fly)+w,Kz*1.0,Kz*1.12*short,f)
def limb(c,k1,k2,sh,hand,bend,l1,l2,flip=0,sc=1.):
    sh=np.array(sh,float); hand=np.array(hand,float); v=hand-sh; L=max(1.,np.hypot(*v)); M=l1+l2; q=min(L,M*.985); a=(l1*l1-l2*l2+q*q)/(2*q); h=math.sqrt(max(0,l1*l1-a*a)); u=v/L; mid=sh+u*a+np.array([-u[1],u[0]])*h*bend; e=mid+(hand-mid)/max(1e-6,np.hypot(*(hand-mid)))*l2
    put(c,k1,sh,-math.degrees(math.atan2(*(mid-sh))),Kz*sc,Kz*sc,flip); put(c,k2,mid,-math.degrees(math.atan2(*(e-mid))),Kz*sc,Kz*sc*max(.5,np.hypot(*(hand-mid))/l2),flip); return mid
def boss(x=0,sink=0,lean=0,g=(-150,250),ang=118,two=False,off=(150,268),step=(0,0),wide=0,cape=0.,ph=0.,rage=0,nod=0,L=470,sq=1.,front=True,sword=True,lift=0,wing=None,view='down'):
    """g = the hand with the sword, measured from the neck. two = both hands on it. rage 1 = second half of the fight"""
    c=np.zeros((H3,W3,4),np.uint8); X=W3/2+x; hipy=G3-262+sink-lift; neck=np.array([X+lean,G3-262-222+sink-lift]); hip=np.array([X,hipy]); G=neck+np.array(g,float); th=math.radians(ang); u=np.array([math.cos(th),math.sin(th)*sq]); far=math.sin(th)<-.25 or not front
    if wing is None: cape_(c,neck,-1,ph,cape,1 if sink<60 else .82); cape_(c,neck,1,ph+1,cape,1 if sink<60 else .82)
    else: fwings(c,neck,wing,ph)
    c[G3-5+int(max(0,-lift)):]=0 if not lift else c[G3-5+int(max(0,-lift)):]
    if sword and far: bigblade(c,G,ang,L,ph,1.,sq,rage)
    for i,sd in enumerate((-1,1)):
        hx_=hip+(sd*(46+wide*.35),6); fy=G3-step[i]; k=max(.42,(fy-hx_[1]-6)/256.); foot=np.array((hip[0]+sd*(78+wide),fy)); put(c,'m_thigh' if sd<0 else 'm_thigh2',hx_,sd*-(5+wide*.12),Kz,Kz*k*1.1); kn=hx_+((foot[0]-hx_[0])*.42,(fy-hx_[1])*.34); put(c,'m_shin1' if sd<0 else 'm_shin2',kn,-math.degrees(math.atan2(foot[0]-kn[0]-sd*30,fy-kn[1])),Kz*.98,(fy-kn[1])/168.)
    put(c,'m_loin',hip+(6,-14),math.sin(ph)*4-lean*.05,Kz,Kz*(1 if sink<60 else .8)); put(c,'m_belt',hip+(0,-44),0,Kz*.98,Kz*.98); tilt=math.degrees(math.atan2(lean,222)); put(c,'m_torso',neck+(0,-2),tilt*.8,Kz*1.03,Kz*1.10)
    shl,shr=neck+(-104,40),neck+(100,44); H1=G-u*20 if two else G; H2=G+u*30 if two else neck+np.array(off,float)
    if two and H1[0]>H2[0]: H1,H2=H2,H1
    if sword and not far and two: bigblade(c,G,ang,L,ph,1.,sq,rage)
    limb(c,'m_up1','m_fo1',shl,H1,.9,92,150); 
    if sword and not far and not two: bigblade(c,G,ang,L,ph,1.,sq,rage); fistm(c,G,ang)
    limb(c,'m_up2','m_fo2',shr,H2,-.9,92,150)
    if two and sword: fistm(c,G-u*20,ang); fistm(c,G+u*28,ang)
    for s_,p,q in((-1,'m_paul',neck+(-46,18)),(1,'m_paul2',neck+(66,18))): put(c,p,q,tilt*.6+(s_*-3),Kz*1.16,Kz*1.24)
    for pts in(((-196,58),(-150,74),(-96,72)),((166,96),(136,72),(104,62))): p=[neck+np.array(v) for v in pts]; [ln(c,a_,b_,8,hx('ff9434')) for a_,b_ in zip(p,p[1:])]; [ln(c,a_-(0,3),b_-(0,3),4,hx('ffd968')) for a_,b_ in zip(p,p[1:])]
    v=neck+(4,96)                                                            # the light in his chest
    for k,col in((1.,'d9501f'),(.70,'ff9a34'),(.40,'ffe08a')): pg(c,[v+np.array(p)*k*(1+.25*rage) for p in((-44,-26),(-12,-12),(0,-30),(12,-12),(44,-26),(16,10),(4,58),(-4,58),(-16,10))],hx(col))
    if rage:
        r_=rnd_(3)
        for z in(((-60,60),(-84,96),(-70,124),(-96,160),(-78,200)),((58,70),(84,104),(70,130),(92,168)),((-20,170),(-44,204),(-30,232),(-58,270),(-46,316)),((30,176),(52,210),(40,240),(66,282),(56,330)),((-86,330),(-100,372),(-84,400),(-104,440)),((80,340),(98,384),(84,420),(110,452))):
            q=[neck+np.array(v_)*(1,1 if sink<60 else .82) for v_ in z]
            for wd,col in((11,'a8321e'),(6,'ff8a2a'),(3,'ffd968')): [ln(c,m,n_,wd*(1-.13*k),hx(col)) for k,(m,n_) in enumerate(zip(q,q[1:]))]
    hd=neck+(lean*.12+nod*.6,2+abs(nod)*.7); horns(c,hd,nod*.4,ph,1.+.34*rage); put(c,'m_head',hd,nod*.4,Kz*1.10,Kz*1.10); return c
def fistm(c,p,ang):
    r=math.radians(ang); u=np.array([math.cos(r),math.sin(r)]); n=np.array([-u[1],u[0]]); p=np.array(p,float); q=lambda a,b:p+u*a+n*b; pg(c,[q(-24,-24),q(24,-26),q(28,20),q(-24,24)],hx('3a2a3a')); [pg(c,[q(k-9,-23),q(k+2,-24),q(k+2,20),q(k-9,21)],hx(col)) for k,col in((-14,'7c5a66'),(-1,'8d6872'),(12,'7c5a66'),(24,'6a4c5a'))]; ln(c,q(-20,-20),q(22,-21),5,hx('b88a86'))
def small(L,k=44):
    import azrael_kit as K; [K.clear(c) for c in L]
    BF.S=S3; P=pal_of(L,k,6,1.20,1.16); o=[shrink(c,P) for c in L]; BF.S=8; return o
SA=dict(ang=147)
P_=dict(stand=dict(ang=147),stand2=dict(ang=147,ph=2.1),walk1=dict(ang=150,step=(46,0),ph=1.,cape=.25,lean=10),walk2=dict(ang=150,step=(0,46),ph=2.6,cape=.32,lean=-6),lift1=dict(g=(-60,-20),ang=-124,two=True,sink=10,wide=20,ph=.8,cape=.1),high=dict(g=(0,-160),ang=-88,L=410,two=True,sink=0,wide=24,ph=1.6,cape=.2),slam=dict(g=(0,250),ang=90,two=True,sink=64,wide=58,ph=2.4,cape=.55,L=420,sq=.72),
 side=dict(g=(-170,120),ang=-150,wide=36,sink=20,ph=.4,cape=.15,lean=-20,off=(120,200)),sweep=dict(g=(40,230),ang=24,wide=60,sink=48,ph=2.,cape=.7,lean=26,off=(170,190),sq=.62),plant=dict(g=(0,196),ang=90,two=True,sink=20,wide=26,ph=1.2,cape=.1,L=430),
 roar=dict(g=(-196,110),ang=-128,wide=44,sink=16,ph=2.2,cape=.8,off=(200,96),rage=1,wing=1.),rage=dict(ang=147,rage=1,ph=1.,wing=.8),rslam=dict(g=(0,250),ang=90,two=True,sink=64,wide=58,ph=2.4,cape=.7,L=430,sq=.72,rage=1,wing=1.),leap=dict(g=(0,-160),ang=-84,L=410,two=True,lift=0,step=(40,70),wide=10,cape=1.,ph=1.,rage=1,wing=1.),rsweep=dict(g=(40,230),ang=24,wide=60,sink=48,ph=2.,cape=.85,lean=26,off=(170,190),sq=.62,rage=1,wing=1.),
 kneel=dict(g=(-20,150),ang=90,two=True,sink=104,wide=40,ph=.5,nod=22,L=360))
if __name__=='__main__':
    n=list(P_); import pickle; o=small([boss(**P_[k]) for k in n]); R=dict(zip(n,o)); pickle.dump(R,open('/home/claude/v/boss.pkl','wb')); h,w=o[0].shape[:2]; im=Image.new('RGBA',(w*4,h*4),(92,78,112,255)); [im.alpha_composite(Image.fromarray(q),(i%4*w,i//4*h)) for i,q in enumerate(o)]; im.resize((im.width*2,im.height*2),0).convert('RGB').save('/tmp/v2/boss.png'); print(im.size); a=Image.new('RGBA',(w,h),(92,78,112,255)); a.alpha_composite(Image.fromarray(R['stand'])); a.resize((w*5,h*5),0).convert('RGB').save('/tmp/v2/boss1.png')
