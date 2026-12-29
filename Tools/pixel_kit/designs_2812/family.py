"""Spearman, worker and lizard, built from parts of the owner's own drawing (Ashbound Warrior, Magma Golem, Living Furnace), then made small in the same way as those. So the whole island is one family."""
import sys,math,pickle; sys.path.insert(0,'/tmp/hold'); from cc import *; import en5; from en5 import art,hx; from np2 import crop
S=8
def src(n,h): z=np.load(f'/tmp/hold/c_{n}_{h}_8.npz'); return np.dstack([z['a'],np.where(z['m'],255,0).astype(np.uint8)])
AB,GO,FU=src('ashbound_warrior',40),src('magma_golem',60),src('living_furnace',62)
def cut(o,p,piv,tint=(1,1,1),dark=0):
    """one part of a drawing with the point it turns around"""
    m=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],1); q=o.copy(); q[...,3]=np.where((m>0)&(o[...,3]>0),255,0); q[...,:3]=np.clip(q[...,:3]*np.array(tint)-dark,0,255); xs=[a[0] for a in p]; ys=[a[1] for a in p]; x0,y0=max(0,min(xs)),max(0,min(ys)); return q[y0:max(ys)+1,x0:max(xs)+1],(piv[0]-x0,piv[1]-y0)
RED=(1.08,.80,.78); BRN=(.98,.86,.70); FAR=(.70,.68,.76)
PT=dict(head=cut(AB,[(94,0),(145,0),(145,48),(128,58),(108,54),(94,28)],(122,52)),cape=cut(AB,[(150,44),(166,60),(158,74),(120,74),(80,90),(55,104),(28,99),(50,58),(92,40)],(128,58),RED),
 torso=cut(AB,[(94,74),(120,68),(152,66),(160,112),(152,134),(94,134),(90,104)],(124,70)),skirt=cut(AB,[(84,126),(162,126),(170,216),(140,226),(126,226),(74,206),(84,168)],(124,132),RED),fore=cut(AB,[(48,112),(82,112),(82,150),(80,194),(50,194)],(66,116)),fore2=cut(AB,[(156,112),(190,132),(192,194),(163,194),(156,146)],(168,118)),
 bone=cut(AB,[(48,110),(82,110),(82,140),(74,166),(52,168)],(66,114)),shin=cut(AB,[(66,210),(104,210),(104,254),(86,274),(86,320),(44,320),(54,280),(62,226)],(84,220)),shin2=cut(AB,[(130,222),(170,220),(170,262),(162,290),(192,320),(138,320),(132,252)],(150,228)),tail=cut(AB,[(0,140),(40,126),(56,96),(66,104),(62,186),(22,194),(0,212)],(58,108),RED),
 crystal=cut(GO,[(172,0),(234,0),(234,50),(200,80),(172,60)],(200,72)),crystal2=cut(GO,[(126,40),(164,40),(162,84),(126,84)],(144,82)),crystal3=cut(GO,[(414,62),(460,62),(460,128),(426,126)],(440,122)),
 padL=cut(FU,[(50,236),(54,204),(72,188),(100,182),(130,184),(130,236)],(130,234)),padR=cut(FU,[(318,184),(346,182),(372,192),(380,236),(318,236)],(318,234)),cap=cut(FU,[(192,74),(264,74),(264,102),(192,102)],(228,100)),mfore=cut(FU,[(8,254),(98,254),(98,350),(92,424),(6,424)],(54,262)),foot=cut(FU,[(70,436),(186,436),(186,496),(66,496)],(150,442)),knee=cut(FU,[(106,382),(170,382),(170,496),(100,496)],(138,388)),block=cut(FU,[(116,150),(318,150),(318,222),(116,222)],(217,186)),plate=cut(FU,[(118,152),(318,152),(318,340),(118,340)],(218,160)))
def put(c,k,at,ang=0,sx=1.,sy=None,flip=0,tint=None):
    p,(px,py)=PT[k] if isinstance(k,str) else k; sy=sy or sx; p=p[:,::-1] if flip else p; px=p.shape[1]-px if flip else px
    if tint is not None: p=p.copy(); p[...,:3]=np.clip(p[...,:3]*np.array(tint),0,255)
    a=math.radians(ang); ca,sa=math.cos(a),math.sin(a); M=np.array([[ca*sx,-sa*sy,0],[sa*sx,ca*sy,0]],float); M[:,2]=np.array(at)-M[:,:2]@np.array([px,py]); H_,W_=c.shape[:2]
    q=cv2.warpAffine(p,M,(W_,H_),flags=cv2.INTER_NEAREST); m=q[...,3]>127; c[m]=q[m]; c[m,3]=255
