"""Puts the fight together: arena, boss, player and fire. Writes the moving picture and the stills for the page."""
import sys,os,math,pickle; H_=os.path.dirname(os.path.abspath(__file__)); sys.argv=sys.argv[:1]; sys.path[:0]=['/tmp/hold',H_]
import numpy as np, cv2, json; from PIL import Image
import build_ashhelm as AH
G=AH.G; J=json.load(open(f'{G}/player_ashbound/player.json')); SHP=np.array(Image.open(f'{G}/player_ashhelm/player.png').convert('RGBA')); fr=lambda n,f:AH.frame_(SHP,J,n,f)
B=pickle.load(open('/home/claude/v/bossfight.pkl','rb')); M=np.array(Image.open('/home/claude/v/a4.png').convert('RGB')); X0,Y0,WW,HH2=1767-560,878-430,1120,710; BGR=M[Y0:Y0+HH2,X0:X0+WW].copy(); CX,CY=560,430; R1=(336*1.9*.90,178*1.9*.90); R2=(336*1.9*.46,178*1.9*.46)
hot=(BGR[...,0]>200)&(BGR[...,0].astype(int)-BGR[...,2]>90)
FL=['7a2430','c8401e','ff7a26','ffb84a','fff0a8']; FL=[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in FL]
def paste_(o,p,x,y):
    x,y=int(x),int(y); h,w=p.shape[:2]; a,b=max(0,-y),max(0,-x); c,d=min(h,o.shape[0]-y),min(w,o.shape[1]-x)
    if c>a and d>b: t=o[y+a:y+c,x+b:x+d]; q=p[a:c,b:d]; m=q[...,3]>0; t[m]=q[m][:,:3]
