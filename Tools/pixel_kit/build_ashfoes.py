"""The small and normal enemies of the volcano, every movement. Built from parts of the owner's own Ashbound, Golem and Furnace drawings (ash_parts/*.npz), then made small in one go,
so everything has the same colours. Writes assets/characters/enemies/<id>. Golem and furnace: art_pipeline/build_simple.py.   python build_ashfoes.py [id ...]"""
import sys,os,math,json; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_+'/ash_parts'); sys.path.insert(0,H_+'/../art_pipeline')
from px import *; from PIL import Image
def hx(h): return tuple(int(h[i:i+2],16) for i in(0,2,4))
def src(n): z=np.load(f'{H_}/ash_parts/{n}.npz'); return np.dstack([z['a'],np.where(z['m'],255,0).astype(np.uint8)])
AB,GO,FU=src('ashbound_warrior_40'),src('magma_golem_60'),src('living_furnace_62'); S=8
def cut(o,p,piv,tint=(1,1,1)):
    m=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],1); q=o.copy(); q[...,3]=np.where((m>0)&(o[...,3]>0),255,0); q[...,:3]=np.clip(q[...,:3]*np.array(tint),0,255); xs=[a[0] for a in p]; ys=[a[1] for a in p]; x0,y0=max(0,min(xs)),max(0,min(ys)); return q[y0:max(ys)+1,x0:max(xs)+1],(piv[0]-x0,piv[1]-y0)
RED=(1.08,.80,.78); FAR=(.70,.68,.76)
PT=dict(head=cut(AB,[(94,0),(145,0),(145,48),(128,58),(108,54),(94,28)],(122,52)),cape=cut(AB,[(150,44),(166,60),(158,74),(120,74),(80,90),(55,104),(28,99),(50,58),(92,40)],(128,58)),
 torso=cut(AB,[(94,74),(120,68),(152,66),(160,112),(152,134),(94,134),(90,104)],(124,70)),skirt=cut(AB,[(84,126),(162,126),(170,216),(140,226),(126,226),(74,206),(84,168)],(124,132)),fore=cut(AB,[(48,112),(82,112),(82,150),(80,194),(50,194)],(66,116)),fore2=cut(AB,[(156,112),(190,132),(192,194),(163,194),(156,146)],(168,118)),
 bone=cut(AB,[(48,110),(82,110),(82,140),(74,166),(52,168)],(66,114)),shin=cut(AB,[(66,210),(104,210),(104,254),(86,274),(86,320),(44,320),(54,280),(62,226)],(84,220)),shin2=cut(AB,[(130,222),(170,220),(170,262),(162,290),(192,320),(138,320),(132,252)],(150,228)),tail=cut(AB,[(0,140),(40,126),(56,96),(66,104),(62,186),(22,194),(0,212)],(58,108)),
 mantle=cut(AB,[(60,92),(100,80),(84,140),(80,246),(60,252),(28,252),(28,212),(0,212),(0,140),(40,124)],(76,92)),
 crystal=cut(GO,[(172,0),(234,0),(234,50),(200,80),(172,60)],(200,72)),crystal2=cut(GO,[(126,40),(164,40),(162,84),(126,84)],(144,82)),crystal3=cut(GO,[(414,62),(460,62),(460,128),(426,126)],(440,122)),
 padL=cut(FU,[(50,236),(54,204),(72,188),(100,182),(130,184),(130,236)],(130,234)),padR=cut(FU,[(318,184),(346,182),(372,192),(380,236),(318,236)],(318,234)),cap=cut(FU,[(192,74),(264,74),(264,102),(192,102)],(228,100)),mfore=cut(FU,[(8,254),(98,254),(98,350),(92,424),(6,424)],(54,262)),foot=cut(FU,[(70,436),(186,436),(186,496),(66,496)],(150,442)),knee=cut(FU,[(106,382),(170,382),(170,496),(100,496)],(138,388)),block=cut(FU,[(116,150),(318,150),(318,222),(116,222)],(217,186)),plate=cut(FU,[(118,152),(318,152),(318,340),(118,340)],(218,160)))
def cooled(p):
    """the same part without its glow: seen from behind"""
    o,piv=p; o=o.copy(); hot=(o[...,0]>170)&(o[...,1]>60)&(o[...,0].astype(int)-o[...,2]>70); r=np.random.RandomState(3).rand(*hot.shape)*14; o[hot,:3]=np.stack([74+r,54+r,78+r],-1)[hot]; return o,piv
