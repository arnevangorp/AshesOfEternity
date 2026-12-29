"""The fight with the King of the Volcano as a film for the owner: every attack with his puppet (king_rig.py) on the floor of his arena. 320 x 180, 30 pictures a second."""
import sys,math,json,subprocess,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
import king_rig as R, volcano_king_maps as V, king_moves as M
from scipy.interpolate import PchipInterpolator
FPS=30; W,H=320,180; FI=M.FI; PALE=[M.H(c) for c in('7d7090','b9a9c6','efe6f2')]; NUM=('lean','head','tw','rA','rB','hip','wind','sA','sB','open','knee'); PT=('root','A','B','fA','fB')
class Track:
    """key poses: (time, {numbers}); what is not named keeps its last value; everything in between is one smooth curve"""
    def __init__(s,keys):
        cur=dict(R.FALL); T=[]; vals={k:[] for k in NUM+PT}
        for t,p in keys: cur={**cur,**p}; T.append(t); [vals[k].append(np.array(cur[k],float)) for k in vals]
        s.f={k:PchipInterpolator(T,np.array(v),axis=0) for k,v in vals.items()}; s.end=T[-1]; s.t0=T[0]
    def at(s,t): t=min(max(t,s.t0),s.end); return {k:(float(f(t)) if k in NUM else tuple(f(t))) for k,f in s.f.items()}
GUARD=dict(A=(395,520),B=(585,455),tw=.25,lean=3,head=0,hip=14,wind=0,rA=0,rB=0,root=(0,0),fA=(150,862),fB=(585,860),open=0)
KF=ImageFont.truetype('/home/claude/proj/Game/assets/fonts/body_jersey15.ttf',44); KH=ImageFont.truetype('/home/claude/proj/Game/assets/fonts/heading_im_fell_english_sc.ttf',58)
FLOOR={}
def floor(cx,cy,dim):
    k=(cx,cy,dim)
    if k not in FLOOR: x,y=int(cx*1.82-W/2-30),int(cy*1.82-H/2-20); FLOOR[k]=np.clip(M.K2[y:y+H+40,x:x+W+60].astype(float)*dim,0,255)
    return FLOOR[k]
class Film:
    def __init__(s,out): s.p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE); s.n=0
    def scene(s,title,line,dur,draw,where=(1418,430,.74),fade=.18):
        bits=[]; trail={'a':[],'b':[]}; shake=[0.]
        for i in range(int(dur*FPS)):
            t=i/FPS; sx=int(round(shake[0]*math.sin(i*2.6))); sy=int(round(shake[0]*math.cos(i*3.1))); shake[0]*=.80; o=floor(*where)[20+sy:20+sy+H,30+sx:30+sx+W].copy(); c=Canvas(o,bits,trail,shake); draw(t,c); im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)).resize((1280,720),0); d=ImageDraw.Draw(im); 
            for dx,dy,co in((3,3,(18,12,28)),(0,0,(242,200,130))): d.text((36+dx,24+dy),title,font=KH,fill=co)
            for dx,dy,co in((3,3,(18,12,28)),(0,0,(240,232,244))): d.text((38+dx,92+dy),line,font=KF,fill=co)
            a=np.array(im); k=min(1.,(i+1)/FPS/fade,(dur-t)/fade); a=(a*k).astype(np.uint8) if k<1 else a; s.p.stdin.write(a.tobytes()); s.n+=1
            if '-stills' in sys.argv and i%9==4: Image.fromarray(a).resize((320,180)).save(f'/tmp/k4/st/{s.n:05d}.png')
    def close(s): s.p.stdin.close(); s.p.wait()