def flame(o,x,y,h,t,seed=0):
    """one tongue of fire, blocks of two pixels"""
    for k,col,wd in((1.,1,7),(.78,2,5),(.52,3,3),(.28,4,1.6)):
        H=h*k
        for j in range(0,int(H),2):
            u=j/max(1,H); w=wd*(1-u)**.7*(1.25-.5*abs(u-.3)); s=math.sin(t*.9+seed*1.7+u*4)*4*u; a=int((x+s-w)//2*2); b=int((x+s+w)//2*2+2); yy=int((y-j)//2*2); 
            if 0<=yy<o.shape[0]-2: o[yy:yy+2,max(0,a):max(0,b)]=FL[col]
def ring(o,R,t,p=1.,h=44,n=None,part=None):
    """fire on a ring of the floor. returns the front half, that has to be drawn over the people"""
    late=[]; n=n or (150 if R[0]>400 else 92)
    for w_,c in((13,1),(8,2),(3,3)): cv2.ellipse(o,(int(CX),int(CY)),(int(R[0]),int(R[1])),0,0,360*min(1,p),FL[c],max(1,int(w_*p)))
    for i in range(n):
        a=i/n*2*math.pi
        if part is not None and not part(a): continue
        q=h*p*(.72+.28*math.sin(t*1.1+i*2.3)); x=CX+math.cos(a)*R[0]; y=CY+math.sin(a)*R[1]; (late.append((x,y,q,i)) if y>CY+20 else flame(o,x,y,q,t,i))
    return late
def warn(o,R,t):
    for i in range(110):
        a=i/110*2*math.pi; x=int(CX+math.cos(a)*R[0])//2*2; y=int(CY+math.sin(a)*R[1])//2*2; c=FL[2] if (i+t)%4<2 else FL[1]; o[y-2:y+2,x-3:x+5]=c
BAY=np.repeat(np.repeat(np.tile(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.+1/32,(HH2//8+1,WW//8+1)),2,0),2,1)[:HH2,:WW].astype(np.float32)
def lit(o,L,dark):
    """the arena gets darker, the fire lights it"""
    f=np.zeros((HH2//8+1,WW//8+1),np.float32)
    for x,y,r,a in L: cv2.circle(f,(int(x/8),int(y/8)),max(1,int(r/8)),float(a),-1)
    f=cv2.GaussianBlur(f,(0,0),11); f=cv2.resize(f,(WW,HH2)); f=np.floor(np.clip(f,0,1)*26+BAY)/26; k=(1-dark*(1-np.clip(f*1.3,0,1)))[...,None]; z=o.astype(np.float32); z=np.where(hot[...,None],z,z*k); z+=f[...,None]*np.array((150,56,8),np.float32)*(.30+dark); return np.clip(z,0,255).astype(np.uint8)
def shade(o,x,y,w):
    m=np.zeros(o.shape[:2],np.uint8); cv2.ellipse(m,(int(x),int(y)),(int(w),int(w*.26)),0,0,360,1,-1); o[m>0]=(o[m>0]*.50+np.array((40,24,52))*.18).astype(np.uint8)
F_=[]
def shot(bk,bx,by,pn,pf,px,py,t,rings=(),front=(),cracks=(),rocks=(),arc=None,dark=0.,lift=0,flash=0,shake=0,swell=0.,soft=(),talk=None):
    o=BGR.copy(); L=[(bx,by-40-lift*.6,110,.22+.2*dark)]
    for R,p in rings: L+=[(CX+math.cos(a)*R[0],CY+math.sin(a)*R[1],34,.62*p) for a in np.arange(0,6.28,.16)]
    for pts,p in cracks: L+=[(x,y,24,.7*p) for x,y in pts[::3]]
    o=lit(o,L,dark)
    if swell and dark>.3:
        for j in range(9):                                       # the floor breaks open: lava in the cracks
            a=j/9*6.283+.35; q=line(CX+math.cos(a)*R2[0]*1.04,CY+math.sin(a)*R2[1]*1.04,CX+math.cos(a+.10)*R1[0]*.98,CY+math.sin(a+.10)*R1[1]*.98,14,j+3); q=[(int(u)//2*2,int(v)//2*2) for u,v in q]; [cv2.polylines(o,[np.array(q,np.int32)],False,FL[c],w_) for w_,c in((11,0),(7,1),(3,3 if (t//3+j)%3 else 4))]
    if swell: z=o[hot].astype(float); o[hot]=np.clip(z*(1+.12*swell*math.sin(t*.6))+10*swell,0,255).astype(np.uint8)
    for R in soft: warn(o,R,t)
    late=[]; [late.extend(ring(o,R,t,p)) for R,p in rings]
    for pts,p in cracks:
        for i,(x,y) in enumerate(pts):
            o[int(y)//2*2-2:int(y)//2*2+4,int(x)//2*2-5:int(x)//2*2+7]=FL[1]; o[int(y)//2*2:int(y)//2*2+2,int(x)//2*2-3:int(x)//2*2+5]=FL[3]
    for x,y,k in rocks:
        shade(o,x,y,18+8*min(1,k)); 
        if .45<k<1:                                               # a burning feather of his wings
            yy=y-(1-k)*620; g=math.sin(k*26+x)*.5; u=np.array((math.sin(g),math.cos(g))); n_=np.array((u[1],-u[0])); p0=np.array((x,yy)); q_=lambda L,w,c:cv2.fillPoly(o,[np.array([p0-u*L,p0-u*L*.3+n_*w,p0+u*L*.6+n_*w*.7,p0+u*L,p0+u*L*.6-n_*w*.7,p0-u*L*.3-n_*w],np.int32)],c); q_(26,8,FL[0]); q_(24,6,FL[1]); q_(20,4,FL[2]); q_(12,2,FL[4]); flame(o,x,yy-22,24,t,1)
        if k>=1: [late.append((x+d*13,y+(d%2)*4,(38-abs(d)*7)*max(0,2-k),d+7)) for d in(-3,-2,-1,0,1,2,3)]
    items=[]; im=np.repeat(np.repeat(B[bk],1,0),1,1); items.append((by,lambda:(shade(o,bx,by-1,62-lift*.1),paste_(o,im,bx-150,by-208-lift))))
    p=fr(pn,pf); items.append((py,lambda:(shade(o,px,py-1,13),paste_(o,p,px-32,py-62))))
    late2=[l for l in late if l[1]<=min(by,py)]
    for x,y,q,i in late2: flame(o,x,y,q,t,i)
    if arc: 
        a0,a1,r,al=arc; z=o.copy(); pts=[(bx+math.cos(a)*r*1.,by-34+math.sin(a)*r*.52) for a in np.linspace(a0,a1,26)]; q=[(bx+math.cos(a)*r*(.70+.28*abs(i/25-.0)),by-34+math.sin(a)*r*.52*(.70+.28*abs(i/25))) for i,a in enumerate(np.linspace(a0,a1,26))]; cv2.fillPoly(z,[np.array(pts+q[::-1],np.int32)],FL[2]); cv2.polylines(z,[np.array(pts,np.int32)],False,FL[4],4); o=cv2.addWeighted(z,al,o,1-al,0)
    for y,f in sorted(items,key=lambda v:v[0]): f()
    for x,y,q,i in late:
        if y>min(by,py): flame(o,x,y,q,t,i)
    r=np.random.RandomState(t)
    for i in range(int(8+24*dark)): e=(i*97+7*t*(1+i%3))%HH2; x=(i*211+int(12*math.sin(t*.1+i)))%WW; o[HH2-1-e:HH2+1-e,x:x+2]=FL[2+i%3]
    if flash: o=np.clip(o.astype(float)*(1-flash)+np.array((255,214,150))*flash,0,255).astype(np.uint8)
    if shake: o=np.roll(o,(r.randint(-shake,shake+1)//2*2,r.randint(-shake,shake+1)//2*2),(0,1))
    F_.append(o[118:688,112:1008])
def line(x0,y0,x1,y1,n=26,seed=1): r=np.random.RandomState(seed); return [(x0+(x1-x0)*i/n+r.randint(-7,8),y0+(y1-y0)*i/n+r.randint(-4,5)) for i in range(n+1)]
def run():
    bx,by=560,372; t=0; S_={}
    idle=lambda i:('idle_up',i//6%4)
    for i in range(12): shot(f'st{i//4%4}',bx,by,'run_up',i%8,560,640-i*6,t); t+=1
    # 1 the overhead blow: three cracks
    for i,k in enumerate(('l0','l0','l1','l1','l2','h0','h0','h1','h0','h1','h0')): shot(k,bx,by,*idle(t),560,566,t); t+=1
    C_=[line(bx,by+24,bx+dx,by+230,30,s) for dx,s in((-250,1),(0,2),(250,3))]
    for i in range(16):
        k=('s0','s1','s1','s1')[min(3,i)]; k='s2' if i>9 else k; n=min(31,max(0,(i-1)*6)); px=560+min(70,i*12); f=[(c[max(0,n-12 if i>4 else 0):n],1.) for c in C_] if i else []; F0=dict(cracks=[(c[:n],max(0,1-i/16)) for c in C_] if i<14 else ()); shot(k,bx,by,'run_right' if i<6 else 'idle_up',i%8 if i<6 else 0,px,566,t,shake=6 if i in(1,2) else 0,flash=.25 if i==1 else 0,rocks=[(x,y,1.0+.06*(i-3-j*3)) for c in C_ for j,(x,y) in enumerate(c[6::8]) if 0<=i-2-j*2<8 and i-3-j*3>=0],**F0); i==6 and S_.__setitem__('slam',F_[-1]); t+=1
    # 2 the sweep
    for i,k in enumerate(('sd0','sd0','sd1','sd1','sd1','sd1')): shot(k,bx,by,'run_up',i,630-i*4,556-i*5,t); t+=1
    for i,k in enumerate(('sw0','sw1','sw2','sw2','sw2','sw3','sw3','sw3')): shot(k,bx,by,'run_down' if i<5 else 'idle_up',i%8 if i<5 else 0,606,530+min(5,i)*13,t,arc=(math.pi*1.02,[math.pi*.8,math.pi*.42,.06,.06,.06][min(4,i)],176,(.62,.70,.60,.36,.16)[i]) if i<5 else None,shake=2 if i==2 else 0); i==2 and S_.__setitem__('sweep',F_[-1]); t+=1
    # 3 the sword in the floor: the rings of the arena burn, first the outer one, then the inner one
    for i in range(12): shot(f'pl{i//3%4}',bx,by,'attack_up' if i<6 else 'idle_up',min(3,i//2) if i<6 else 0,600,500 if i<8 else 520,t,soft=(R1,) if i>3 else ()); t+=1
    for i in range(18): shot(f'pl{i//3%4}',bx,by,*idle(t),600,540,t,rings=((R1,min(1,i/4)),),soft=(R2,) if i>8 else (),dark=.25*min(1,i/6)); t+=1
    for i in range(16): p=max(0,1-i/5); shot(f'pl{i//3%4}',bx,by,'run_down' if i<3 else 'idle_up',i if i<3 else 0,600,540+min(3,i)*12,t,rings=((R1,p),(R2,min(1,i/4))) if p else ((R2,min(1,i/4)),),dark=.25); i==10 and S_.__setitem__('ring',F_[-1]); t+=1
    # half beaten: the light goes out, the lava comes up
    for i in range(20): shot(f'ro{i//2%4}',bx,by,*idle(t),600,580,t,dark=min(.5,.25+i*.03),shake=4 if i<14 else 0,flash=.5*max(0,1-i/4),swell=1.,rings=((R1,min(1,i/8)),)); i==11 and S_.__setitem__('roar',F_[-1]); t+=1
    for i in range(6): shot(f'rg{i//2%4}',bx,by,*idle(t),600,580,t,dark=.5,swell=1.,rings=((R1,1),)); t+=1
    # 4 he flies: only his shadow follows you
    for i in range(26): u=min(1,i/8); v=min(1,max(0,(i-8)/14)); shot(f'fl{i//2%4}',bx+30*v-60*math.sin(v*3.1),by+130*v,'run_left' if i<16 else 'run_right',i%8,600-min(i,15)*9+max(0,i-15)*3,580,t,dark=.5,swell=1.,rings=((R1,1),),lift=150*math.sin(u*1.57)+6*math.sin(i*.9),rocks=[(x,y,k) for x,y,k in((330,420,i*.04),(760,560,i*.04-.14),(820,380,i*.04-.05),(420,330,i*.04-.22),(640,610,i*.04-.30)) if 0<k<2]); i==19 and S_.__setitem__('leap',F_[-1]); t+=1
    for i in range(3): shot('lp',bx+30,by+130,'run_right',i,496+i*5,580,t,dark=.5,swell=1.,rings=((R1,1),),lift=150*(1-(i+1)/3.)); t+=1
    bx,by=590,502; w=lambda r:(r,r*.52)
    for i in range(16): shot('rs0' if i==0 else 'rs1' if i<9 else 'rs2',bx,by,'idle_right',0,470,580,t,dark=.5,swell=1.,rings=((R1,1),),shake=8 if i in(1,2,3) else 0,flash=.35 if i==1 else 0,rocks=[(x,y,k) for x,y,k in((250,470,.3+i*.06),(860,500,.2+i*.06),(780,360,.36+i*.06),(420,330,.1+i*.06))]); i==12 and S_.__setitem__('rain',F_[-1]); t+=1
    for i in range(12): shot('rs2',bx,by,'run_right' if i<5 else 'attack_right',i%8 if i<5 else min(3,(i-5)//2),min(520,470+i*11),560-min(5,i)*7,t,dark=.5,swell=1.,rings=((R1,1),),rocks=[(x,y,k) for x,y,k in((250,470,1.26+i*.06),(860,500,1.16+i*.06),(780,360,1.3+i*.06),(420,330,1.06+i*.06)) if k<2]); t+=1
    # the end: on his knees, the sword in the floor
    for i in range(26): shot('kn0' if i<3 else f'kn{1+i//5%2}',bx,by,'idle_right',i//6%4,500,540,t,dark=.5*(1-i/30),swell=1.,rings=((R1,max(0,1-i/12)),),shake=3 if i>17 else 0); t+=1
    return S_
if __name__=='__main__':
    print(sorted(J['anchors'])[:60]); S_=run(); pickle.dump(S_,open('/home/claude/v/bossstills.pkl','wb')); O='/mnt/user-data/outputs/level2/'; os.makedirs(O,exist_ok=True)
    q=Image.fromarray(np.concatenate([F_[i][::4,::4] for i in range(5,len(F_),12)],0)).quantize(110,method=Image.MEDIANCUT,dither=0); L=[Image.fromarray(f).quantize(palette=q,dither=0) for f in F_]; L[0].save(O+'5 The fight.gif',save_all=True,append_images=L[1:],duration=55,loop=0,optimize=False); print(len(F_),os.path.getsize(O+'5 The fight.gif')/1e6)
    k=[90,100,112,122,132,142,150,158,170]; w=Image.new('RGB',(1680,1065)); [w.paste(Image.fromarray(F_[min(len(F_)-1,i)]).resize((560,356)),(n%3*560,n//3*356)) for n,i in enumerate(k)]; w.save('/tmp/v2/gif.png')