for k in('head','torso','plate','fore','fore2'): PT[k+'_']=cooled(PT[k])
def put(c,k,at,ang=0,sx=1.,sy=None,flip=0,tint=None):
    p,(px,py)=PT[k]; sy=sy or sx; p=p[:,::-1] if flip else p; px=p.shape[1]-px if flip else px
    if tint is not None: p=p.copy(); p[...,:3]=np.clip(p[...,:3]*np.array(tint),0,255)
    a=math.radians(ang); ca,sa=math.cos(a),math.sin(a); M=np.array([[ca*sx,-sa*sy,0],[sa*sx,ca*sy,0]],float); M[:,2]=np.array(at)-M[:,:2]@np.array([px,py]); q=cv2.warpAffine(np.ascontiguousarray(p),M,(c.shape[1],c.shape[0]),flags=cv2.INTER_NEAREST); m=q[...,3]>127; c[m]=q[m]; c[m,3]=255
def ln(c,a,b,w,col): cv2.line(c,tuple(int(v) for v in a),tuple(int(v) for v in b),(*(int(v) for v in col),255),int(w))
def pg(c,p,col): cv2.fillPoly(c,[np.array(p,np.float32).round().astype(np.int32)],(*(int(v) for v in col),255))
def D(a,l): a=math.radians(a); return np.array([math.sin(a)*l,math.cos(a)*l])
def spear(c,g,ang,L=196,sq=1.):
    a=math.radians(ang); d=np.array([math.cos(a),math.sin(a)*sq]); u=d/np.hypot(*d); n=np.array([-u[1],u[0]]); g=np.array(g,float); ln(c,g-d*L*.76,g+d*L*.76,11,hx('3a2634')); ln(c,g-d*L*.76-n*2,g+d*L*.76-n*2,5,hx('6e4a50'))
    for s in(-1,1): b=g+s*d*L*.72; e=s*u; pg(c,[b+n*7,b+e*20+n*17,b+e*76,b+e*20-n*17,b-n*7],hx('57405c')); pg(c,[b-n*7,b+e*20-n*17,b+e*76,b+e*18],hx('8d6f88')); ln(c,b+e*8,b+e*50,7,hx('e8622f')); ln(c,b+e*14,b+e*36,5,hx('ffb04a')); ln(c,b-e*12,b,17,hx('7a3440'))
def hammer(c,g,a,sq=1.):
    r=math.radians(a); q=np.array([math.cos(r),math.sin(r)*sq]); n=np.array([-q[1],q[0]]); g=np.array(g,float); ln(c,g-q*110,g+q*140,12,hx('3a2634')); ln(c,g-q*110-n*2,g+q*140-n*2,5,hx('6e4a50')); put(c,'block',g+q*150,a+90,.50,.80); ln(c,g-q*116,g-q*102,20,hx('6b4a62'))