class Canvas:
    def __init__(s,o,bits,trail,shake): s.o=o; s.bits=bits; s.trail=trail; s.sh=shake; s.Y,s.X=np.mgrid[0:H,0:W]
    def spr(s,a,x,y,al=1.,tint=None):
        """a: rgba, (x,y) its top left"""
        h,w=a.shape[:2]; x,y=int(round(x)),int(round(y)); x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
        if x1<=x0 or y1<=y0: return
        q=a[y0-y:y1-y,x0-x:x1-x]; m=q[...,3]>0; c=q[...,:3].astype(float); c=c if tint is None else c*.2+np.asarray(tint)*.8; z=s.o[y0:y1,x0:x1]; z[m]=z[m]*(1-al)+c[m]*al
    def shadow(s,x,y,w,a=.42): q=((s.X-x)/w)**2+((s.Y-y)/(w*.17))**2<1; s.o[q]*=1-a
    def king(s,p,x,y,flip=False,molten=False,al=1.,tint=None,sh=True,trails=True,tcol=None):
        b=R.picture(p,molten); a=V.rgba(b); a=a[:,::-1] if flip else a; ox=(R.W-R.OX) if flip else R.OX; rx=p.get('root',(0,0)); hh=max(0,-rx[1]/8.)
        if sh: s.shadow(x+(-1 if flip else 1)*rx[0]/8.,y,46*max(.4,1-hh/160.))
        hands={k:((R.W-v[0] if flip else v[0])-ox+x,v[1]-R.OY+y) for k,v in R.HANDS.items()}
        if trails:
            for k,v in hands.items(): L=s.trail[k]; L.append(v); del L[:-6]; s.smear(L,(FI if molten else PALE) if tcol is None else tcol,molten)
        s.spr(a,x-ox,y-R.OY,al,tint); return hands
    def smear(s,L,col,hot):
        """the way a fist has just gone, only when it was fast"""
        if len(L)<3: return
        n=len(L); sp=[math.hypot(L[i+1][0]-L[i][0],L[i+1][1]-L[i][1]) for i in range(n-1)]
        if max(sp[-3:])<9: return
        z=np.zeros((H,W),np.uint8); q=[]
        for i in range(n-1):
            for k in range(26): t=k/26.; q.append((L[i][0]+(L[i+1][0]-L[i][0])*t,L[i][1]+(L[i+1][1]-L[i][1])*t,(i+t)/(n-1)))
        for lay,(f,c) in enumerate(((1.,col[0]),(.66,col[1]),(.34,col[2]))):
            z[:]=0
            for x,y,u in q: r=9.5*f*u**1.5; r>.7 and cv2.circle(z,(int(round(x)),int(round(y))),int(round(r)),1,-1)
            m=z>0; a=.75 if hot else (.30,.42,.60)[lay]; s.o[m]=s.o[m]*(1-a)+c*a
    def hit(s,x,y,n=14,col=None,pw=1.,shake=3.):
        r=np.random.RandomState(int(x*7+y)%9999); s.sh[0]=max(s.sh[0],shake); col=col or [M.H('6b5070'),M.H('a27c84'),M.H('d6b9b4')]
        for _ in range(n): a=r.rand()*6.28; v=(1.2+r.rand()*3.2)*pw; s.bits.append([x,y,math.cos(a)*v,math.sin(a)*v*.6-1.8*pw,1+r.randint(3),col[r.randint(len(col))],10+r.randint(14)])
    def step(s):
        for b in s.bits: b[0]+=b[2]; b[1]+=b[3]; b[3]+=.26; b[6]-=1; x,y,k=int(b[0]),int(b[1]),b[4] if b[6]>5 else 1; (0<=x<W-3 and 0<=y<H-3) and s.o.__setitem__(np.s_[y:y+k,x:x+k],b[5])
        s.bits[:]=[b for b in s.bits if b[6]>0]
    def star(s,x,y,r,t):
        """a short white flash where a blow lands"""
        for i in range(8):
            a=i*math.pi/4+.3; L=r*(1. if i%2 else .62); 
            for k in np.arange(r*.2*t*3,L,.5): xx,yy=int(x+math.cos(a)*k),int(y+math.sin(a)*k); w=2 if k<L*.5 else 1; (0<=xx<W-2 and 0<=yy<H-2) and s.o.__setitem__(np.s_[yy:yy+w,xx:xx+w],M.H('fff6e4'))
    def ring(s,x,y,r,c,w=2.2): e=np.hypot(s.X-x,(s.Y-y)/.36); s.o[np.abs(e-r)<w]=c[1]; s.o[np.abs(e-r)<w*.45]=c[3 if len(c)>3 else 2]
    def dark(s,k): s.o*=k
    def glow(s,x,y,r,c,a): d=np.clip(1-np.hypot(s.X-x,(s.Y-y)*1.1)/r,0,1); d=np.floor(d*6)/6*a; s.o[:]=s.o*(1-d[...,None])+np.asarray(c,float)*d[...,None]
    def hero(s,row,t,x,y,al=1.):
        N=json.load(open('/home/claude/proj/Game/assets/characters/player_blackcloak/player.json'))['anchors']; n=len(N[row]); f=int(t*(14 if 'run' in row else 6))%n; a=M.hero(row,f); s.shadow(x,y,13); s.spr(a,x-40,y-38,al)
