"""The first film of the last volcano level: the traveler looks up at the castle of the King of the Volcano. One tall picture, 640 x 760; the camera starts with him below and goes up
along the stairs to the gate. After ConceptArt/Volcano_level8_stairs.png. python3 castle_shot.py OUT.png [frame]"""
import sys,math,numpy as np,cv2
from PIL import Image
W,H=640,760; hx=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],float)
RK=[hx(c) for c in('150e1f','221730','33233f','483250','604462','7e5b70','a27c84')]; PV=[hx(c) for c in('3a2a48','584058','775a6c','967682','b4959a','d6b9b4','f2ddcf')]; LV=[hx(c) for c in('7c1f1c','c8401e','f07a2a','ffb545','fff0b0')]; SKY=[hx(c) for c in('0c1330','152349','22365f','3c4a78','68507e','9a5470','cf6a55','f2995a')]
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.; BAY=np.tile(B4,(H//4+1,W//4+1))[:H,:W]; Y,X=np.mgrid[0:H,0:W]
def noise(sc,seed,oct_=1,ys=1.):
    r=np.random.RandomState(seed); o=np.zeros((H,W),np.float32); a=1.;t=0.
    for i in range(oct_):
        s=max(2,sc/2**i); q=r.rand(int(H/s/ys)+4,int(W/s)+4).astype(np.float32); z=cv2.resize(q,None,fx=s,fy=s*ys,interpolation=cv2.INTER_CUBIC)[:H,:W]; o+=z*a; t+=a; a*=.5
    return o/t
def ramp(v,C,d=.9):
    """v 0..1 to the colours of C with a hard dither"""
    n=len(C)-1; q=np.clip(np.floor(np.clip(v,0,1)*n+(BAY-.5)*d+.5),0,n).astype(int); return np.array(C)[q]
def pm(p): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.array(p,float)).astype(np.int32)],1); return m>0
class Shot:
    def __init__(s): s.o=np.zeros((H,W,3)); s.r=np.random.RandomState(5)
    def rect(s,x0,y0,x1,y1,c): s.o[max(0,int(y0)):max(0,int(y1)),max(0,int(x0)):max(0,int(x1))]=c
    def put(s,m,c): s.o[m]=c if np.ndim(c)==1 else c[m]
    def sky(s):
        v=np.clip(Y/330.,0,1)**1.25; g=np.clip(1-np.hypot((X-320)/330.,(Y-190)/210.),0,1); s.o[:]=ramp(v*.60+g*.42,SKY)
        r=s.r
        for _ in range(110):
            x,y=r.randint(W),int(r.rand()**1.6*150); s.o[y,x]=hx('b9c4ea') if r.rand()<.6 else hx('6f7fb4')
        # heavy clouds, their bellies lit by the fire: heaps of round heads, one light for the whole heap
        for cx,cy,w_,n_,back in((60,96,150,16,1),(560,84,170,18,1),(330,52,240,16,2),(-10,170,190,20,0),(640,160,200,22,0),(150,196,130,12,1),(500,206,130,12,1),(90,250,170,16,0),(556,256,170,16,0)):
            z=np.zeros((H,W),np.float32)
            for i in range(n_):
                t=(i+.5)/n_*2-1; q=math.sqrt(max(0,1-t*t)); x=cx+t*w_*.5+r.randint(-6,7); rad=(9+q*20)*(.75+r.rand()*.5); y=cy-q*17*r.rand()+r.randint(-3,4); d2=((X-x)**2+((Y-y)*1.15)**2)/rad**2; z=np.maximum(z,np.where(d2<1,np.sqrt(np.clip(1-d2,0,1))*rad+(6-abs(t)*6),0))
            m=(z>0)&(Y<cy+15+3*np.sin(X*.13+cx)+2*np.sin(X*.31)); g=cv2.GaussianBlur(z,(0,0),1.2); gy=np.gradient(g,axis=0); gx=np.gradient(g,axis=1); dx=(X-320)/320.; dn=np.clip(1.25-np.hypot((X-320)/330.,(Y-60)/190.),0,1); l=.40+np.clip(-gy*.20+gx*np.sign(dx)*-.0,-1,1)*.35*-1*dn+np.clip(-gx*np.sign(dx)*.22,-1,1)*.4*dn+np.clip(gy*.16,-1,1)*.24*(1-dn); C=[SKY[1]*.92,SKY[2],SKY[3],SKY[4]*.95,SKY[5],SKY[6]] if back<2 else [SKY[1],SKY[2],SKY[3],SKY[4],SKY[5],SKY[6]]; s.put(m,ramp(np.clip(l*(.55+.75*dn),0,1),C,.35))
    def mountain(s,ph=0.):
        """the volcano itself, behind the castle and far bigger"""
        r=np.random.RandomState(9); t=np.zeros(W); c=320; top=66
        z=np.zeros((H,W),np.float32)                                    # the smoke that stands on it
        for i in range(46): u=(i/46.)**1.1; y=top-4-u*110; x=c+math.sin(u*5+1)*16*u+(r.rand()-.5)*(38+130*u); rad=11+22*u*(.6+r.rand()*.6); d2=((X-x)**2+(Y-y)**2)/rad**2; z=np.maximum(z,np.where(d2<1,np.sqrt(np.clip(1-d2,0,1))*rad+2,0))
        g=cv2.GaussianBlur(z,(0,0),1.); gy=np.gradient(g,axis=0); hot=np.clip((Y+14)/80.,0,1)*np.clip(1.2-np.abs(X-c)/110.,0,1); s.put(z>0,ramp(np.clip(.16+hot*.55-gy*.20*(.3+hot),0,1),[hx(k) for k in('1c1428','2e1e38','4a2a44','7c3a42','c8502e','f08a3a')],.5))
        for i,(x,w,h) in enumerate(((-26,14,34),(-12,18,56),(4,22,70),(18,16,48),(30,12,28))): s.flame(c+x,top+4,w,h,ph+i*1.3)
        for x in range(W): d=abs(x-c); t[x]=top+max(0,(d-40))*.70+max(0,d-120)*.16+3*math.sin(x*.21)+4*math.sin(x*.07+1)
        m=Y>=t[None,:]; n=noise(26,31,3,1.8); rid=np.sin((X-c)/(6.+np.clip(Y-top,0,H)*.10))*.5+.5; s.put(m,ramp(np.clip(.16+.34*n+.20*rid*n+.24*np.clip((Y-t[None,:])/300.,0,1)-.0010*np.clip(X-c,0,400),0,1),RK[:6],.7)); e=m&(Y<t[None,:]+2); s.o[e]=RK[5]; e=m&(Y<t[None,:]+3)&(np.abs(X-c)<44); s.o[e]=LV[3]
        for k,(x0,dx,w) in enumerate(((-34,-214,8),(-20,-96,9),(-4,-30,8),(14,52,9),(24,128,9),(36,262,8))):
            for y in range(top,H): 
                u=(y-top)/300.; q=c+x0+dx*u**.85+10*math.sin(y*.045+k*2)+4*math.sin(y*.15+k); ww=w*(.55+.45*math.sin(y*.09+k))*(1+u*.5); a=int(q-ww/2); b=int(q+ww/2)+1; s.rect(a-1,y,b+1,y+1,LV[0]); s.rect(a,y,b,y+1,LV[1+int((y*.21+k-ph)%3>1.2)]); ww>5 and s.rect(a+2,y,b-2,y+1,LV[3])
        s.halo(c,top-10,150,.45)
        for i in range(60): a=r.rand()*math.pi; d=20+r.rand()*110; x,y=c+math.cos(a)*d*1.2,top-math.sin(a)*d*.62; s.rect(x,y,x+2,y+2,LV[2+r.randint(3)])
    def bricks(s,x0,y0,x1,y1,C,seed=1,lit=0.,bw=9,bh=5,glow=None):
        r=np.random.RandomState(seed); x0,y0,x1,y1=map(int,(x0,y0,x1,y1)); w=x1-x0
        for j,y in enumerate(range(y0,y1,bh)):
            x=x0-(j%2)*bw//2
            while x<x1:
                u=np.clip((x-x0)/max(1.,w),0,1); t=2.35-1.5*abs(u-(.32))+(r.rand()-.5)*.8+lit; a,b=max(x0,x),min(x1,x+bw)
                if glow: t+=glow(x+bw/2,y)
                c=C[int(np.clip(t,0,len(C)-1))]; s.rect(a,y,b,min(y1,y+bh),c); s.rect(a,y,b,y+1,C[int(np.clip(t+1,0,len(C)-1))]); s.rect(b-1,y,b,min(y1,y+bh),C[int(np.clip(t-1,0,len(C)-1))]); s.rect(a,min(y1,y+bh)-1,b,min(y1,y+bh),C[int(np.clip(t-1,0,len(C)-1))]); x+=bw
    def crown_wall(s,x0,y,x1,C,n=None,h=6):
        """battlements"""
        x0,x1=int(x0),int(x1); s.rect(x0-3,y,x1+3,y+5,C[3]); s.rect(x0-3,y,x1+3,y+1,C[5]); s.rect(x0-3,y+5,x1+3,y+7,C[0]); w=x1-x0+6; n=n or max(2,w//11); step=w/float(n)
        for i in range(n): a=x0-3+i*step+1; s.rect(a,y-h,a+step*.62,y,C[3]); s.rect(a,y-h,a+step*.62,y-h+1,C[6]); s.rect(a,y-h,a+1,y,C[5]); s.rect(a+step*.62-1,y-h+1,a+step*.62,y,C[1])
    def window(s,x,y,w,h):
        x,y=int(x),int(y); s.rect(x-2,y-1,x+w+2,y+h+2,RK[0]); s.rect(x-1,y-2,x+w+1,y-1,RK[0]); s.rect(x,y,x+w,y+h,LV[2]); s.rect(x,y+h//3,x+w,y+h,LV[3]); s.rect(x+w//2-(w>5),y-1,x+w//2+1,y+h,LV[4]) if w>3 else None; s.rect(x-2,y+h+2,x+w+2,y+h+3,RK[5]); s.halo(x+w/2,y+h/2,13+w,.38)
    def halo(s,x,y,r,a=.5,c=None):
        d=np.clip(1-np.hypot(X-x,Y-y)/r,0,1); q=np.floor(d*4+(BAY-.5)*.9)/4*a; q=np.clip(q,0,1)[...,None]; s.o[:]=s.o*(1-q*.6)+(s.o*.4+(LV[2] if c is None else c)*.75)*q*.6+(LV[2] if c is None else c)*q*.25; s.o[:]=np.clip(s.o,0,255)
    def tower(s,x,w,y,b,seed,rows=(),big=False,C=RK):
        s.bricks(x-w/2,y,x+w/2,b,C,seed,.25); [s.rect(x-w/2+i,y,x-w/2+i+1,b,C[5-i]) for i in(0,)]; s.rect(x+w/2-3,y,x+w/2,b,C[1]); s.rect(x-w/2-3,b-34,x-w/2,b,C[2]); s.rect(x+w/2,b-34,x+w/2+3,b,C[0]); s.crown_wall(x-w/2,y-5,x+w/2,C); s.rect(x-w/2-1,y+26,x+w/2+1,y+29,C[4]); s.rect(x-w/2-1,y+29,x+w/2+1,y+30,C[0])
        for yy,ww,hh,off in rows: [s.window(x+o-ww/2,yy,ww,hh) for o in off]
    def flame(s,x,y,w,h,ph):
        for c,f in((1,1.),(2,.74),(3,.48),(4,.24)):
            for i in range(int(h*(.16+.84*f))):
                t=i/(h*(.16+.84*f)); ww=w*.5*(.25+.75*f)*(1-t)**.7*(1+.3*math.sin(t*3.1)); xx=x+math.sin(ph+t*5.2)*w*.22*t; s.rect(round(xx-ww),y-i,max(round(xx-ww)+1,round(xx+ww)),y-i+1,LV[c])
    def castle(s,ph=0.):
        g=330                                                           # the ground in front of the gate
        for sx in(-1,1):                                                # from far to near
            s.tower(320+sx*236,34,196,g,41+sx,[(226,3,9,(0,)),(262,3,9,(0,))]); s.bricks(*sorted((320+sx*220,320+sx*176)) [:1],232,sorted((320+sx*220,320+sx*176))[1],g,RK,3+sx,-.2); s.crown_wall(min(320+sx*220,320+sx*176),228,max(320+sx*220,320+sx*176),RK)
            s.window(320+sx*198-2,262,4,11); s.window(320+sx*198-2,292,4,11)
            s.tower(320+sx*158,44,136,g,21+sx,[(168,4,11,(-9,9)),(214,4,11,(-9,9)),(262,4,13,(0,))]); a,b=sorted((320+sx*136,320+sx*112)); s.bricks(a,196,b,g,RK,33+sx,-.3); s.crown_wall(a,192,b,RK); s.window(320+sx*124-2,226,4,12)
            s.tower(320+sx*92,46,92,g,51+sx,[(126,5,13,(-10,10)),(176,4,12,(0,)),(214,5,13,(-10,10))])
            # banners
            x=320+sx*92; s.rect(x-9,246,x+9,300,hx('5c1c2c')); s.rect(x-7,246,x+7,298,hx('a83a3c')); s.rect(x-9,244,x+9,247,PV[4]); [s.rect(x-9+i,300-abs(9-i)*.0,x-8+i,300+6-abs(9-i),hx('822833')) for i in range(18)]; s.rect(x-1,256,x+1,284,LV[3]); [s.rect(x+d*k-(d<0),262+k*2+q*9,x+d*k+(d>0),264+k*2+q*9,LV[3]) for k in range(6) for d in(-1,1) for q in(0,)]
        s.bricks(250,118,390,g,RK,7,.5,10,6); s.rect(250,118,253,g,RK[5]); s.rect(386,118,390,g,RK[1]); s.crown_wall(250,112,390,RK,11,8); s.rect(248,150,392,154,RK[5]); s.rect(248,154,392,156,RK[0])
        for x in(266,374): s.bricks(x-8,156,x+8,g,RK,11+x,1.0,8,6); s.rect(x-10,170,x+10,173,RK[6]); s.rect(x-10,173,x+10,175,RK[0])
        [s.window(x-4,128,8,15) for x in(284,356)]; s.window(314,124,12,20)
        # the gate, open and full of light
        cx,w,top=320,34,206; d=np.hypot((X-cx)/w,(Y-(top+w))/w); arch=lambda k:((np.abs(X-cx)<w+k)&(Y>=top+w)&(Y<g))|((np.hypot(X-cx,Y-(top+w))<w+k)&(Y<top+w))
        for k,c in((13,RK[0]),(11,RK[5]),(7,RK[3]),(3,LV[1]),(1,LV[2])): s.put(arch(k),c)
        a=np.arctan2(Y-(top+w),X-cx); s.put(arch(11)&~arch(4)&(np.where(Y<top+w,np.floor(a*9),np.floor(Y/9))%2==0),RK[4]); inner=arch(0); v=np.clip((Y-top)/(g-top)*.75+.35-np.abs(X-cx)/w*.22,0,1); s.put(inner,ramp(v,LV[2:]))
        for x in(-22,-11,0,11,22): s.rect(cx+x-1,top+4,cx+x+1,top+26-abs(x)*.2,RK[1]); s.rect(cx+x-1,top+26-abs(x)*.2,cx+x,top+30-abs(x)*.2,RK[1])
        s.put(arch(0)&(Y<top+16)&(Y>top+13),RK[1]); s.halo(320,280,120,.75); s.halo(320,260,230,.35)
        # his crown of fire on the gatehouse
        for i,(x,ww,hh) in enumerate(((262,12,26),(276,14,40),(291,16,34),(306,16,52),(320,20,72),(334,16,54),(349,16,36),(364,14,42),(378,12,24))): s.flame(x,107,ww,hh,ph+i*1.9)
        s.halo(320,92,64,.35)
        for sx in(-1,1):                                               # bowls of fire next to the gate
            x=320+sx*58; s.rect(x-6,g-20,x+6,g-16,PV[4]); s.rect(x-4,g-16,x+4,g,PV[2]); s.rect(x-4,g-16,x-3,g,PV[4]); s.flame(x,g-21,9,16,ph+sx); s.halo(x,g-26,34,.5)
    def cliffs(s,ph=0.):
        """basalt on both sides, with falls of lava, and the lake of fire far below"""
        r=np.random.RandomState(12); n=noise(18,77,2,2.5); lake=(Y>=560); wv=np.sin(X*.045+np.sin(Y*.09+ph)*2.2+Y*.11)+np.sin(X*.021-Y*.07+1.3)+ (noise(22,5,2,.6)-.5)*2.4; s.put(Y>=330,ramp(np.clip(.42+wv*.17,0,1),LV[:5],.5))
        s.falls=[]
        # the rock that carries the castle: a wide stone foot, and under it the mountain itself, all the way down
        for row,(top,left,right,low) in enumerate(((352,30,610,520),(392,78,562,560),(446,120,520,600))):
            x=left
            while x<right:
                w=int(r.randint(8,15)); d=abs(x+w/2-320); t=top+r.randint(-5,6)+int(max(0,d-150)*.10); bot=low+r.randint(-14,16); s.rect(x,t,x+w,bot,RK[2]); s.rect(x,t,x+w//3,bot,RK[4 if x<320 else 3]); s.rect(x+w-w//3,t,x+w,bot,RK[1]); s.rect(x+w-1,t,x+w,bot,RK[0]); s.rect(x,t,x+w,t+4,RK[5]); s.rect(x,t,x+w,t+1,RK[6])
                for q in range(t+16,bot,r.randint(18,34)): s.rect(x,q,x+w-1,q+1,RK[1]); s.rect(x,q+1,x+w-2,q+2,RK[3])
                f=np.clip((Y-(bot-60))/60.,0,1); q=(X>=x)&(X<x+w)&(Y<bot)&(Y>t+4)&(BAY<f*1.0); s.o[q]=(s.o*.5+LV[1]*.5)[q]; x+=w
        s.bricks(36,330,604,354,PV,77,-1.3,14,8); s.rect(30,326,610,331,PV[5]); s.rect(30,326,610,327,PV[6]); s.rect(30,331,610,333,RK[0]); s.rect(36,352,604,355,RK[0])
        for x in range(48,600,46): s.bricks(x,330,x+12,366,PV,x,-.4,12,8); s.rect(x-2,364,x+14,367,PV[4]); s.rect(x,330,x+1,364,PV[5])
        for x,w_,y0,y1 in((150,9,362,540),(486,9,362,540)): s.rect(x-1,y0,x+w_+1,y1,LV[1]); [s.rect(x+q,y0,x+q+1,y1,LV[(2,3,2,4,3)[(q*2)%5]]) for q in range(w_)]; s.halo(x+w_/2,(y0+y1)/2,50,.4)
        for y0,y1,xin,step in((330,430,196,0),(398,540,236,1),(480,660,286,2),(590,790,330,3)):
            for sx in(-1,1):
                x=320+sx*xin*(.60+.0*step); e=0
                while -30<x<W+30:
                    w=int(r.randint(6,11)+step*3.2); d=(abs(x-320)-xin*.60); t=y0+r.randint(-7,8)-min(46,d*.20)+(r.randint(-18,8) if r.rand()<.3 else 0); a=int(x if sx>0 else x-w); b=a+w; k=r.randint(0,2); C=RK
                    bot=y1+r.randint(-12,14); s.rect(a,t,b,bot,C[2]); s.rect(a,t,a+max(1,w//4),bot,C[4 if sx>0 else 3]); s.rect(b-max(1,w//3),t,b,bot,C[1]); s.rect(b-1,t,b,bot,C[0]); s.rect(a,t,b,t+3+step,C[5]); s.rect(a,t,b,t+1,C[6]); s.rect(a+w//2,t+2,b,t+3+step,C[4])
                    for q in range(int(t)+14,int(bot),r.randint(16,30)): s.rect(a,q,b-1,q+1,C[1]); s.rect(a,q+1,b-2,q+2,C[3])
                    hot=max(0,int((bot-t)*.42)); seg=np.zeros((H,W),bool); seg[max(0,int(bot-hot)):max(0,int(bot)),max(0,a):max(0,b)]=True; f=np.clip((Y-(bot-hot))/max(1.,hot),0,1); q=seg&(BAY<f*1.05); s.o[q]=(s.o*.52+LV[1]*.48)[q]; q=seg&(BAY<f*1.5-.8); s.o[q]=LV[1]
                    x+=sx*w
                fx=320+sx*(xin*.60+(64,96,120,150)[step]); fw=(8,12,18,26)[step]; ft=y0-(6,10,8,4)[step]
                if step<3:
                    for q in range(-fw//2,fw//2): c=int((q*1.7+3*math.sin(q))%5); s.rect(fx+q,ft,fx+q+1,y1,LV[(2,3,2,4,3)[c]])
                    for yy in range(int(ft),y1): 
                        k=(yy*.33-ph*3)%6
                        if k<1.: s.rect(fx-fw//2+(yy*7)%fw,yy,fx-fw//2+(yy*7)%fw+3,yy+1,LV[4])
                    s.rect(fx-fw//2-1,ft,fx-fw//2,y1,LV[1]); s.rect(fx+fw//2,ft,fx+fw//2+1,y1,LV[1]); s.halo(fx,(ft+y1)/2,46+step*10,.42); s.halo(fx,y1,40+step*10,.6)
    def edge(s,y): u=(y-330)/400.; return 34+u**1.12*176                # half the width of the stairs at this height
    def stairs(s):
        LAND=((330,342),(410,423),(506,524),(632,656)); r=np.random.RandomState(3); y=330.; steps=[]
        inl=lambda y:next((a for a in LAND if a[0]<=y<a[1]),None)
        while y<H:
            l=inl(y); h=(l[1]-y) if l else 3.0+(y-330)*.0145; steps.append((y,h,bool(l))); y+=h
        for y,h,l in steps:
            w=s.edge(y); a,b=int(320-w),int(320+w); y0,y1=int(round(y)),int(round(y+h)); near=np.clip(1-(y-330)/270.,0,1); k=1 if near>.6 else 0
            if l:
                s.rect(a-6,y0,b+6,y1,PV[4]); s.rect(a-6,y0,b+6,y0+1,PV[6]); s.rect(a-6,y1-2,b+6,y1,PV[2]); 
                for x in range(a,b,max(10,int(w*.16))): s.rect(x+(y0*3)%9,y0+2,x+1+(y0*3)%9,y1-2,PV[3])
                cy=(y0+y1)/2; m=(np.abs(np.hypot((X-320)/(w*.32),(Y-cy)/((y1-y0)*.36))-1)<.16); s.put(m,PV[3])
            else:
                t=max(1,int((y1-y0)*.45)); s.rect(a,y0,b,y0+t,PV[4+k*0]); s.rect(a,y0,b,y0+1,PV[5+ (near>.5)]); s.rect(a,y0+t,b,y1,PV[2]); s.rect(a,y1-1,b,y1,PV[1]) if y1-y0>3 else None
                for _ in range(int(w*.10)): x=r.randint(a,b); s.rect(x,y0,x+r.randint(2,3+int(w*.04)),y0+t,PV[5] if r.rand()<.4 else PV[3])
                if r.rand()<.55: x=r.randint(a,b-8); s.rect(x,y0,x+r.randint(3,9),y1,PV[1])
            # the runner of light that falls out of the gate
            lw=w*.30; f=near
            if f>0: m=(Y>=y0)&(Y<y1)&(np.abs(X-320)<lw+BAY*w*.16); s.o[m]=(s.o*(1-.42*f)+LV[3]*.42*f)[m]
        for y,h,l in steps:                                            # low walls along both sides
            w=s.edge(y); y0,y1=int(round(y)),int(round(y+h)); t=3+(y-330)*.034; up=4+(y-330)*.055
            for sx in(-1,1):
                a,b=sorted((320+sx*w,320+sx*(w+t))); s.rect(a,y0-up,b,y1,PV[2 if sx<0 else 3]); s.rect(a,y0-up,b,y0-up+max(1,h*.4),PV[5]); s.rect(a,y1-1,b,y1,PV[1])
                out=(a-2-t*.4,a) if sx<0 else (b,b+2+t*.4); s.rect(out[0],y0-up*.4,out[1],y1+up,RK[1])
        for a,b in LAND:                                               # posts with fire on every landing
            for yy in((b,) if a==330 else (a,b)):
                w=s.edge(yy); k=.55+(yy-330)*.0040
                for sx in(-1,1):
                    x=320+sx*(w+4*k+2); hh,ww=30*k,8*k; s.rect(x-ww-2*k,yy-3*k,x+ww+2*k,yy+3*k,PV[1]); s.rect(x-ww,yy-hh,x+ww,yy,PV[2]); s.rect(x-ww,yy-hh,x-ww+3*k,yy,PV[4]); s.rect(x+ww-3*k,yy-hh,x+ww,yy,PV[1]); s.rect(x-ww-2*k,yy-hh-3*k,x+ww+2*k,yy-hh,PV[5]); s.rect(x-ww-2*k,yy-hh-3*k,x+ww+2*k,yy-hh-3*k+1,PV[6]); s.rect(x-4*k,yy-hh*.78,x+4*k,yy-hh*.26,RK[0]); s.rect(x-3*k,yy-hh*.74,x+3*k,yy-hh*.30,LV[2]); s.rect(x-1.6*k,yy-hh*.66,x+1.6*k,yy-hh*.32,LV[4]); s.flame(x,int(yy-hh-3*k),11*k,20*k,yy+sx); s.halo(x,yy-hh,34*k+10,.55)
    def shade(s):
        """further down it gets darker; the light comes from above"""
        f=np.clip((Y-430)/330.,0,1)*.62; f=np.floor(f*7+(BAY-.5))/7; f=np.clip(f,0,1)[...,None]; s.o[:]=s.o*(1-f)+(s.o*.30+hx('1a1030')*.8)*f*.85+0*f
        e=np.clip((np.abs(X-320)-210)/130.,0,1)*.35; e=np.clip(np.floor(e*6+(BAY-.5))/6,0,1)[...,None]; s.o[:]=s.o*(1-e)+hx('120b22')*e
    def front(s,hero):
        """the ledge he stands on, black against the fire"""
        r=np.random.RandomState(31); 
        for x in range(0,W,3):
            d=abs(x-320); t=722-max(0,(d-120))*.34-(18 if d>235 else 0)+4*math.sin(x*.09)+r.randint(-2,3); s.rect(x,t,x+3,H,hx('0d0817')); s.rect(x,t,x+3,t+2,hx('8a4a4a') if d<190 else hx('5a3040')); s.rect(x,t+2,x+3,t+4,hx('33203a'))
        for x,h,w in((20,196,34),(50,150,26),(76,92,20),(100,48,16),(622,214,36),(590,160,26),(566,98,20),(542,50,16)):
            t=722-h; a,b=int(x-w/2),int(x+w/2); s.rect(a,t,b,H,hx('0f0919')); s.rect(a,t,b,t+5,hx('3a2238')); s.rect(a,t,b,t+1,hx('b06048')); lit=(X>=(b-4 if x<320 else a))&(X<(b if x<320 else a+4))&(Y>t+1); f=np.clip(1-(Y-t)/(h*.75),0,1); q=lit&(BAY<f); s.o[q]=hx('8a4040'); s.rect((a if x<320 else b-1),t+5,(a+1 if x<320 else b),H,hx('241432'))
        h,w=hero.shape[:2]; x0,y0=320-int(w*.5),734-h; m=hero[...,3]>0; z=s.o[y0:y0+h,x0:x0+w]; z[m]=hero[...,:3][m].astype(float); up=m&~np.roll(m,2,0); z[up]=hx('d9784a')
    def sparks(s,ph=0.,n=150):
        r=np.random.RandomState(8)
        for i in range(n): x=(r.randint(W)+int(6*math.sin(ph+i)))%W; y=int(r.randint(40,H)-ph*3)%H; k=1+(r.rand()<.25); s.rect(x,y,x+k,y+k,LV[2+r.randint(3)])
def hero():
    import json; D='/home/claude/proj/Game/assets/characters/player_blackcloak/'; j=json.load(open(D+'player.json')); w,h=j['frame']; r=list(j['anchors']).index('idle_up'); a=np.array(Image.open(D+'player.png').convert('RGBA'))[r*h+10:r*h+h-2,:w]; a=a[:, 160//2-78:160//2+78]; return np.repeat(np.repeat(a,2,0),2,1)
UP=90
def picture(ph=0.):
    """the sky and the mountain are drawn on their own, so that the castle can stand lower in front of them"""
    b=Shot(); b.sky(); b.mountain(ph); s=Shot(); s.o[:H-UP]=b.o[UP:]; s.cliffs(ph); s.castle(ph); s.stairs(); s.shade(); s.sparks(ph); s.front(hero()); return np.clip(np.concatenate([b.o[:UP],s.o]),0,255).astype(np.uint8)
if __name__=='__main__': Image.fromarray(picture()).save(sys.argv[1])