def gait(p,amp=1.): s=2*math.pi*p; t=(6+38*math.sin(s))*amp; return t,t-(16+58*max(0,math.sin(s+1.9)))*amp
KN=((-58,-88),(84,4))                                                  # on one knee: back leg, front leg (thigh, shin)
W,HH,GY=720,600,560
class Man:
    """spearman, worker or ashbound in one pose. view = right, down or up"""
    def __init__(s,kind,view): s.k=kind; s.v=view; s.c=np.zeros((HH,W,4),np.uint8); s.w=kind=='worker'; s.b='_' if view=='up' else ''
    def legs(s,hip,st,far,run=None):
        c=s.c; tn=FAR if far else None
        if s.w:
            t,k=st; kn=hip+D(t,42); put(c,'bone',hip,-t,1.25,.98,0,tn); put(c,'knee',kn,-k*.8,.62,.60,0,tn); f=kn+D(k*.8,42); put(c,'foot',f+(10 if s.v=='right' else 0,0),-k*.35 if abs(k)<60 else 40,.52,.52,1,tn)
        else: t,k=st; kn=hip+D(t,88); put(c,'bone',hip,-t,1.42,88/46.,0,tn); put(c,'shin' if s.v=='right' or not far else 'shin2',kn,-k*.8,1.22,.98,s.v=='right',tn)
    def front_leg(s,x,hip,lift,drop=0.):
        """seen from the front: a lifted foot is a shorter leg. drop = how far he has sunk"""
        c=s.c; L=GY-hip[1]; q=1-lift/L; right=x>0; h=hip+(x,0)
        if s.w: put(c,'bone',h,-3 if right else 3,1.25,.98*q); put(c,'knee',h+(0,42*q),0,.62,.60*q); put(c,'foot',h+(2 if right else 10,84*q),0,.52,.52,0 if right else 1)
        else: a=.50*L*q; put(c,'bone',h,-6 if right else 6,1.42,a/42.); put(c,'shin2' if right else 'shin',h+(8 if right else -8,a),0,1.18,max(.3,.50*L*q/98.))
    def arm(s,sh,hand,far,bend=1):
        c=s.c; sh=np.array(sh,float); v=np.array(hand,float)-sh; L=max(1.,np.hypot(*v)); tn=FAR if far else None
        if s.w: put(c,'mfore',sh+v*.10,-math.degrees(math.atan2(*v)),.50,max(.34,L/150),0,tn); return
        mid=sh+v/2+np.array([v[1],-v[0]])/L*(20 if L<120 else 8)*bend; t1=math.degrees(math.atan2(*(mid-sh))); t2=math.degrees(math.atan2(*(hand-mid))); put(c,'bone',sh,-t1,.95,max(.6,np.hypot(*(mid-sh))/46),0,tn); put(c,('fore2' if far else 'fore')+s.b,mid,-t2,.92,max(.62,np.hypot(*(hand-mid))/60),0,tn)
    def pose(s,run=None,breath=0,sink=0,lean=0,legs=None,g=None,ang=0,hands=None,weapon=True,lying=None,amp=1.,nod=0,shift=0,spin=False):
        c=s.c; k=s.k; w=s.w; v=s.v; ph=2*math.pi*(run or 0); bob=-abs(math.cos(ph))*13*amp if run is not None else 0; leg_=114 if w else 184; tor=74 if w else 82; X=W/2+shift
        if run is not None and v=='right': lean=lean or (30 if w else 34)*amp
        hip=np.array([X-lean*.4,GY-leg_+sink+bob]); neck=np.array([X+lean*.6,GY-leg_-tor+sink+bob+breath]); tilt=math.degrees(math.atan2(neck[0]-hip[0],tor)); f_=math.sin(ph*2)*10 if run is not None else 0; tint=RED if k=='spearman' else None; front=v!='right'
        if g is None: g=neck+((26,62) if w else (46 if run is not None and not front else 6,78)); 
        else: g=neck+np.array(g)
        th=math.radians(ang); sq=1. if not front or spin else .82; q=np.array([math.cos(th),math.sin(th)*sq]); sp=38 if w else 46
        behind=v=='up' and weapon and k!='ashbound'
        wp=(lambda:hammer(c,g,ang,sq)) if w else (lambda:spear(c,g,ang,196,sq)); armed=weapon and k!='ashbound'
        if lying is not None and k!='ashbound': (hammer if w else spear)(c,(X+lying[0],GY-10+lying[1]),lying[2])
        # cloth behind him
        if k=='ashbound' and v!='up': put(c,'mantle',neck+(-6,14),(26+f_*.6) if run is not None and not front else 4+f_*.2,1.05,1.0 if sink<40 else .72)
        elif k=='spearman' and v=='right': put(c,'tail',neck+(-22,12),62+f_ if run is not None else 14,.86,.95,0,tint); put(c,'tail',neck+(-14,16),40-f_ if run is not None else -6,.7,.8,0,(.86,.64,.66))
        elif k=='spearman' and v=='down': put(c,'tail',neck+(-20,14),10+f_*.4,.8,.9,0,(.86,.64,.66)); put(c,'tail',neck+(20,14),-10+f_*.4,.8,.9,1,(.86,.64,.66))
        if behind: wp()
        sh=((30,18),(-32,18)) if w else ((24,22),(-26,20)); sh=((34,20),(-34,20)) if front and not w else sh; H1,H2=(g+q*sp,g-q*sp) if armed else (None,None)
        if hands is not None: H1,H2=neck+np.array(hands[0]),neck+np.array(hands[1])
        if H1 is None: H1,H2=neck+((30,96) if not front else (46,92)),neck+((-22,98) if not front else (-46,92))
        if w and lying is not None and hands is None: H1,H2=neck+(38,86),neck+(-38,86)
        if not front: s.arm(neck+sh[0],H1,True,-1)
        if front:
            if legs=='kneel' or sink>40:
                for x in((-20,20) if w else (-20,18)): s.front_leg(x,hip,0)
            else: l=max(0,math.sin(ph))*30*amp if run is not None else 0; l2=max(0,-math.sin(ph))*30*amp if run is not None else 0; s.front_leg(-20 if w else -18,hip,l); s.front_leg(20 if w else 18,hip,l2)
        else:
            st=legs or ((gait(run+.5,amp),gait(run,amp)) if run is not None else (((8,2),(-8,-2)) if w else ((9,2),(-9,-3)))); wd=(20,-20) if w else (16,-16); wd=(8,-6) if run is not None or legs else wd; s.legs(hip+(wd[0],0),st[0],True); s.legs(hip+(wd[1],0),st[1],False)
        if w: put(c,'plate'+s.b,neck,tilt,.44,.42); put(c,'skirt',neck+(2,36),tilt*.6+(6*math.sin(ph) if run is not None else 0),.94,.72,0,(.92,1.02,.92))
        else: put(c,'skirt',hip+(0,2),-tilt*.2+(8*math.sin(ph)*amp if run is not None else 0),1.02,.98 if sink<40 else .74,0,tint); put(c,'torso'+s.b,neck+(0,4),tilt,.98,1.18)
        if armed and not behind: wp()
        if front: s.arm(neck+sh[0],H1,False,-1)
        s.arm(neck+sh[1],H2,False)
        if w: s.helmet(neck,tilt,lean if not front else 0,nod)
        else:
            if v=='up': put(c,'mantle',neck+(22,2),-14+f_*.3,1.0 if k=='ashbound' else .74,1.0 if sink<40 else .7,0,tint); put(c,'mantle',neck+(-22,2),14+f_*.3,1.0 if k=='ashbound' else .74,1.0 if sink<40 else .7,1,tint)
            put(c,'cape',neck+(4,8),tilt*.5-8,.86 if k=='spearman' else 1.0,.8 if k=='spearman' else .95,0,tint)
            if front: put(c,'cape',neck+(-4,8),8,.8,.76,1,tint)
            hd=neck+(2+nod*.5,2+abs(nod)*.35)
            if k=='spearman': put(c,'crystal',hd+(-8,-48),(-34 if run is not None and not front else -20)+nod,.62,.78,0,(1.,.8,.8)); put(c,'crystal2',hd+(-22,-36),(-58 if run is not None and not front else -44)+nod,.7,.8,0,(.9,.72,.74))
            put(c,'head'+s.b,hd,tilt*.3+nod,1.1,1.06)
            if v!='up': [cv2.circle(c,(int(hd[0]+x*math.cos(math.radians(nod))+(5 if run is not None and not front else 0)),int(hd[1]-24+x*math.sin(math.radians(nod))+abs(nod)*.3)),6,(*hx('ffb850'),255),-1) for x in(-5,14)]
        return c
    def helmet(s,neck,tilt,lean,nod):
        c=s.c; x,y=neck+(lean*.3+nod*.3,-8+abs(nod)*.4); z=np.zeros(c.shape[:2],np.uint8); cv2.ellipse(z,(int(x),int(y)),(38,34),0,0,360,1,-1); c[z>0]=(*hx('2c1c2c'),255); put(c,'cape',np.array([x+6,y+22]),6,.62,.62,0,(.86,1.0,.95))
        if s.v!='up':
            for sd in(-1,1): e=(int(x+sd*17+(8 if s.v=='right' and lean else 0)),int(y+2)); cv2.circle(c,e,16,(*hx('7a5468'),255),-1); cv2.circle(c,e,12,(*hx('e8622f'),255),-1); cv2.circle(c,(e[0]-2,e[1]-2),8,(*hx('ffc85a'),255),-1)
        else: ln(c,(x-36,y+4),(x+36,y+4),9,hx('5a3448'))
        t_=tilt*.25+nod*.5; put(c,'padL',(x+1,y-12),t_,.66,.94); put(c,'padR',(x-1,y-12),t_,.66,.94); put(c,'cap',(x,y-2),t_,1.60,.62); put(c,'crystal2',(x-2,y-56),0,.34,.46)