def ln(c,a,b,w,col): z=np.zeros(c.shape[:2],np.uint8); cv2.line(z,tuple(int(v) for v in a),tuple(int(v) for v in b),1,int(w)); c[z>0]=(*col,255)
def pg(c,p,col): z=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(z,[np.array(p,np.float32).round().astype(np.int32)],1); c[z>0]=(*col,255)
def D(a,l): a=math.radians(a); return np.array([math.sin(a)*l,math.cos(a)*l])                      # 0 = down, plus = to the right
def spear(c,g,ang,L=200):
    a=math.radians(ang); d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]]); g=np.array(g,float); ln(c,g-d*L*.76,g+d*L*.76,11,hx('3a2634')); ln(c,g-d*L*.76-n*2,g+d*L*.76-n*2,5,hx('6e4a50'))
    for s in(-1,1):
        b=g+s*d*L*.72; pg(c,[b+n*7,b+s*d*20+n*17,b+s*d*76,b+s*d*20-n*17,b-n*7],hx('57405c')); pg(c,[b-n*7,b+s*d*20-n*17,b+s*d*76,b+s*d*18],hx('8d6f88')); ln(c,b+s*d*8,b+s*d*50,7,hx('e8622f')); ln(c,b+s*d*14,b+s*d*36,5,hx('ffb04a')); ln(c,b-s*d*12,b,17,hx('7a3440'))
def gait(p): s=2*math.pi*p; t=6+38*math.sin(s); return t,t-(16+58*max(0,math.sin(s+1.9)))
def leg(c,hip,t,k,l1,l2,far,sc=1.,piece='shin',ground=None):
    kn=np.array(hip)+D(t,l1); tn=FAR if far else None; put(c,'bone',hip,-t,1.42*sc,l1/46.,0,tn); put(c,piece,kn,-k*.8,sc*1.22,sc*l2/98.,piece=='shin',tn)
def spearman(p=None):
    W,H_=640,424; c=np.zeros((H_,W,4),np.uint8); run=p is not None; s=2*math.pi*(p or 0); by=-abs(math.cos(s))*13 if run else 0; ln_=34 if run else 0; hip=np.array([300-ln_*.4,232+by+(8 if run else 0)]); neck=np.array([300+ln_*.7,150+by+(8 if run else 0)]); tilt=math.degrees(math.atan2(neck[0]-hip[0],82))
    w=math.sin(s*2)*10 if run else 0
    put(c,'tail',neck+(-22,12),62+w if run else 14,.86,.95); put(c,'tail',neck+(-14,16),40-w if run else -6,.7,.8,tint=(.8,.8,.84))
    g=neck+((46+10*math.sin(s),70) if run else (6,78)); a=(-12+5*math.sin(s)) if run else -42
    q=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]); h1,h2=g+q*46,g-q*46
    def arm(sh,hand,far): 
        v=hand-sh; L=np.hypot(*v); mid=(sh+hand)/2+np.array([-v[1],v[0]])/max(L,1)*(20 if far else -20)*(-1); t1=math.degrees(math.atan2(*(mid-sh))); t2=math.degrees(math.atan2(*(hand-mid))); tn=FAR if far else None; put(c,'bone',sh,-t1,.95,max(.6,np.hypot(*(mid-sh))/46),0,tn); put(c,'fore2' if far else 'fore',mid,-t2,.92,max(.62,np.hypot(*(hand-mid))/60),0,tn)
    arm(neck+(24,22),h1,True)
    if run: t,k=gait(p+.5); leg(c,hip+(6,0),t,k,88,96,True)
    else: leg(c,hip+(16,0),9,2,92,98,False,1.,'shin2')
    if run: t,k=gait(p); leg(c,hip+(-4,0),t,k,88,96,False)
    else: leg(c,hip+(-16,0),-9,-3,92,98,False)
    put(c,'skirt',hip+(0,2),-tilt*.2+(8*math.sin(s) if run else 0),1.02,.98); put(c,'torso',neck+(0,4),tilt,.98,1.18); spear(c,g,a,196); arm(neck+(-26,20),h2,False)
    put(c,'cape',neck+(4,8),tilt*.5-8,.86,.8); put(c,'crystal',neck+(-6,-46),-34 if run else -20,.62,.78,tint=(1.,.8,.8)); put(c,'crystal2',neck+(-20,-34),-58 if run else -44,.7,.8,tint=(.9,.72,.74)); put(c,'head',neck+(2,2),tilt*.3+(4 if run else 0),1.1,1.06); [cv2.circle(c,(int(neck[0]+x+(5 if run else 0)),int(neck[1]-22)),6,(*hx('ffb850'),255),-1) for x in(-3,16)]; return c
