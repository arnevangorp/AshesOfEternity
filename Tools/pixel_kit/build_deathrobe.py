"""The final form: the robe of Death on the traveler (sixth figure of the owner's character sheet). Same movements as always; hood, layered mantle, robe with
the long front band and a torn cape in three layers are painted on every single picture. Reads player, writes player_death."""
from build_ashcloak import *
RB=C('1c1624','2d2435','42354d','5b4b63','786679','968293'); LI=C('6a5578','8a7098','ab90b6','c8b2cc'); TR=C('6f5f68','9a8584','c2ada3','e6d6c8','fff6ea')
D_=f'{G}/player_death'
def dark(a):
    o=a.copy(); rgb=a[...,:3].astype(float); l=(rgb*[.3,.59,.11]).sum(-1); r,b=rgb[...,0],rgb[...,2]; on=a[...,3]>0; Y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]; ys=np.where(on.any(1))[0]; top=ys[0]; hz=Y<top+16; skin=on&(r>150)&(r-b>30)&(l>110); hair=on&hz&~skin; m=on&~skin&~hz
    boot=m&(Y>top+48); o[m,:3]=np.stack([np.interp(l,[20,60,95,130,190],[RB[i][c] for i in range(5)]) for c in range(3)],-1)[m]; o[boot,:3]=np.stack([np.interp(l,[20,70,120],[TR[0][c]*f for f in(.55,.9,1.3)]) for c in range(3)],-1)[boot]
    hc=C('2c2440','4a3f68','6d6192','9a90ba'); hh=hair&(l>70); o[hh,:3]=np.stack([np.interp(l,[70,120,170,215],[hc[i][c] for i in range(4)]) for c in range(3)],-1)[hh]; return o,top,skin
HF=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hero_figures.npz'))      # cut from his character sheet by extract_hero.py
def small(view):
    """the figure of the sheet at the size of the game; its back is painted in the same outline"""
    t=HF['small'].copy(); on=t[...,3]>0; h,w=on.shape; Y,X=np.mgrid[0:h,0:w]; r,b=t[...,0].astype(int),t[...,2].astype(int); skin=on&(r>200)&(r-b>25); f=skin&(Y<17); fx=int(round(np.where(f)[1].mean())); hands=skin&(Y>28); hz=ndi.binary_dilation(hands,np.ones((3,3)))&on&(r-b>5); ink(t,hz|hands,RB[1])
    if view=='down':
        for sg in(-1,1): ink(t,(X==fx+sg*2)&(Y==10),C('2a2342')[0]); ink(t,(X==fx+sg*2)&(Y==11),C('5c5a9c')[0]); ink(t,(X==fx+sg*3)&(Y==10),C('2a2342')[0]); ink(t,(X==fx+sg*3)&(Y==11),C('c9c4e6')[0])
        return t,fx
    cx=fx; e0=np.array([np.where(on[y])[0].min() if on[y].any() else 0 for y in range(h)]); e1=np.array([np.where(on[y])[0].max() if on[y].any() else 0 for y in range(h)])
    hd=on&(Y<18)&(X>e0[:,None])&(X<e1[:,None]); ink(t,hd,RB[2]); ink(t,hd&(X>cx+3),RB[1]); ink(t,hd&(X<cx-4),RB[3]); ink(t,hd&(np.abs(X-cx)<1)&(Y>3),RB[0]); ink(t,hd&((X*3+Y*2)%11==0)&(Y>3),RB[3]); q=hd&(np.abs(Y-16-(np.abs(X-cx)<4))<1); ink(t,q,TR[1])
    bd=on&(Y>=18)&(X>e0[:,None]+3)&(X<e1[:,None]-3)&(Y<58); fold=np.array([2,1,1,2,3,2,1,0,1,2,2,1]); ink(t,bd,RB[1]); 
    for k in range(4): ink(t,bd&(fold[(X-cx+24+(Y>38)*(X>cx))%12]==k),RB[k])
    for y0,am,c in((22,3,TR[1]),(27,4,TR[0]),(40,5,LI[0])): z=y0+np.abs((X-cx+30)%6-3)*am/3.; ink(t,bd&(np.abs(Y-z)<.6),c); ink(t,bd&(Y>z)&(Y<z+2.2)&(Y<40),RB[0])
    fill=(Y>=52)&(Y<59)&(X>cx-9)&(X<cx+9)&(((X-cx+20)%4>0)|(Y<57)); ink(t,fill,RB[1]); ink(t,fill&((X-cx+20)%4==2),RB[2]); ink(t,fill&(Y>=57),LI[0]); W_,H_=w,h
    for L_ in([(cx,31),(cx,49)],[(cx,42),(cx-5,36),(cx-5,33)],[(cx,42),(cx+5,36),(cx+5,33)],[(cx,37),(cx-3,33)],[(cx,37),(cx+3,33)],[(cx,48),(cx-3,45)],[(cx,48),(cx+3,45)]): ink(t,lm(W_,H_,[(x+.5,y) for x,y in L_],1.,None,False)&bd,TR[2])
    return t,fx