def frames(kind):
    """name -> (direction -> pictures)"""
    A={}; M=lambda v,**k:Man(kind,v).pose(**k); w=kind=='worker'; dirs=('down','right','up')
    aim={'down':90,'right':0,'up':-90}; rest={'down':-52 if not w else -40,'right':-42 if not w else -34,'up':-130 if not w else -140}
    for v in dirs:
        r=rest[v]; f=v!='right'; A['idle_'+v]=[M(v,breath=b,ang=r) for b in(0,2,4,4,2,0)]
        amp=.62 if kind=='ashbound' else 1.; A['walk_'+v]=[M(v,run=i/8,ang=(r if f else (-12 if not w else -24)+(5 if not w else 8)*math.sin(2*math.pi*i/8)),amp=amp) for i in range(8)]
        lunge=((44,8),(-30,-52)); set_=((16,4),(-18,-26))
        if kind=='spearman':
            a=aim[v] if v=='right' else (72 if v=='down' else -72); d=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]); base=np.array([10,66])
            A['stab_'+v]=[M(v,ang=a,g=base-d*o,lean=l if not f else 0,legs=None if f else st,sink=sk) for o,l,st,sk in((10,-6,set_,4),(34,-14,set_,10),(44,-18,set_,14),(-70,40,lunge,26),(-78,44,lunge,28),(-60,36,lunge,24),(-10,12,set_,8))]
            A['spin_'+v]=[M(v,ang=(-42 if not f else r)+i*45,g=(8,60),lean=0,legs=None if f else set_,sink=10+(i%2)*5,spin=True) for i in range(8)]
        elif w:
            if f: up_=v=='up'; A['smash_'+v]=[M(v,ang=an,g=gg,sink=sk) for an,gg,sk in((-60,(8,40),0),(-86,(4,-6),4),(-92,(2,-34),6),(-20 if not up_ else -150,(6,20),4),((62 if not up_ else -118),(8,74),16),((62 if not up_ else -118),(8,76),18),(-20,(8,66),6))]
            else: A['smash_'+v]=[M(v,ang=an,g=gg,lean=l,legs=st,sink=sk) for an,gg,l,st,sk in((-64,(10,40),-8,set_,2),(-104,(-10,-4),-16,set_,6),(-120,(-22,-26),-20,set_,8),(-20,(46,20),16,lunge,10),(38,(50,70),34,lunge,18),(38,(50,72),36,lunge,20),(-10,(30,66),14,set_,8))]
        else:
            if f: s_=1 if v=='down' else -1; A['claw_'+v]=[M(v,hands=h,sink=sk) for h,sk in((((58,40),(-46,92)),0),(((78,-6),(-50,86)),4),(((84,-30),(-54,80)),6),(((10,90 if s_>0 else 10),(-60,60)),10),(((-30,104 if s_>0 else 30),(-66,40)),12),(((-20,100 if s_>0 else 40),(-62,60)),10),(((40,92),(-46,92)),4))]; A['cast_'+v]=[M(v,hands=h,sink=sk) for h,sk in((((40,60),(-40,60)),2),(((22,54),(-22,54)),6),(((20,50),(-20,50)),8),(((70,30),(-70,30)),4),(((78,34),(-78,34)),4),(((50,80),(-50,80)),2))]
            else: A['claw_'+v]=[M(v,hands=h,lean=l,legs=st,sink=sk) for h,l,st,sk in((((10,60),(-60,30)),-8,set_,2),(((20,70),(-84,-10)),-16,set_,6),(((26,74),(-88,-34)),-20,set_,8),(((-10,80),(84,20)),34,lunge,18),(((-30,84),(78,74)),40,lunge,22),(((-26,84),(66,80)),34,lunge,20),(((20,92),(10,96)),10,set_,8))]; A['cast_'+v]=[M(v,hands=h,lean=l,legs=set_,sink=6) for h,l in((((20,60),(-20,60)),-6),(((-6,50),(-46,52)),-14),(((-12,48),(-54,48)),-18),(((96,34),(84,50)),26),(((100,36),(88,52)),28),(((50,70),(30,80)),12))]
        A['hurt_'+v]=[M(v,ang=r,lean=0 if f else -26,sink=6,nod=-14 if not f else 10,g=None),M(v,ang=r,lean=0 if f else -16,sink=4,nod=-8 if not f else 6),M(v,ang=r,lean=0 if f else -6)]
        ly=(30 if not f else 0,8,4 if not f else 8); sk=(62 if w else 84); K=lambda n,b=0,no=0,**q:M(v,sink=sk*n,legs=KN if n>.6 and not f else (set_ if not f else None),lean=0 if f else 10*n,nod=no,breath=b,weapon=n<.35,lying=ly if n>=.35 else None,ang=r,hands=None if n<.35 else ((40,96*(1-n*.2)),(-40,98*(1-n*.2))) if f else ((60,92),(-10,100)),**q)
        A['down_'+v]=[K(.12),K(.3),K(.55,0,8),K(.8,4,14),K(1,8,20),K(1,6,22)]+[K(1,b,22) for b in(6,8,10,8)]
    return A
