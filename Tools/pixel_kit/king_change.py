"""The film in the middle of the fight, in the order of the owner: he kneels; he puts his hand up; the volcano, and the lava comes out; the lava falls over him; and then it breaks open and
he stands there in his second form. python3 king_change.py OUT.mp4 [-stills]"""
import sys,math,subprocess,numpy as np,cv2; from PIL import Image
import king_fight as K, king_rig as R, volcano_king_maps as V, king_moves as M, castle_shot as C
FPS=30; W,H=320,180; FI=M.FI; ease=K.ease; hx=M.H; NO=False
class Out:
    def __init__(s,f): s.p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',f],stdin=subprocess.PIPE); s.n=0; s.st=[]
    def shot(s,dur,draw,zoom=1,cen=(160,90),bars=True,fin=.12,fout=.12,grab=None,where=(1418,430,.62)):
        bits=[]; trail={'a':[],'b':[]}; shake=[0.]
        for i in range(int(dur*FPS)):
            t=i/FPS; sx=int(round(shake[0]*math.sin(i*2.6))); sy=int(round(shake[0]*math.cos(i*3.1))); shake[0]*=.84; o=K.floor(*where)[20+sy:20+sy+H,30+sx:30+sx+W].copy(); c=K.Canvas(o,bits,trail,shake); r=draw(t,c)
            if r is not None: a=r                                   # a picture of its own, 640 x 360
            else:
                z=zoom(t) if callable(zoom) else zoom; cx,cy=cen(t) if callable(cen) else cen; w,h=W/z,H/z; x0=min(max(0,cx-w/2),W-w); y0=min(max(0,cy-h/2),H-h); mp=cv2.warpAffine(o.astype(np.float32),np.array([[1280/w,0,-x0*1280/w],[0,720/h,-y0*720/h]]),(1280,720),flags=cv2.INTER_NEAREST); a=mp
            a=np.asarray(a); a=np.repeat(np.repeat(a,2,0),2,1) if a.shape[0]==360 else a; a=np.clip(a,0,255); k=min(1.,(i+1)/FPS/max(fin,1e-3),(dur-t)/max(fout,1e-3)); a=a*k if k<1 else a; a=a.astype(np.uint8).copy()
            if bars: a[:72]=(10,6,16); a[-72:]=(10,6,16)
            s.p.stdin.write(a.tobytes()); s.n+=1
            if grab is not None and i in [int(g*FPS) for g in np.atleast_1d(grab)]: s.st.append(a)
    def close(s): s.p.stdin.close(); s.p.wait()
KNEEL=dict(hip=118,lean=20,head=16,tw=.1,A=(392,846),B=(600,690),fA=(82,846),fB=(590,860),wind=0,knee=1)
def drips(c,x,y,t):
    """he is broken: small sparks fall from the cracks"""
    r=np.random.RandomState(int(t*12)); [c.o.__setitem__(np.s_[int(y-20+(t*40+q*13)%34):int(y-18+(t*40+q*13)%34),int(x-26+q*9):int(x-25+q*9)],FI[1+q%3]) for q in range(6)]
def sky_frames():
    """the mountain, and what comes out of it: 640 x 360"""
    b=[]
    for i in range(6): s=C.Shot(); s.sky(); s.mountain(i*1.047); b.append(np.concatenate([s.o[44:4:-1],s.o[4:324]]).copy())
    return b