SM={v:small(v) for v in('down','up')}
def hands_(a,skin,an):
    h,w=skin.shape; Y,X=np.mgrid[0:h,0:w]; m=np.zeros_like(skin)
    for k in an: m|=(X-(32+an[k][0]))**2+(Y-(62+an[k][1]))**2<12
    return m&skin
def straight(a,view,i,vx,down,loop,an):
    """front and back: the figure of the sheet, its cloth moves, legs and hands are those of the movement"""
    h,w=a.shape[:2]; o,top,skin=dark(a); on=a[...,3]>0; Y,X=np.mgrid[0:h,0:w]; hx=np.where(on[top:top+14])[1].mean(); t,fx=SM[view]; H_,W_=t.shape[:2]; q=cv(w,h); z=cv(w,h); fy=62; ph=i*2*math.pi/loop; ys=[]
    for y in range(h):      # which row of the figure lies on this row of the picture
        ys.append(-1 if y<top-4 else y-(top-4) if y<top+16 else 20+(y-top-16)*(40.)/max(1,fy-(top+16)))
    amp=.7+vx*.75
    for y in range(h):
        r=ys[y]
        if r<0 or r>=H_-1e-6: continue
        r=int(r); 
        if view=='down' and r>=54 and not down: row=t[r].copy(); g=(row[:,0].astype(int)>105)&(row[:,0].astype(int)-row[:,2]>8); row[g]=0
        else: row=t[r]
        if r>=58 and view=='down' and not down: continue
        k=max(0,(r-20)/40.)
        for x in np.where(row[:,3]>0)[0]:
            u=(x-fx); sd=np.sign(u)*(1 if abs(u)>6 else 0); s_=amp*k*(math.sin(ph-k*3.2+u*.05)*1.1+sd*vx*.42); X_=int(round(hx+u+s_)); 
            if 0<=X_<w: q[y,X_]=row[x]; 
            if sd and abs(s_)>.6 and 0<=X_-int(sd)<w and q[y,X_-int(sd),3]==0: q[y,X_-int(sd)]=(*RB[1].astype(int),255)
    for y in range(top+14,h):
        c_=np.where(q[y,:,3]>0)[0]
        if len(c_) and ys[y]<56: g=np.arange(c_[0],c_[-1]); g=g[q[y,g,3]==0]; q[y,g]=(*RB[1].astype(int),255)
    legs=on&(Y>=top+47)&(not down)
    if view=='up': z[legs]=o[legs]; over(z,q)
    else: lg=cv(w,h); lg[legs]=o[legs]; back=q.copy(); front=q.copy(); rr=np.array([v if v>=0 else 0 for v in ys]); low=(rr>=53)[:,None]&(np.abs(X-hx)<9); front[low]=0; over(z,back); over(z,lg); over(z,front)
    hs=hands_(a,skin,an)&((np.abs(X-hx)>9)|(view=='down'))
    lim=np.where(hs)[0].max() if hs.any() else 0; sl=ndi.binary_dilation(hs,np.ones((3,3)),2)&on&~hs&(Y<=lim-1)&(np.abs(X-hx)>4)&(~skin); z[sl]=o[sl]; ink(z,sl&ndi.binary_dilation(hs,iterations=1)&(Y<lim),TR[1]); z[hs]=o[hs]; return z