TX=[GO[196:326,14:128],GO[96:170,170:330],GO[250:330,455:520]]
def tex(c,p,k=0,ang=0,sc=1.,light=.0):
    z=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(z,[np.array(p,np.float32).round().astype(np.int32)],1); t=TX[k][...,:3]; t=np.concatenate([t,t[:,::-1]],1); t=np.concatenate([t,t[::-1]],0); ys,xs=np.where(z>0); x0,y0,y1=xs.min(),ys.min(),ys.max(); a=math.radians(ang); u=((xs-x0)*math.cos(a)+(ys-y0)*math.sin(a))/sc; v=(-(xs-x0)*math.sin(a)+(ys-y0)*math.cos(a))/sc; q=t[v.astype(int)%t.shape[0],u.astype(int)%t.shape[1]].astype(float); f=1.22-(ys-y0)/max(1,y1-y0)*.62+light; hot=(q[:,0]>190)&(q[:,1]>70); f=np.where(hot,1,f); c[ys,xs,:3]=np.clip(q*f[:,None],0,255); c[ys,xs,3]=255
def lizard(run=None,wag=0.,low=0.,stretch=0.,jaw=0.,flat=False):
    c=np.zeros((250,560,4),np.uint8); s=2*math.pi*(run or 0); r=run is not None; up=math.sin(s*2)*8 if r else 0; ar=math.sin(s)*12 if r else 0; by=162+up*.5+low; tw=math.sin(s+1)*22 if r else 8+wag; o=20; e=stretch
    def lg(x,ph,far):
        a=38*math.sin(s+ph) if r else (8 if far else -8)+(46 if x>280 else -46)*(e/40.); lift=max(0,math.cos(s+ph))*12 if r else 0; h=np.array([x+o,by+18.]); m=a*.6+(-30 if a<0 else 26); kn=h+D(m,28 if not flat else 16); put(c,'bone',h,-m,1.0,.66 if not flat else .4,0,FAR if far else None); f=np.array([h[0]+math.sin(math.radians(a))*50+(26 if x>280 else -26)*flat,238.-lift]); v=f-kn; put(c,'fore',kn,-math.degrees(math.atan2(*v)),.72,max(.30,np.hypot(*v)/74),0,FAR if far else None)
    lg(196-e*.4,2.6,True); lg(322+e*.4,5.7,True); P=lambda L:[(x+o+(e*.5 if x>250 else -e*.3),y) for x,y in L]
    tex(c,P([(190,by-26),(130,by-14+tw*.3),(78,by-20-tw*.3),(18,by-44+tw),(74,by+2-tw*.3),(126,by+18+tw*.3),(188,by+30)]),2,14,1.1,-.05)
    for x,y,k,q,z in((70,by-14-tw*.3,'crystal2',-24,.62),(112,by-12+tw*.2,'crystal2',-16,.8)): put(c,k,P([(x,y)])[0],q,z,z)
    for x,k,z in((166,'crystal2',.95),(206,'crystal',.74),(252,'crystal',.92),(298,'crystal3',.86)): put(c,k,P([(x,by-30-(ar if x<270 else -ar*.3))])[0],-18,z,z*(1.0 if k!='crystal3' else .9))
    tex(c,P([(158,by-18-ar*.2),(200,by-40-ar),(262,by-44-ar*.4),(320,by-36+ar*.4),(362,by-22),(366,by+20),(320,by+38),(236,by+42),(176,by+32),(154,by+12)]),0,0,1.0); j=jaw
    tex(c,P([(346,by-26),(392,by-40-j*.5),(440,by-26-j),(486,by-4-j),(488,by+10-j*.6),(430,by+16),(366,by+20)]),1,8,1.05,.08); tex(c,P([(372,by+18),(430,by+20),(480,by+15+j*.5),(470,by+28+j*.7),(420,by+36+j*.3),(378,by+32)]),2,0,1.,-.2)
    a,b=P([(404,by+18),(484,by+13-j*.2)]); ln(c,a,b,7+j*.5,hx('ff8a3c')); put(c,'crystal2',P([(376,by-28)])[0],-40,.8,.8); x,y=P([(436,by-10-j*.7)])[0]; cv2.ellipse(c,(int(x),int(y)),(9,6 if not flat else 2),0,0,360,(*hx('ffd06a'),255),-1); lg(226-e*.4,2.6+1.57,False); lg(350+e*.4,2.6+4.71,False); return c