def volcano(BG):
    Y,X=np.mgrid[0:360,0:640]; LV=C.LV; r=np.random.RandomState(4); P=[(r.uniform(-1,1),r.uniform(.6,1.35),r.uniform(0,1.6),r.randint(2,6)) for _ in range(230)]
    cs=C.Shot(); cs.o[:]=-1; hal=C.Shot.halo; C.Shot.halo=lambda *a,**k:None; cs.castle(.4); C.Shot.halo=hal; m=cs.o.sum(2)>=0; cas=(np.concatenate([np.zeros((172,640,3)),cs.o[:188]]),np.concatenate([np.zeros((172,640),bool),m[:188]]))
    def draw(t,c):
        e=max(0,t-.75); sh=(math.sin(t*70)*5*max(0,1-abs(t-.95)/.55)); o=BG[int(t*9)%6]; o=o.copy(); top=102
        o=np.roll(o,int(sh),0)
        if e>0:
            g=min(1.,e/.4); d=np.clip(1-np.hypot((X-320)/330.,(Y-102)/260.),0,1); d=np.floor(d*7)/7*.62*g; o[:]=o*(1-d[...,None])+LV[2]*d[...,None]
            h=min(1.,e/.55)*330                                                         # a column of lava, as wide as the mouth
            for f,col in((1.,LV[0]),(.82,LV[1]),(.60,LV[2]),(.34,LV[3]),(.14,LV[4])):
                w=(46+22*np.sin(Y*.045-t*16)+8*np.sin(Y*.13-t*25))*f*(1+np.clip((102-Y)/70.,0,1.)*.9)*min(1.,e/.18); o[(np.abs(X-320-4*np.sin(Y*.07+t*9))<w)&(Y<top+16)&(Y>top-h)]=col
            for vx,vy,t0,k in P:                                                         # and it flies over the castle, to us
                u=e-t0*.8
                if u<=0: continue
                x=320+vx*250*u*1.15; y=top-10-vy*330*u*.75+330*u*u*.95; k2=int(k*(1+u*2.2)); 
                if 0<=x<636 and -20<y<356: yy=int(max(0,y)); xx=int(x); o[yy:yy+k2,xx:xx+k2]=LV[1]; o[yy:yy+max(1,k2-2),xx:xx+max(1,k2-2)]=LV[2+(k%2)]; [o.__setitem__(np.s_[max(0,int(y-j*5)):max(0,int(y-j*5)+2),max(0,int(x-vx*j*4)):max(0,int(x-vx*j*4))+2],LV[0]) for j in range(1,5)]
            for i,(x0,dx) in enumerate(((-34,-214),(-20,-96),(-4,-30),(14,52),(24,128),(36,262))):   # the rivers swell
                L=int(min(1.,e/.9)*300)
                for y in range(top,min(360,top+L)): u=(y-top)/300.; q=320+x0+dx*u**.85+10*math.sin(y*.045+i*2)+4*math.sin(y*.15+i); ww=(9+9*u)*(1+.3*math.sin(y*.11-t*14)); o[y,max(0,int(q-ww-2)):int(q+ww+2)]=LV[1]; o[y,max(0,int(q-ww)):int(q+ww)]=LV[2]; o[y,max(0,int(q-ww*.5)):int(q+ww*.5)]=LV[3]
        z,m=cas; o[m]=np.minimum(255,z[m]*(.55+.35*min(1.,e*1.5))); 
        if e>1.9: k=min(1.,(e-1.9)/.35); o=o*(1-k)+LV[3]*k
        return o
    return draw
def flow(c,x0,x1,y0,y1,t,edge=2.):
    """lava that falls: wide, heavy, with dark skin in it"""
    X,Y=c.X,c.Y; w=(x1-x0)/2.; m=(x0+x1)/2.; d=np.abs(X-m-2.4*np.sin(Y*.09-t*13))/np.maximum(1,w+2.6*np.sin(Y*.15-t*19)); r=(Y>=y0)&(Y<y1); n=np.sin(X*.42+np.sin(Y*.05-t*12)*2.)+np.sin(Y*.11-t*24+X*.13)
    for lim,k in((1.,0),(.90,1),(.70,2)): c.o[r&(d<lim)]=FI[k]
    c.o[r&(d<.86)&(n>.75)]=FI[2]; c.o[r&(d<.66)&(n>.9)]=FI[3]; c.o[r&(d<.84)&(n<-1.25)]=FI[0]