def worker(p=None):
    W,H_=560,340; c=np.zeros((H_,W,4),np.uint8); run=p is not None; s=2*math.pi*(p or 0); by=-abs(math.cos(s))*13 if run else 0; ln_=30 if run else 0; hip=np.array([262-ln_*.4,226+by]); neck=np.array([262+ln_*.6,152+by]); tilt=math.degrees(math.atan2(neck[0]-hip[0],74))
    g=neck+((26,62) if run else (4,66)); a=(-24+8*math.sin(s)) if run else -34; q=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]); n=np.array([-q[1],q[0]])
    def L_(hipx,t,k,far): kn=hipx+D(t,42); tn=FAR if far else None; put(c,'bone',hipx,-t,1.25,.98,0,tn); put(c,'knee',kn,-k*.8,.62,.60,0,tn); f=kn+D(k*.8,42); put(c,'foot',f+(10,0),-k*.35,.52,.52,1,tn)
    def arm(sh,hand,far): v=hand-sh; t=math.degrees(math.atan2(*v)); put(c,'mfore',sh+v*.10,-t,.50,max(.36,np.hypot(*v)/150),0,FAR if far else None)
    arm(neck+(30,18),g+q*38,True)
    if run: L_(hip+(8,0),*gait(p+.5),True); L_(hip+(-6,0),*gait(p),False)
    else: L_(hip+(20,0),8,2,False); L_(hip+(-20,0),-8,-2,False)
    put(c,'plate',neck+(0,0),tilt,.44,.42); put(c,'skirt',neck+(2,36),tilt*.6+(6*math.sin(s) if run else 0),.94,.72,tint=(.92,1.12,.98))
    ln(c,g-q*150,g+q*140,12,hx('3a2634')); ln(c,g-q*150-n*2,g+q*140-n*2,5,hx('6e4a50')); put(c,'block',g+q*150,a+90,.50,.80); ln(c,g-q*156,g-q*142,20,hx('6b4a62'))
    arm(neck+(-32,18),g-q*36,False)
    x,y=neck+(ln_*.3,-8); z=np.zeros(c.shape[:2],np.uint8); cv2.ellipse(z,(int(x),int(y)),(38,34),0,0,360,1,-1); c[z>0]=(*hx('2c1c2c'),255); put(c,'cape',np.array([x+6,y+22]),6,.62,.62,tint=(.86,1.1,1.05))
    for sd in(-1,1): e=(int(x+sd*17+(8 if run else 0)),int(y+2)); cv2.circle(c,e,16,(*hx('7a5468'),255),-1); cv2.circle(c,e,12,(*hx('e8622f'),255),-1); cv2.circle(c,(e[0]-2,e[1]-2),8,(*hx('ffc85a'),255),-1)
    t_=tilt*.25; put(c,'padL',(x+1,y-12),t_,.66,.94); put(c,'padR',(x-1,y-12),t_,.66,.94); put(c,'cap',(x,y-2),t_,1.60,.62); put(c,'crystal2',(x-2,y-56),0,.34,.46); return c
TX=[GO[196:326,14:128],GO[96:170,170:330],GO[250:330,455:520]]
def tex(c,p,k=0,ang=0,sc=1.,light=.0,tint=(1,1,1)):
    """fill a shape with the stone of the golem, light on top, dark below"""
    z=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(z,[np.array(p,np.float32).round().astype(np.int32)],1); t=TX[k][...,:3]; t=np.concatenate([t,t[:,::-1]],1); t=np.concatenate([t,t[::-1]],0); ys,xs=np.where(z>0); x0,y0,x1,y1=xs.min(),ys.min(),xs.max(),ys.max(); a=math.radians(ang); u=((xs-x0)*math.cos(a)+(ys-y0)*math.sin(a))/sc; v=(-(xs-x0)*math.sin(a)+(ys-y0)*math.cos(a))/sc; q=t[v.astype(int)%t.shape[0],u.astype(int)%t.shape[1]].astype(float); f=1.22-(ys-y0)/max(1,y1-y0)*.62+light; hot=(q[:,0]>190)&(q[:,1]>70); f=np.where(hot,1,f); c[ys,xs,:3]=np.clip(q*f[:,None]*np.array(tint),0,255); c[ys,xs,3]=255