def lizard_frames(): return dict(idle_side=[lizard(wag=w) for w in(0,8,14,8,0,-8)],walk_side=[lizard(i/8) for i in range(8)],lunge_side=[lizard(low=8),lizard(low=20,wag=20),lizard(low=24,wag=-10),lizard(low=-26,stretch=40,jaw=22),lizard(low=-30,stretch=44,jaw=26),lizard(low=-6,stretch=20,jaw=6),lizard(low=6)],hurt_side=[lizard(low=6,stretch=-16,jaw=16),lizard(low=4,stretch=-8),lizard()],down_side=[lizard(low=8),lizard(low=22,flat=True),lizard(low=36,flat=True)]+[lizard(low=q,flat=True) for q in(36,34,33,34)])
def pal_of(L,k,lift,con,sat=1.12):
    b=np.concatenate(L,1); m=b[...,3]>0; im=cv2.bilateralFilter(np.ascontiguousarray(b[...,:3]),9,26,9); p=Pal(im,m,k); src=p.L.copy(); q=src.copy(); mu=np.average(q[:,0]); q[:,0]=np.clip(mu+(q[:,0]-mu)*con+lift,9,95); q[:,1:]*=sat; return p,src,q
def shrink(c,P,cover=.46):
    p,a,b=P; im=cv2.bilateralFilter(np.ascontiguousarray(c[...,:3]),9,26,9); p.L=a; i=p.idx(im); p.L=b; p.rgb=(np.clip(cv2.cvtColor(b[None].astype(np.float32),cv2.COLOR_LAB2RGB)[0],0,1)*255).round().astype(np.uint8); o=down(i.astype(np.int32),c[...,3]>0,S,p,cover); al=o[...,3]>0; lb,n=ndi.label(al,np.ones((3,3))); sz=ndi.sum(al,lb,range(1,n+1)); kp=np.zeros(n+1,bool); kp[1:]=np.array(sz)>2; o[~kp[lb]]=0; return o