def film(out):
    F=Out(out); G=K.GUARD
    # 1  he kneels
    T1=K.Track([(0,{**KNEEL,'hip':96,'lean':8,'head':0,'A':(380,760)}),(.30,{**KNEEL,'hip':124}),(.5,KNEEL),(3.,KNEEL)]); d=set()
    def s1(t,c):
        p=T1.at(t); b=math.sin(t*4.2); p['lean']+=2.2*b; p['hip']+=3*b; hd=c.king({**p,'ph':t*3},138,150,trails=False); 
        if t>.28 and 1 not in d: d.add(1); c.hit(140,150,16,None,1.,4)
        drips(c,138,112,t); c.hero('idle_left',t,252,152); c.step()
    F.shot(2.7,s1,lambda t:1.25+.35*ease(t/2.6),lambda t:(158-12*ease(t/2.6),116),fin=.3,grab=1.8)
    # 2  his hand goes up
    T2=K.Track([(0,KNEEL),(.45,KNEEL),(1.15,{**KNEEL,'B':(560,150),'open':1,'lean':6,'head':-16,'hip':104}),(2.6,{**KNEEL,'B':(556,140),'open':1,'lean':4,'head':-18,'hip':104})])
    def s2(t,c):
        p=T2.at(t); p['open']=1; k=ease((t-1.1)/.8); c.dark(1-.35*k); hd=c.king({**p,'ph':t*3},150,158,trails=False); x,y=hd['b']; k>0 and c.glow(x,y-4,16+36*k,FI[1],.55*k)
        r=np.random.RandomState(int(t*30)); 
        for i in range(int(20*k)): a=r.rand()*6.28; q=8+r.rand()*30; xx,yy=int(x+math.cos(a)*q),int(y+math.sin(a)*q); 0<xx<W-2 and 0<yy<H-2 and c.o.__setitem__(np.s_[yy:yy+2,xx:xx+1],FI[1+r.randint(3)])
        if t>1.5: c.sh[0]=max(c.sh[0],1.6)
        c.step()
    F.shot(2.4,s2,1.75,lambda t:(162,120-32*ease((t-.35)/.9)),grab=1.9)
    # 3  the volcano
    F.shot(3.0,volcano(sky_frames()),grab=1.75,fout=.0)
    # 4  and all of it comes down on him
    UP={**KNEEL,'B':(556,140),'open':1,'lean':4,'head':-18,'hip':104}; d4=set()
    def s4(t,c):
        c.dark(.78); f=t-.55; y=ease(f/.16)*156 if f>0 else 0; 
        if f<.16: c.king({**UP,'ph':t*3},150,154,trails=False)
        c.glow(150,40+max(0,y)*.6,130,FI[1],.30*min(1,t/.4))
        if t<.55: c.o[:6]=FI[2]; c.o[:3]=FI[3]
        if f>0:
            pool=ease((f-.12)/1.3); e=((c.X-150)/(20+150*pool))**2+((c.Y-156)/(6+22*pool))**2; n=np.sin(c.X*.23+t*5)+np.sin(c.Y*.5-t*4+c.X*.09); 
            if f>.12: c.o[e<1.1]=hx('2a1620'); c.o[e<1]=FI[0]; c.o[(e<.93)]=FI[1]; c.o[(e<.88)&(n>.5)]=FI[2]; c.o[(e<.8)&(n>1.35)]=FI[3]; c.o[(e<.8)&(n<-1.4)]=FI[0]
            flow(c,112,190,0,int(y),t)
            if f>.10:                                                          # it splashes up around him
                for i in range(9): a=i/8.*2-1; hh=(26+10*math.sin(t*17+i*2))*(1-abs(a)*.4); x=150+a*62; m=(np.abs(c.X-x-a*(156-c.Y)*.5)<7*(1-np.clip((156-c.Y)/hh,0,1)))&(c.Y<158)&(c.Y>156-hh); c.o[m]=FI[2 if i%2 else 1]
                (int(t*30)%2==0) and c.hit(150+math.sin(t*40)*40,146,7,FI,1.7,4)
        if f>0 and 0 not in d4: d4.add(0); c.hit(150,150,40,FI,2.2,10)
        c.step()
    F.shot(2.5,s4,lambda t:1.+.25*ease((t-.8)/1.6),(150,96),fin=.05,grab=1.35)
    # 5  it goes hard and black. quiet. then it breaks
    NEW=K.Track([(0,{**KNEEL,'knee':0,'hip':90,'lean':20,'A':(300,700),'B':(560,700)}),(.10,{**G,'hip':30,'knee':0}),(.34,{**G,'A':(110,330),'B':(720,300),'open':0,'lean':-13,'head':-14,'hip':4,'tw':0,'wind':-1.1,'fA':(120,862),'fB':(620,860)}),(1.5,{**G,'A':(116,338),'B':(714,306),'lean':-12,'head':-12,'hip':8,'tw':0,'wind':-.6,'fA':(120,862),'fB':(620,860)}),(2.4,{**G,'fA':(130,862),'fB':(600,860),'hip':18})]); BR=1.55; d5=set()
    def s5(t,c):
        c.dark(.70); r=np.random.RandomState(3)
        if t<BR:
            cool=ease(t/.55); e=((c.X-150)/170.)**2+((c.Y-156)/28.)**2; n=np.sin(c.X*.23)+np.sin(c.Y*.5+c.X*.09); c.o[e<1]=FI[0]*(1-cool)+hx('2c1e39')*cool; c.o[(e<.92)&(n>.5)]=FI[1]*(1-cool)+hx('3b2948')*cool
            hgt=78; prof=44*np.clip(1-np.clip((156-c.Y)/hgt,0,1)**2.4,0,1)**.6+2.2*np.sin(c.Y*.17+1)+1.*np.sin(c.Y*.6+1); m=(np.abs(c.X-150-3*np.sin(c.Y*.12))<prof)&(c.Y>156-hgt)&(c.Y<160); u=np.clip((c.X-106)/88.,0,1); tone=np.clip((2.8-u*2.6+.8*np.sin(c.X*.7+np.sin(c.Y*.4)*2)+.5*np.sin(c.Y*.6)),0,4).astype(int); ST=np.array([hx(k) for k in('150f1f','241a30','3a2740','573850','7d5668')]); lav=np.array([FI[0],FI[0],FI[1],FI[1],FI[2]]); q=lav[tone]*(1-cool)+ST[tone]*cool; c.o[m]=q[m]; ed=m&~np.roll(m,1,0); c.o[ed]=hx('a27c84')*cool+FI[2]*(1-cool)
            k=ease((t-.75)/.75)                                               # light behind the cracks
            for i in range(9):
                a=r.rand()*6.28; x,y=150+r.randint(-26,27),118+r.randint(-30,30)
                for j in range(int(26*k)): x+=math.cos(a)*1.5+r.randint(-1,2)*.8; y+=math.sin(a)*1.5+r.randint(-1,2)*.8; xi,yi=int(x),int(y); (0<xi<W-2 and 0<yi<H-2 and m[yi,xi]) and c.o.__setitem__(np.s_[yi:yi+1+(k>.6),xi:xi+1+(k>.6)],FI[2] if k<.8 else FI[3])
            for i in range(9): yy=130-((t*46+i*17)%96); xx=150+(i-4)*13+5*math.sin(t*5+i); a=.42*cool*(1-(130-yy)/96.); c.glow(xx,yy,9+(130-yy)*.13,hx('d8d2e2'),a*.8)       # steam
            if k>.55: c.sh[0]=max(c.sh[0],2.2*k)
        else:
            q=t-BR; 
            if 0 not in d5: d5.add(0); [c.hit(150+dx,110+dy,46,[hx('241a30'),hx('573850'),hx('7d5668')],2.6,14) for dx,dy in((0,0),(-14,20),(14,-20))]; c.hit(150,120,70,FI,3.2,14)
            c.glow(150,120,170*min(1,q/.2),FI[1],.50*(1-.55*ease((q-.5)/1.2))); 
            for j in range(3): rr=(q-.07*j)*230; 0<rr<330 and c.ring(150,154,rr+6,FI,3.4-j)
            c.king({**NEW.at(q),'ph':t*8},150,154,False,True,trails=False)
            if q<.12: c.o[:]=c.o*(q/.12)+FI[3]*(1-q/.12)
            if q<1.5 and int(t*30)%5==0: c.hit(150+math.sin(t*31)*50,150,4,FI,1.6,1.8)
            k=ease(q/.2); c.hero('idle_left' if q>.6 else 'hurt_left',t,262+14*k,156)
        c.step()
    F.shot(4.3,s5,lambda t:1.55-.0*t if t<BR else 1.55-.45*ease((t-BR)/.25),(152,104),fin=.05,fout=.35,grab=(1.35,2.5)); F.close(); print(F.n/FPS,'s'); return F.st
if __name__=='__main__':
    st=film(sys.argv[1]); w=Image.new('RGB',(1280*2,720*3)); [w.paste(Image.fromarray(a),(i%2*1280,i//2*720)) for i,a in enumerate(st)]; w.resize((1280,1080)).save('/tmp/k4/change.png'); import pickle; pickle.dump(st,open('/tmp/k4/change.pkl','wb'))