ease=lambda t:max(0.,min(1.,t))**2*(3-2*max(0.,min(1.,t)))
def walk(t,sp=1.,L=70,up=40):
    a=t*sp*6.283; f=lambda b:(L*math.cos(b),-max(0,math.sin(b))*up); p,q=f(a),f(a+math.pi); return dict(fA=(270+p[0],862+p[1]),fB=(470+q[0],862+q[1]),hip=6+10*abs(math.sin(a)))
def idle(c,t,x,y,flip=False,m=False): s_=math.sin(t*2.6); return c.king({**GUARD,'hip':16+5*s_,'A':(300+4*s_,520+8*s_),'B':(600,470+9*math.sin(t*2.6-.6)),'ph':t*4,'lean':2+1.2*s_,'tw':.1},x,y,flip,m)
def film(out):
    F=Film(out); G=GUARD
    # 0 standing
    def a0(t,c): idle(c,t,120,150); c.hero('idle_left',t,250,150); c.step()
    F.scene('The King of the Volcano','Standing. He is never completely still.',2.6,a0)
    # 1 seven fists
    K=[(0,G),(.35,{**G,'A':(250,500),'tw':-.3,'lean':-4,'hip':30})]; T=.42; hits=[]
    for i in range(6):
        if i%2==0: K+=[(T,dict(A=(760,452-10*(i%3)),B=(470,470),tw=1.,lean=11,hip=22,root=(18*i+16,0),wind=.6,rA=20)),(T+.055,dict(A=(735,455),tw=.9))]
        else: K+=[(T,dict(B=(800,440+16*(i%3)),A=(330,500),tw=-.4,lean=8,hip=26,root=(18*i+16,0),wind=.5)),(T+.055,dict(B=(770,446),tw=-.3))]
        hits.append(T); T+=.135
    K+=[(T+.12,dict(A=(300,520),B=(560,450),tw=0.,lean=0,hip=14,wind=0)),(T+.42,dict(A=(130,440),B=(620,430),tw=-.7,lean=-13,hip=40,root=(92,0),rA=-20)),(T+.60,dict(A=(120,432),lean=-15,hip=46)),(T+.70,dict(A=(790,470),B=(420,480),tw=1.,lean=20,hip=48,root=(190,0),wind=1.,fA=(250,862),fB=(690,860),rA=30)),(T+.98,dict(A=(770,480),lean=18)),(T+1.5,{**G,'root':(190,0),'fA':(250,862),'fB':(690,860)})]; tr=Track(K); big=T+.70; done=set()
    def a1(t,c):
        hx_=262 if t<big-.12 else 262-0; p=tr.at(t); hd=c.king({**p,'ph':t*6},84,150)
        dodge=ease((t-(big-.16))/.2); c.hero('hurt_left' if False else ('run_left' if 0<dodge<1 else 'idle_left'),t,254-ease((t-.4)/1.)*-10-dodge*218,152+dodge*6+18*math.sin(dodge*3.14),1.)
        for i,h in enumerate(hits):
            if h<=t<h+.07: k='a' if i%2==0 else 'b'; c.star(hd[k][0]+7,hd[k][1],10,(t-h)/.07); (i not in done) and (done.add(i),c.hit(hd[k][0]+8,hd[k][1],5,PALE,.8,1.2))
        if t>=big and 'b' not in done: done.add('b'); c.hit(hd['a'][0]+8,hd['a'][1]+4,26,None,1.5,6)
        if big<=t<big+.12: c.star(hd['a'][0]+8,hd['a'][1],26,(t-big)/.12)
        c.step()
    F.scene('Seven Fists','Six fast ones. He waits. Then the seventh.',3.3,a1)
    # 2 behind you
    K=[(0,G),(.35,dict(hip=70,lean=16,A=(300,560),B=(520,520),tw=.1)),(.55,dict(hip=80,lean=20)),(.62,dict(lean=30,hip=60,wind=1.4,A=(260,520),B=(470,500))),(.80,dict(lean=24,hip=70)),(.98,dict(lean=-8,hip=34,wind=0,A=(170,450),B=(590,450),tw=-.6)),(1.22,dict(lean=-10,hip=36)),(1.30,dict(A=(790,480),B=(430,470),tw=1.,lean=17,hip=40,wind=.8)),(1.55,dict(A=(770,486))),(2.1,G)]; tr2=Track(K); done2=set(); ghosts=[]
    def a2(t,c):
        k=ease((t-.58)/.20); x=66+k*206; fl=t>.80; p={**tr2.at(t),'ph':t*6}
        if .58<t<.82 and int(t*FPS)%2==0: ghosts.append((x,dict(p),t))
        for gx,gp,gt in ghosts[::1]:
            al=.42*(1-(t-gt)/.5)
            if al>.04: c.king(gp,gx,150,False,False,al,FI[1],False,False)
        hd=c.king(p,x,150,fl); e=ease((t-1.24)/.16); c.hero('idle_left' if t<.9 else 'idle_right' if e<=0 or e>=1 else 'run_down',t,172-0*e,152+e*20)
        if t>=1.30 and 1 not in done2: done2.add(1); c.hit(hd['a'][0]-6,hd['a'][1],22,None,1.3,5)
        if 1.30<=t<1.40: c.star(hd['a'][0]-6,hd['a'][1],20,(t-1.3)/.1)
        c.step()
    F.scene('Behind You','One step, and he is at your back.',2.5,a2,(1300,440,.74))
    # 3 open hands
    K=[(0,G),(.5,dict(A=(330,470),B=(660,440),open=1,lean=-3,hip=24,tw=0)),(1.25,dict(A=(334,466),B=(664,436))),(1.33,dict(A=(560,430),B=(700,410),lean=8,tw=.5,open=0)),(1.5,dict(A=(560,420),B=(690,400))),(1.72,dict(A=(300,300),B=(420,280),lean=-18,tw=-.2,hip=40)),(1.86,dict(A=(180,520),B=(360,560),lean=24,tw=-.4,hip=66,wind=1.)),(2.2,dict(lean=20)),(2.7,G)]; tr3=Track(K); d3=set()
    def a3(t,c):
        p=tr3.at(t); hd=c.king({**p,'ph':t*5},132,150)
        if t<1.18: c.hero('idle_left' if t<.8 else 'run_left',t,262-ease((t-.8)/.4)*46,152)
        elif t<1.40: c.hero('attack_left',t,214,152)
        elif t<1.86: k=(t-1.4)/.46; c.hero('hurt_left',t,214-k*150*ease(k),140-70*math.sin(k*3.14*.8))
        else: k=ease((t-1.86)/.4); c.hero('down_right' if t<2.6 else 'idle_right',3*(t-1.86)/6*1. if t<2.6 else t,56-k*18,152)
        if 1.32<=t<1.44: c.star(206,104,18,(t-1.32)/.12)
        if t>=1.32 and 0 not in d3: d3.add(0); c.hit(206,104,10,PALE,1.,2.5)
        if t>=1.88 and 1 not in d3: d3.add(1); c.hit(56,150,24,None,1.3,6)
        c.step()
    F.scene('Open Hands','Hit him now, and he catches your weapon.',3.2,a3,(1540,430,.74))
    # 4 the mountain comes
    K=[(0,G),(.45,dict(lean=-14,hip=40,A=(230,560),B=(560,480),tw=-.4,root=(-40,0))),(.70,dict(lean=-16,hip=46)),(.86,dict(lean=30,hip=30,A=(360,590),B=(420,500),tw=.9,root=(0,0),wind=1.6)),(1.5,dict(lean=33)),(1.56,dict(lean=12,hip=20,wind=-.6,tw=.4)),(1.8,dict(lean=-16,hip=50,A=(230,590),B=(560,570),tw=-.1,wind=0)),(2.3,dict(lean=9,hip=62,A=(270,620),B=(570,590),head=14)),(2.8,dict(lean=-7,hip=58,head=-14)),(3.3,dict(lean=5,head=9))]; tr4=Track(K); d4=set()
    def a4(t,c):
        p=tr4.at(t); x=60+ease((t-.8)/.75)*178 if t<1.55 else 238-ease((t-1.55)/.3)*20
        if .72<t<1.55: p={**p,**walk(t,3.2,88,60),'hip':p['hip']+8*abs(math.sin(t*20))}
        elif t>=1.55: p={**p,'fA':(170,862),'fB':(600,862)}
        for y in range(40,150,6):                                                         # the wall
            c.o[y:y+6,276:]=M.H('3b2948'); c.o[y:y+1,276:]=M.H('6b5070'); xx=276+(y*7)%17; c.o[y:y+6,xx:xx+1]=M.H('1d1428'); c.o[y:y+6,xx+22:xx+23]=M.H('1d1428')
        c.o[34:40,272:]=M.H('937089'); c.o[34:35,272:]=M.H('e0bfb8'); c.o[150:153,276:]=M.H('1d1428')
        if t>1.55: 
            for q in((292,92,16),(300,110,13),(284,112,9),(306,78,8)): m=np.hypot(c.X-q[0],c.Y-q[1])<q[2]+np.sin(c.X*1.3+c.Y)*1.6; c.o[m]=M.H('150e1f')
        if .84<t<1.5: r=np.random.RandomState(int(t*30)); [c.o.__setitem__(np.s_[yy:yy+1,max(0,int(x-60-r.randint(0,40))):max(0,int(x-34-r.randint(0,14)))],M.H('b9a9c6')) for yy in r.randint(60,146,9)]
        if .84<t<1.5 and int(t*30)%4==0: c.hit(x-30,150,3,None,.6,1.2)
        c.king({**p,'ph':t*7},x,150,trails=False); e=ease((t-1.0)/.22); c.hero('idle_left' if e<=0 or e>=1 else 'run_down',t,170,150+e*24)
        if t>=1.55 and 1 not in d4: d4.add(1); c.hit(276,104,44,None,1.8,9)
        if t>1.9: [c.spr(np.full((2,2,4),255,np.uint8),x+22+math.cos(t*5+i*2.1)*18,150-92+math.sin(t*5+i*2.1)*5) for i in range(3)]
        c.step()
    F.scene('The Mountain Comes','Let him hit the wall. That is your chance.',3.5,a4,(1500,360,.74))
    # 5 hands from below, second half
    HF=M.lavafist(); K=[(0,G),(.5,dict(A=(300,240),B=(520,470),lean=-14,tw=.0,hip=10)),(.72,dict(A=(296,226),lean=-17)),(.82,dict(A=(540,850),B=(390,480),lean=36,tw=.8,hip=92,wind=.8,rA=40)),(1.9,dict(A=(540,850),lean=35)),(2.4,G)]; tr5=Track(K); d5=set(); SP=((170,150,.95),(206,122,1.10),(228,160,1.25),(268,136,1.42))
    def a5(t,c):
        p=tr5.at(t); 
        if .82<t<2.2: c.glow(112,150,60,FI[1],.35*(1-max(0,t-1.6)/.6))
        for i,(x,y,a) in enumerate(SP):
            if t>a-.32 and t<a+.75:
                w=ease((t-a+.32)/.2)*(1-ease((t-a-.6)/.15)); m=((c.X-x)/(17*w+.1))**2+((c.Y-y)/(6*w+.1))**2; c.o[m<1.35]=M.H('2a1620'); c.o[m<1]=FI[0]; c.o[m<.7]=FI[1]; c.o[m<.3]=FI[2]
        def fists(front):
            for i,(x,y,a) in enumerate(SP):
                if t>=a and (i not in d5): d5.add(i); c.hit(x,y,14,FI,1.2,3.5)
                h=ease((t-a)/.10)*(1-ease((t-a-.52)/.2))
                if h>.02 and t>=a: n=max(1,int(54*min(1.,h*1.06))); c.spr(HF[:n],x-20,y+2-n)
        hd=c.king({**p,'ph':t*6},84,150,False,True)
        if t>=.82 and 'g' not in d5: d5.add('g'); c.hit(hd['a'][0],150,30,FI,1.6,7)
        fists(True); hx_=206+ease((t-.95)/.4)*44; c.hero('idle_left' if t<.95 else 'run_right' if t<1.35 else 'idle_left',t,hx_ if t<1.35 else 250,152 if t<1.2 else 152+ease((t-1.2)/.2)*16); c.step()
    F.scene('Hands From Below','Second half. The ring shows where they come.',2.9,a5,(1418,430,.60))
    # 6 fire combo with an uppercut
    K=[(0,G),(.3,dict(A=(240,500),tw=-.4,lean=-6,hip=34)),(.42,dict(A=(770,450),B=(460,470),tw=1.,lean=13,root=(40,0),wind=.7)),(.50,dict(A=(740,455))),(.62,dict(B=(810,440),A=(330,500),tw=-.4,lean=9,root=(90,0))),(.70,dict(B=(780,446))),(.98,dict(A=(330,700),B=(520,460),tw=.2,lean=18,hip=104,root=(130,0),wind=0,rA=0)),(1.10,dict(A=(340,710),hip=110)),(1.24,dict(A=(640,220),B=(400,560),tw=.9,lean=-12,hip=-10,root=(200,-170),wind=-1.,fA=(250,820),fB=(560,790),rA=60)),(1.45,dict(A=(620,196),root=(215,-230),lean=-16)),(1.66,dict(A=(560,330),root=(222,0),hip=60,lean=6,wind=.4,fA=(150,862),fB=(585,860))),(2.2,{**G,'root':(222,0)})]; tr6=Track(K); d6=set()
    def a6(t,c):
        hd=c.king({**tr6.at(t),'ph':t*7},70,152,False,True); e=ease((t-1.12)/.2); c.hero('idle_left' if e<=0 or e>=1 else 'run_right',t,232+e*48,154+e*6)
        for i,(h,k) in enumerate(((.42,'a'),(.62,'b'),(1.26,'a'))):
            if h<=t<h+.08: c.star(hd[k][0]+6,hd[k][1],12+10*(i==2),(t-h)/.08)
            if t>=h and i not in d6: d6.add(i); c.hit(hd[k][0]+6,hd[k][1],10+18*(i==2),FI,1.2,2.5+3*(i==2))
        if t>=1.66 and 9 not in d6: d6.add(9); c.hit(98,152,22,FI,1.3,5)
        c.step()
    F.scene('Burning Hands','The same speed, but now everything he touches burns.',2.5,a6,(1418,430,.62))
    # 7 the black sun
    K=[(0,G),(.4,dict(hip=100,lean=16,A=(250,640),B=(560,640),tw=0)),(.55,dict(hip=106)),(.80,dict(hip=-16,lean=-4,A=(330,250),B=(520,250),root=(0,-330),fA=(260,830),fB=(480,850),wind=-.7)),(1.7,dict(A=(334,236),B=(516,236),root=(0,-350))),(1.86,dict(A=(420,700),B=(520,690),lean=20,hip=96,tw=.3,root=(0,0),wind=1.,fA=(150,862),fB=(585,860))),(2.1,dict(hip=100)),(2.7,dict(hip=80,A=(280,640),B=(570,620),lean=12,wind=0)),(3.4,dict(hip=84,lean=10))]; tr7=Track(K); d7=set()
    def a7(t,c):
        k=ease((t-.5)/.5)*(1-ease((t-1.9)/.5)); c.dark(1-.62*k); p=tr7.at(t); b=1.86
        if .85<t<b: g=ease((t-.85)/.7); x,y=150,34; r=26*g; c.glow(x,y,110*g+1,FI[1],.5); d=np.hypot(c.X-x,c.Y-y)+np.sin(c.X*.5+t*9)*1.2+np.sin(c.Y*.6-t*7)*1.2; [c.o.__setitem__(d<r*f,FI[j]) for j,f in enumerate((1.12,.95,.74,.45))]; rr=np.random.RandomState(int(t*30)); [c.o.__setitem__(np.s_[int(y+math.sin(a_)*q):int(y+math.sin(a_)*q)+2,int(x+math.cos(a_)*q):int(x+math.cos(a_)*q)+2],FI[2]) for a_,q in zip(rr.rand(16)*6.28,rr.randint(28,50,16)) if y+math.sin(a_)*q>0]
        if t>=b:
            for j,v in enumerate((150,105)): r=(t-b-.10*j)*v; 0<r<190 and c.ring(150,152,r+10,FI,2.6)
        cold=ease((t-2.2)/.4); c.king({**p,'ph':t*6},150,154,False,cold<.5,trails=t<b+.1)
        if t>=b and 1 not in d7: d7.add(1); c.hit(150,150,60,FI,2.4,12)
        if b<=t<b+.1: c.glow(150,140,200,FI[3],.75*(1-(t-b)/.1))
        j=max(0,math.sin(min(1.,max(0.,(t-2.12)/.42))*3.14)); c.hero('idle_left' if j<=0 else 'run_left',t,264,156-26*j); c.step()
    F.scene('The Black Sun','Roll through the rings. After it, his fire is out.',3.6,a7,(1418,430,.66)); F.close(); print(F.n/FPS,'s')
if __name__=='__main__': import os; os.makedirs('/tmp/k4/st',exist_ok=True); film(sys.argv[1])