def dim(o,f):
    """the light in the cracks goes low"""
    o=o.copy(); hot=(o[...,0]>150)&(o[...,0].astype(int)-o[...,2]>60); o[hot,:3]=(o[hot,:3]*(1-f)+np.array((96,46,54))*f).astype(np.uint8); o[~hot,:3]=(o[~hot,:3]*(1-.16*f)).astype(np.uint8); return o
FPS=dict(idle=5,walk=12,hurt=10,down=8)
def pack(id_,A,body,ground,fall,pals,single=False,shadow=None):
    """A = name -> list of small pictures of one size, feet at `ground`"""
    al=np.zeros(next(iter(A.values()))[0].shape[:2],bool)
    for L in A.values():
        for o in L: al|=o[...,3]>0
    xs=np.where(al.any(0))[0]; ys=np.where(al.any(1))[0]; cx=al.shape[1]//2; half=max(cx-xs[0],xs[-1]+1-cx)+1; y0=ys[0]-1; y1=min(al.shape[0],ys[-1]+2); w,h=2*half,y1-y0; names=list(A); cols=max(len(v) for v in A.values()); sh=np.zeros((h*len(names),w*cols,4),np.uint8); subs=[]; an=[]
    for r,n in enumerate(names):
        fr=[]
        for i,o in enumerate(A[n]): q=np.zeros((h,w,4),np.uint8); q[:]=o[y0:y1,cx-half:cx+half]; sh[r*h:(r+1)*h,i*w:(i+1)*w]=q; subs.append(f'[sub_resource type="AtlasTexture" id="f_{r}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({i*w}, {r*h}, {w}, {h})\n'); fr.append('{\n"duration": 1.0,\n"texture": SubResource("f_%d_%d")\n}'%(r,i))
        m=n.rsplit('_',1)[0]; an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s",\n"speed": %.1f\n}'%(', '.join(fr),'true' if m in('idle','walk') else 'false',n,FPS.get(m,12) if not(m=='walk' and id_=='ashbound') else 7))
    d=f'{GAME}/assets/characters/enemies/{id_}'; os.makedirs(d,exist_ok=True); Image.fromarray(sh).save(f'{d}/{id_}.png'); json.dump(dict(id=id_,frame=[int(w),int(h)],foot=[int(half),int(ground-y0)],body=body,hover=0,directions=['side'] if single else ['down','right','up'],pixel=2,fall=fall,anchors={}),open(f'{d}/{id_}.json','w'),separators=(',',':'))
    open(f'{d}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(subs)+2,id_,id_,'\n'.join(subs),', '.join(an))); print(id_,w,h,sh.shape); return sh,w,h
def small_set(A,k=22,lift=5,con=1.22,keys=('idle_down','walk_right','down_right')):
    P=pal_of([A[n][i] for n in A if n in keys or n.startswith(('idle','walk')) for i in(0,3)][:7],k,lift,con); B={n:[shrink(o,P) for o in L] for n,L in A.items()}
    for n in B:
        if n.startswith('down'): m=len(B[n]); B[n]=[dim(o,min(.85,i/(m*.45)*.85)) for i,o in enumerate(B[n])]
    return B
def ball():
    b=np.array(Image.open(f'{H_}/../art_pipeline/simple/magma_ball.png').convert('RGBA')); b=np.delete(np.delete(b,(2,6,9,12,20,25),0),(4,8,14,18),1); N=8;       # a little smaller: whole rows and columns go out, so the pixels stay sharp and the eyes stay whole
    h,w=b.shape[:2]; HB,WB,G_=64,64,58
    def at(up=0,sx=1.,sy=1.,back=0.,t=0.,hot=0.,cold=0.):
        o=np.zeros((HB,WB,4),np.uint8); im=np.array(Image.fromarray(b).resize((max(1,round(w*sx)),max(1,round(h*sy))),0)); H2,W2=im.shape[:2]
        for y in range(H2):
            d=round(max(0,H2*.36-y)*back+max(0,H2*.30-y)*.25*math.sin(t+y*.4)); yy=G_-round(up)-H2+y; xx=WB//2-W2//2-d
            for x in range(W2):
                if im[y,x,3] and 0<=xx+x<WB and 0<=yy<HB: o[yy,xx+x]=im[y,x]
        m=o[...,3]>0
        if hot: o[m,:3]=np.clip(o[m,:3]*(1-hot)+np.array((255,196,96))*hot,0,255).astype(np.uint8)
        if cold: o=dim(o,cold); y,x=np.mgrid[0:HB,0:WB]; q=m&(y<G_-h*.62*sy); o[q&(cold>.6)]=0
        return o
    A=dict(idle_side=[at(2+2*math.sin(i/6*6.28),t=i) for i in range(6)],walk_side=[at(abs(math.sin(i/N*math.pi))*9,1+.12*(i in(0,7)),1-.14*(i in(0,7)),.5,i/N*6.28) for i in range(N)],swell_side=[at(1,1.06,.9,0,i,.12*i) for i in range(2)]+[at(2,1+.10*i,1+.10*i,0,i,.16*i+.1*(i%2)) for i in range(2,7)],leap_side=[at(8,1.2,.92,.9,i,.45+.1*(i%2)) for i in range(4)],hurt_side=[at(4,.86,1.1,-.3,1,.2),at(3,.95,1.04,-.1,2),at(2)],down_side=[at(2,1.3,.8,0,0,.7),at(0,1.2,.8,0,0,0,.4),at(0,1.1,.84,0,0,0,.7)]+[at(0,1.08,q,0,0,0,.95) for q in(.84,.85,.86,.85)]); return A,G_
def build(which):
    out={}
    for k,id_,body in(('spearman','ember_spearman',[40,92]),('worker','factory_worker',[38,68]),('ashbound','ashbound',[46,82])):
        if which and id_ not in which: continue
        A=small_set(frames(k)); out[id_]=pack(id_,A,body,GY//S,6,None)
    if not which or 'fire_lizard' in which: A=small_set(lizard_frames(),keys=()); out['fire_lizard']=pack('fire_lizard',A,[88,44],30,3,None,True)
    if not which or 'magma_ball_simple' in which: A,G_=ball(); out['magma_ball_simple']=pack('magma_ball_simple',A,[34,37],G_,3,None,True)
    return out
if __name__=='__main__':
    R=build(sys.argv[1:]); os.path.isdir('/tmp/wd') and [ (lambda s:Image.alpha_composite(Image.new('RGBA',(s.shape[1],s.shape[0]),(116,91,118,255)),Image.fromarray(s)).convert('RGB').resize((s.shape[1]*2,s.shape[0]*2),0).save(f'/tmp/wd/f_{k}.png'))(v[0]) for k,v in R.items()]