def frame(a,view,cl,first,vx,down,hp_):
    h,w=a.shape[:2]; o,top,skin=dark(a); on=a[...,3]>0; Y,X=np.mgrid[0:h,0:w]; hx=np.where(on[top:top+14])[1].mean(); ny=top+18.; fy=61; side=view in('right','left'); d=1 if view=='right' else -1; N=7
    if side: us=np.linspace(-7.5,3.5,N); an=np.array([(hx+u*d-d*1.5,ny+.4*i) for i,u in enumerate(us)]); rest=np.array([((-2.4+i*.40)*d,3.) for i in range(N)])
    else: us=np.linspace(-9.,9.,N); an=np.array([(hx+u,ny+abs(u)*.16) for u in us]); rest=np.array([(u*.21,3.) for u in us])
    if first: cl.start(an,rest/np.linalg.norm(rest,axis=1)[:,None])
    cl.step(an,(-vx*.62*(d if side else 0),0 if side else -.05),rest,.62,.80,fy-.6); P=cl.p; q=cv(w,h); M=lambda p:pm(w,h,p,False); Ln=lambda p,a_,b_=None:lm(w,h,p,a_,b_,False); T=lambda p:[tuple(x) for x in p]
    base=(2,3,2,3,2,3) if view=='up' else (1,2,1,1,2,1)
    for i in range(N-1): ink(q,M(T(P[i])+T(P[i+1][::-1])),RB[base[i]])
    for i in range(N): ink(q,Ln(T(P[i][1:]),1.),RB[(4 if view=='up' else 3) if i in(0,N-1) else 0 if i%2 else 1])
    # three layers of torn ends, pale at the tips
    for lev,(row,ln) in enumerate(((2,3.4),(4,4.2),(5,5.4))):
        for i in range(N):
            if (side and i>1 and lev<2) or (view!='up' and not side and 1<i<N-2 and lev<2): continue
            e=P[i][row].copy(); dr=P[i][row]-P[i][row-1]; dr=dr/max(.1,np.linalg.norm(dr)); out=np.array([(.55 if i>=N/2 else -.55) if not side else -d*.5,0]); f=(i+lev)%2; t0=e-dr*1.; t1=e+(dr+out*.55)*ln*(.55 if f else 1.); t1[1]=min(t1[1],fy)
            if lev==2: t0,t1=e-dr*4.6,e+out*(1.2 if not f else .3)
            ink(q,Ln([tuple(t0),tuple(t1)],2.4,1.),(RB[3] if f and side else LI[(1,0,2)[lev] if f else (2,1,1)[lev]])); ink(q,Ln([tuple((t0+t1)/2),tuple(t1)],1.),LI[(1 if side else 2) if f else 3])
    z=cv(w,h); 
    if view!='up': over(z,q)
    over(z,o)
    ft=np.where(on[min(h-1,fy-2)])[0]; wy=ny+13
    if not down:
        if view!='up':      # robe over the legs, open in front
            b0,b1=((ft.min()-.5,ft.max()+1.5) if len(ft) else (hx-7,hx+7)); b0=max(b0,hx-12); b1=min(b1,hx+12); W=5.6 if side else 7.; c=hx+(d*.3 if side else 0); by=56.5
            L_=[(c-W,wy),(c+W,wy),(max(b1,c+W),by-2),(b1-1.5,by+1),((b1+c)/2+1,by-2.5),(c+1.5,by-5),(c-1.5,by-5),((b0+c)/2-1,by-2),(b0+1.5,by+1),(min(b0,c-W),by-2)]; m=M(L_); ink(z,m,RB[1]); ink(z,m&((X-int(c)+Y//5)%5==0),RB[2]); ink(z,m&~np.roll(m,-1,0),TR[1]); ink(z,m&~np.roll(m,-2,0)&np.roll(m,-1,0),RB[3])
            s_=.6 if side else 1; xb=c+(d*2.4 if side else 0); ink(z,Ln([(c-W*.8,wy+4),(b0+2.4,by-3)],1.),TR[0]); ink(z,Ln([(c+W*.8,wy+4),(b1-2.4,by-3)],1.),TR[0])
            band=M([(xb-1.8*s_,wy),(xb+1.8*s_,wy),(xb+1.8*s_,by-5),(xb,by-1.6),(xb-1.8*s_,by-5)]); ink(z,band,RB[3]); ink(z,band&(~np.roll(band,1,1)|~np.roll(band,-1,1)),TR[1]); [ink(z,em(w,h,xb+.2,wy+y,.8,.8),TR[4]) for y in(4,7,9.5)]
            ink(z,m&(np.abs(Y-wy-.5)<1.2),RB[4]); ink(z,em(w,h,xb+.2,wy+.8,1.7,1.5),TR[3]); ink(z,em(w,h,xb+.2,wy+.8,.7,.6),RB[0])
            if not side: ink(z,Ln([(xb-3.4,wy+2),(xb-3.4,wy+10)],1.),TR[1]); ink(z,em(w,h,xb-3.4,wy+3.4,1.5,1.5)&~em(w,h,xb-3.4,wy+3.4,.7,.7),TR[2])
        # hands and sleeves come out over the robe
        hs=hands_(a,skin,hp_); bare=skin&(Y>top+19)&~hs; ink(o,bare,RB[1]); ink(z,bare&(np.abs(X-hx)>4),RB[2]); sl=ndi.binary_dilation(hs,np.ones((3,3)),2)&on&~hs&(Y<=(np.where(hs)[0].max() if hs.any() else 0))
        if view!='up': z[sl]=o[sl]; ink(z,sl&~np.roll(sl,-1,0)&ndi.binary_dilation(hs,iterations=1),TR[1]); z[hs]=o[hs]
    if view=='up':
        over(z,q); z[skin&(Y>top+19)&(np.abs(X-hx)>8)]=o[skin&(Y>top+19)&(np.abs(X-hx)>8)]
        if not down:
            pt=lambda k,u:tuple(P[3][k]+(P[4][k]-P[3][k])*u); [ink(q,Ln(L__,1.1),TR[2]) for L__ in()]; [ink(z,Ln(L__,1.),TR[2]) for L__ in([pt(1,0),pt(4,0)],[pt(3,0),pt(2,-.9),pt(1,-1.)],[pt(3,0),pt(2,.9),pt(1,1.)],[pt(4,0),pt(3,-.7)],[pt(4,0),pt(3,.7)])]
    # mantle in two torn layers
    cx=hx-(d*1.2 if side else 0); W=8. if side else 11.4
    for (y0,sc,k) in((3.6,1.,(1,2)),(0.,.80,(2,3))):
        w_=W*sc; col=[(cx-w_*.55,ny-3+y0*.5),(cx+w_*.55,ny-3+y0*.5),(cx+w_,ny+2+y0),(cx+w_*1.12,ny+5+y0),(cx+w_*.72,ny+4+y0),(cx+w_*.62,ny+7+y0),(cx+w_*.3,ny+4.6+y0),(cx,ny+6.4+y0),(cx-w_*.3,ny+4.6+y0),(cx-w_*.62,ny+7+y0),(cx-w_*.72,ny+4+y0),(cx-w_*1.12,ny+5+y0),(cx-w_,ny+2+y0)]; m=M(col); ink(z,m,RB[k[0]]); ink(z,m&((X*2+Y)%7==0),RB[k[1]]); ink(z,m&~np.roll(m,-1,0),TR[1 if y0 else 2]); ink(z,m&~np.roll(m,1,0),RB[k[1]])
    if view!='up':
        kx=cx+(d*3.4 if side else 0); ink(z,Ln([(kx,ny+3),(kx,ny+9)],2.),TR[1]); ink(z,em(w,h,kx+.5,ny+2.5,2.5,2.5),TR[3]); ink(z,em(w,h,kx+.5,ny+2.5,1.5,1.5),RB[1]); ink(z,em(w,h,kx+.5,ny+2.5,.7,.7),TR[4])
    # hood
    if down: hy=top+8.
    else: hy=top+8.
    if view=='down': out=[(hx,top-3.4),(hx+4,top-1.8),(hx+8,top+2),(hx+10.4,top+8),(hx+11.6,top+13.4),(hx+8.6,top+16),(hx+4,top+18.4),(hx-3,top+18.4),(hx-7.6,top+16),(hx-10.6,top+13.4),(hx-9.4,top+8),(hx-7,top+2),(hx-3,top-1.8)]; inn=[(hx+.4,top+3.6),(hx+5,top+5.6),(hx+7.6,top+10),(hx+8,top+13.6),(hx+3.4,top+17),(hx-2.4,top+17),(hx-7,top+13.6),(hx-6.6,top+10),(hx-4,top+5.6)]
    elif view=='up': out=[(hx+.4,top-3.4),(hx+5,top-1.6),(hx+9,top+3),(hx+10.6,top+10),(hx+10,top+16),(hx+6,top+19),(hx-5,top+19),(hx-9.4,top+16),(hx-10,top+10),(hx-8.4,top+3),(hx-4,top-1.6)]; inn=None
    else: out=[(hx-d*1,top-3.6),(hx+d*3,top-2),(hx+d*5.4,top+2),(hx+d*7,top+7.4),(hx+d*8,top+13.4),(hx+d*5,top+16.4),(hx+d*3,top+18.6),(hx-d*6,top+18.6),(hx-d*9.6,top+14),(hx-d*8.8,top+7),(hx-d*5.6,top+.6)]; inn=[(hx+d*3.8,top+3.6),(hx+d*6.4,top+8),(hx+d*7.4,top+13),(hx+d*4.6,top+16),(hx-d*.4,top+15.4),(hx-d*1.4,top+11),(hx+d*.6,top+6.4)]
    m=M(out); keep=o.copy(); ink(z,m,RB[2]); ink(z,m&(X>hx+(4 if view!='left' else 99)),RB[1]); ink(z,m&~np.roll(m,1,0),RB[4]); ink(z,m&~np.roll(m,1,1)&(X<hx),RB[4]); ink(z,m&((X+Y*2)%9==0)&(Y>top),RB[3])
    if inn:
        i_=M(inn); rimm=ndi.binary_dilation(i_,np.ones((3,3)),1)&~i_&m; ink(z,rimm,TR[2]); ink(z,rimm&(X>hx+2),TR[1]); ink(z,i_,RB[0]); f_=i_&on&(Y<ny); z[f_]=keep[f_]; sh=i_&f_&~np.roll(i_,2,0); z[sh,:3]=(z[sh,:3]*.62).astype(np.uint8)
        if view=='down': ink(z,em(w,h,hx+.5,top+.6,1.4,1.4),TR[4]); [ink(z,em(w,h,hx+.5+u,top+2.6,.8,.9),TR[3]) for u in(-4,4)]
        else: ink(z,em(w,h,hx+d*4.4,top+.6,1.,1.),TR[4])
    else: ink(z,Ln([(hx+.4,top-1),(hx+.4,top+15)],1.),RB[0]); ink(z,m&~np.roll(m,-1,0),TR[1])
    return z
import lean_kit
SHEET=os.environ.get('SHEET','player')        # free = the pictures without arms
def build():
    a=np.array(Image.open(f'{S_}/{SHEET}.png').convert('RGBA')); j=json.load(open(f'{S_}/player.json')); a=lean_kit.straight(a,j); w,h=j['frame']; o=np.zeros_like(a); VX=dict(idle=.25,walk=1.7,run=3.1,attack=1.4,heavy=1.7,light=1.5,cast=1.8,hurt=2.5,down=0.)
    for r,n in enumerate(j['anchors']):
        mv,v=n.rsplit('_',1); cnt=len(j['anchors'][n]); cl=Cloth(7,6,np.array([6.6,7.1,6.8,7.2,6.8,7.0,6.6])); loop=mv in('idle','walk','run')
        for i in range(cnt*(4 if loop else 1)+(0 if loop else 6)):
            f=i%cnt if loop else max(0,i-6); A_=a[r*h:r*h+h,f*w:f*w+w]; z=straight(A_,v,f,VX[mv],mv=='down',cnt if loop else 8,j['anchors'][n][f]) if v in('down','up') else frame(A_,v,cl,i==0,VX[mv]+(.5*math.sin(i*1.6) if mv!='down' else 0),mv=='down',j['anchors'][n][f]); o[r*h:r*h+h,f*w:f*w+w]=z
    return a,j,lean_kit.bend(o,j)
if __name__=='__main__':
    a,j,o=build(); w,h=j['frame']; os.makedirs(D_,exist_ok=True); Image.fromarray(o).save(f'{D_}/{SHEET}.png'); shutil.copy(f'{S_}/player.json',D_); open(f'{D_}/{SHEET}_frames.tres','w').write(open(f'{S_}/{SHEET}_frames.tres').read().replace('characters/player/','characters/player_death/'))
    N=list(j['anchors']); q=cv(w*8,h*10); q[:]=(90,80,140,255); [over(q,o[N.index(n)*h:N.index(n)*h+h,:w*4],(i%2)*w*4,(i//2)*h) if 1 else 0 for i,n in enumerate(('idle_down','walk_down','walk_right','walk_up','run_right','run_down','attack_down','attack_right','idle_right','down_down'))]; Image.fromarray(big(q[:h*5],4)[...,:3]).save('/tmp/wd/dr.png')