def lizard(p=None):
    W,H_=520,250; c=np.zeros((H_,W,4),np.uint8); run=p is not None; s=2*math.pi*(p or 0); up=math.sin(s*2)*8 if run else 0; ar=math.sin(s)*12 if run else 0; by=162+up*.5; tw=math.sin(s+1)*22 if run else 8
    def lg(x,ph,far): a=38*math.sin(s+ph) if run else (8 if far else -8); lift=max(0,math.cos(s+ph))*12 if run else 0; h=np.array([x,by+18.]); kn=h+D(a*.6+(-30 if a<0 else 26),28); put(c,'bone',h,-(a*.6+(-30 if a<0 else 26)),1.0,.66,0,FAR if far else None); f=np.array([h[0]+math.sin(math.radians(a))*50,238.-lift]); v=f-kn; put(c,'fore',kn,-math.degrees(math.atan2(*v)),.72,max(.42,np.hypot(*v)/74),0,FAR if far else None)
    lg(196,2.6,True); lg(322,5.7,True)
    T=[(190,by-26),(130,by-14+tw*.3),(78,by-20-tw*.3),(18,by-44+tw),(74,by+2-tw*.3),(126,by+18+tw*.3),(188,by+30)]; tex(c,T,2,14,1.1,-.05)
    for x,y,k,r,z in((70,by-14-tw*.3,'crystal2',-24,.62),(112,by-12+tw*.2,'crystal2',-16,.8)): put(c,k,(x,y),r,z,z)
    for x,k,z in((166,'crystal2',.95),(206,'crystal',.74),(252,'crystal',.92),(298,'crystal3',.86)): put(c,k,(x,by-30-(ar if x<270 else -ar*.3)),-18,z,z*(1.0 if k!='crystal3' else .9))
    tex(c,[(158,by-18-ar*.2),(200,by-40-ar),(262,by-44-ar*.4),(320,by-36+ar*.4),(362,by-22),(366,by+20),(320,by+38),(236,by+42),(176,by+32),(154,by+12)],0,0,1.0)
    tex(c,[(346,by-26),(392,by-40),(440,by-26),(486,by-4),(488,by+10),(430,by+16),(366,by+20)],1,8,1.05,.08); tex(c,[(372,by+18),(430,by+20),(480,by+15),(470,by+28),(420,by+36),(378,by+32)],2,0,1.,-.2)
    ln(c,(404,by+18),(484,by+13),7,hx('ff8a3c')); put(c,'crystal2',(376,by-28),-40,.8,.8); cv2.ellipse(c,(436,int(by-10)),(9,6),0,0,360,(*hx('ffd06a'),255),-1); lg(226,2.6+1.57,False); lg(350,2.6+4.71,False); return c
def shrink(L,k=22,**q):
    """all pictures of one figure with the same colours"""
    w=max(x.shape[1] for x in L); big=np.concatenate(L,1); o=small(big[...,:3].copy(),big[...,3]>0,k=k,lift=5,con=1.22,**q); n=len(L); s=o.shape[1]//n; return [o[:,i*s:(i+1)*s].copy() for i in range(n)]
def build(N=8):
    out={}; runs={}
    for n,f in(('spearman',spearman),('worker',worker),('lizard',lizard)): R_=shrink([f()]+[f(i/N) for i in range(N)]); out[n]=crop(R_[0]); runs[n]=R_[1:]
    return out,runs
if __name__=='__main__':
    F=pickle.load(open('/home/claude/v/foes.pkl','rb')); R0=pickle.load(open('/home/claude/v/runs.pkl','rb')); a,r=build(); F.update(a); R0.update(r); pickle.dump(F,open('/home/claude/v/foes.pkl','wb')); pickle.dump(R0,open('/home/claude/v/runs.pkl','wb'))
    grid([(k,F[k]) for k in('ashbound','spearman','worker','lizard','furnace')]+[(f'{k}{i}',r[k][i]) for k in r for i in(0,2,4,6)],'/tmp/wd/fam.png',7,1900,20,(116,91,118))
