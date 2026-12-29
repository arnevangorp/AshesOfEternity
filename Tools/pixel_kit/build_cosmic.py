"""The Cosmic Cloak: what the Star Eater makes of your clothes for a moment, after the forge (and later on the third island for good).
A cloak cut out of the night sky, hung as cloth on every picture of the traveler. The small stars are written as a code in the colour:
(250,244,200+n) is the middle of star n, (61,43,120+n) the four pixels around it. shaders/actor.gdshader lets them flicker once in a while. Reads player, writes player_cosmic."""
from build_ashcloak import *
D_=f'{G}/player_cosmic'
N_=C('120d2a','1d1642','2c2163','3f2f8a','5a44b0','8468d4','b79cf0','e2d2ff'); GO=C('6a4a3c','a8784a','dcae66','f8dc9c'); MG=C('7a3a94','b055b0')
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
def body(a,cx):
    o=a.copy(); on=a[...,3]>0; rgb=a[...,:3].astype(float); l=(rgb*[.3,.59,.11]).sum(-1); r,b=rgb[...,0],rgb[...,2]; h,w=l.shape; Y,X=np.mgrid[0:h,0:w]; top=np.where(on.any(1))[0][0]; hz=Y<top+16; skin=on&(r>150)&(r-b>30)&(l>110); m=on&~skin&~hz
    o[m,:3]=np.stack([np.interp(l,[20,55,90,130,190,225],[N_[i][c] for i in(0,1,2,3,4,5)]) for c in range(3)],-1)[m]; boot=m&(Y>top+48); o[boot,:3]=np.stack([np.interp(l,[20,70,120],[N_[i][c] for i in(0,1,2)]) for c in range(3)],-1)[boot]; return o,top,on,skin
def night(q,mk,y0,y1,ph=0.):
    """deep blue above, violet below, a thin band of a far cloud through it"""
    h,w=mk.shape; Y,X=np.mgrid[0:h,0:w]; t=np.clip((Y-y0)/max(1,y1-y0),0,1)*2.6+.25+BAY[Y%4,X%4]*.8-.35; k=np.clip(np.floor(t),0,3).astype(int); band=np.abs(np.sin(X*.33+Y*.17+ph))*(.6+.4*np.sin(Y*.21+X*.1))
    for i in range(4): ink(q,mk&(k==i),N_[i])
    ink(q,mk&(band>.86)&(t>.8),MG[0]); ink(q,mk&(band>.95)&(t>1.2),MG[1])
def star(z,mk,x,y,n,big_):
    big_=big_ or n%3!=1
    h,w=mk.shape; x,y=int(round(x)),int(round(y))
    if not(1<=x<w-1 and 1<=y<h-1) or not mk[y,x]: return
    if big_:
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            if mk[y+b,x+a]: z[y+b,x+a]=(61,43,120+n,255)
    z[y,x]=(250,244,200+n,255)
STARS=[(0,1,.5,.2,0),(0,3,.4,.6,1),(1,2,.6,.3,0),(1,4,.3,.5,0),(2,1,.4,.8,1),(2,3,.7,.2,0),(3,2,.3,.4,1),(3,4,.5,.1,0),(4,1,.5,.6,0),(4,3,.6,.5,1),(0,4,.7,.7,0),(4,4,.4,.3,0),(2,4,.2,.8,0),(1,1,.8,.1,0),(3,1,.7,.6,0),(0,2,.3,.7,1),(4,2,.7,.2,1),(0,3,.8,.1,0),(4,4,.8,.8,1)]
def frame(a,view,cl,first,vx,down):
    h,w=a.shape[:2]; Y,X=np.mgrid[0:h,0:w]; on=a[...,3]>0; top=np.where(on.any(1))[0][0]; hx=np.where(on[top:top+14])[1].mean(); o,top,on,skin=body(a,hx); ny=top+18.; fy=61; side=view in('right','left'); d=1 if view=='right' else -1
    if side: us=np.linspace(-7.,3.,6); an=np.array([(hx+u*d-d*1.5,ny+.4*i) for i,u in enumerate(us)]); rest=np.array([((-2.3+i*.44)*d,3.) for i in range(6)])
    else: us=np.linspace(-9.8,9.8,6); an=np.array([(hx+u,ny+abs(u)*.18) for u in us]); rest=np.array([(u*.2,3.) for u in us])
    if first: cl.start(an,rest/np.linalg.norm(rest,axis=1)[:,None])
    cl.step(an,(-vx*(d if side else 0),0 if side else -.05),rest,.62,.80,fy-1.); P=cl.p; q=cv(w,h); T=lambda p:[tuple(x) for x in p]; M=lambda p:pm(w,h,T(p),False); full=np.zeros((h,w),bool)
    for i in range(5): full|=M(list(P[i])+list(P[i+1][::-1]))
    for i in range(6): e,e2=P[i][-1],P[i][-2]; full|=lm(w,h,T([e2,e+(e-e2)*(.25 if i%2 else -.05)]),1.9,1.,False)
    night(q,full,ny,ny+38,.3)
    for i in range(1,5): ink(q,lm(w,h,T(P[i][1:]),1.,None,False)&full,N_[0 if i%2 else (3 if view=='up' else 1)])
    hem=full&~np.roll(full,-1,0)&(Y>ny+20); ink(q,hem,N_[5]); ink(q,np.roll(hem,-1,0)&full&((X+Y)%2==0),N_[4])
    out=full&(~np.roll(full,1,1)|~np.roll(full,-1,1)); ink(q,out,N_[4]); ink(q,out&(Y>ny+26),N_[6])
    for n,(i,k,u,v,b) in enumerate(STARS):
        pt=(P[i][k]*(1-u)+P[i+1][k]*u)*(1-v)+(P[i][min(k+1,5)]*(1-u)+P[i+1][min(k+1,5)]*u)*v; star(q,full,pt[0],pt[1],n,b)
    if view=='up' and not down:         # the hole and its ring between the shoulders
        c=(P[2][2]+P[3][2])/2; R=em(w,h,c[0],c[1],5.6,4.8)&full; ink(q,R,GO[2]); ink(q,R&(Y>c[1]+1),GO[1]); ink(q,em(w,h,c[0],c[1],4.4,3.6),N_[5]); ink(q,em(w,h,c[0],c[1],3.,2.5),N_[0]); ink(q,lm(w,h,T([c-np.array([8.,-2.4]),c+np.array([8.,-2.4])]),1.,None,False)&full&~em(w,h,c[0],c[1],2.6,2.),GO[3])
    z=cv(w,h); head=on&(Y<top+17)
    if view=='up': over(z,o); over(z,q)
    else: over(z,q); over(z,o)
    # the short cape over the shoulders, open in the middle, gold along the edge
    cx=hx-(d*1.3 if side else 0)
    if view=='down': L=[[(cx-6,ny-2.4),(cx-.6,ny-1),(cx-1.4,ny+6),(cx-3.4,ny+11.6),(cx-7.4,ny+13),(cx-10.6,ny+10.4),(cx-10.4,ny+3)],[(cx+.6,ny-1),(cx+6,ny-2.4),(cx+10.4,ny+3),(cx+10.6,ny+10.4),(cx+7.4,ny+13),(cx+3.4,ny+11.6),(cx+1.4,ny+6)]]
    elif view=='up': L=[[(cx-6,ny-2.4),(cx+6,ny-2.4),(cx+10.4,ny+3),(cx+8,ny+5),(cx,ny+4),(cx-8,ny+5),(cx-10.4,ny+3)]]
    else: L=[[(cx-4.8,ny-2.6),(cx+4.8,ny-2.6),(cx+d*6.6 if d>0 else cx+5.8,ny+3),(cx+(5.4 if d>0 else 6.4),ny+(8 if d>0 else 11)),(cx,ny+12),(cx-(6.4 if d>0 else 5.4),ny+(11 if d>0 else 8)),(cx-(5.8 if d>0 else 6.6),ny+3)]]
    m=np.zeros((h,w),bool)
    for p in L: m|=M(np.array(p))
    keep=skin&(Y>top+17); ink(z,m&~keep,N_[1]); tmp=cv(w,h); night(tmp,m&~keep,ny-4,ny+20,1.7); over(z,tmp); lo=m&~np.roll(m,-1,0)&~keep; ink(z,lo&(Y>ny+4 if view!='up' else Y>ny+2),GO[2]); ink(z,m&~np.roll(m,1,0)&~keep,N_[5]); ink(z,m&~np.roll(m,1,1)&~keep&(Y>ny),N_[4])
    if view=='down': [ink(z,m&(X==int(round(cx+s)))&(Y<ny+9)&~keep,GO[2]) for s in(-1.6,1.4)]
    for n,(x,y,b) in enumerate({'down':[(-7.,5.,1),(7.4,8.,0),(5.,3.,0),(-4.4,9.,0)],'up':[(-5.,2.,0),(5.4,1.,1)]}.get(view,[(-d*2.4,3.,0),(d*2.2,6.6,1),(-d*3.4,8.,0)])): star(z,m&~keep,cx+x,ny+y,20+n,b)
    if view!='up':        # a few on the clothes as well
        for n,(x,y,b) in enumerate([(-3.,20.,1),(3.4,25.,0),(.6,17.,0),(-1.6,31.,0),(4.6,18.,1)] if not side else [(d*1.,18.,1),(-d*1.6,24.,0),(d*2.,28.,0)]):
            if ny+y<h-2 and (o[int(ny+y),int(round(hx+x)),3]>0) and not skin[int(ny+y),int(round(hx+x))]: star(z,on&~skin,hx+x,ny+y,30+n,b)
    if view!='up': kx=cx+(d*3.6 if side else 0); ink(z,em(w,h,kx+.3,ny+.6,2.6,2.6),GO[2]); ink(z,em(w,h,kx-.2,ny+.1,1.9,1.9),GO[3]); ink(z,em(w,h,kx+.3,ny+.6,1.5,1.5),N_[5]); ink(z,em(w,h,kx+.3,ny+.6,.8,.8),N_[0])
    hm=head&~((Y>ny-3)&(np.abs(X-hx)>6)); z[hm]=o[hm]; return z
import lean_kit
SHEET=os.environ.get('SHEET','player')        # free = the pictures without arms
if __name__=='__main__':
    a=np.array(Image.open(f'{S_}/{SHEET}.png').convert('RGBA')); j=json.load(open(f'{S_}/player.json')); a=lean_kit.straight(a,j); w,h=j['frame']; o=np.zeros_like(a); VX=dict(idle=.25,walk=1.7,run=3.1,attack=1.4,heavy=1.7,light=1.5,cast=1.8,hurt=2.5,down=0.)
    for r,n in enumerate(j['anchors']):
        mv,v=n.rsplit('_',1); cnt=len(j['anchors'][n]); cl=Cloth(6,6,np.array([6.3,7.0,6.6,7.1,6.5,6.7])); loop=mv in('idle','walk','run')
        for i in range(cnt*(4 if loop else 1)+(0 if loop else 6)):
            f=i%cnt if loop else max(0,i-6); o[r*h:r*h+h,f*w:f*w+w]=frame(a[r*h:r*h+h,f*w:f*w+w],v,cl,i==0,VX[mv]+(.5*math.sin(i*1.6) if mv!='down' else 0),mv=='down')
    o=lean_kit.bend(o,j); os.makedirs(D_,exist_ok=True); Image.fromarray(o).save(f'{D_}/{SHEET}.png'); shutil.copy(f'{S_}/player.json',D_); open(f'{D_}/{SHEET}_frames.tres','w').write(open(f'{S_}/{SHEET}_frames.tres').read().replace('characters/player/','characters/player_cosmic/'))
    if os.path.isdir('/tmp/wd'):
        N=list(j['anchors']); W_=[('idle_down',0),('walk_down',2),('idle_right',0),('walk_right',1),('run_right',4),('idle_up',0),('walk_up',2),('idle_left',0),('run_left',2),('cast_down',1),('hurt_down',0),('down_down',2)]
        q=cv(w*6,h*2); q[:]=(150,130,150,255); [over(q,o[N.index(n)*h:N.index(n)*h+h,f*w:f*w+w],i%6*w,i//6*h) for i,(n,f) in enumerate(W_)]; Image.fromarray(q[...,:3]).resize((w*6*5,h*2*5),0).save('/tmp/wd/cos.png')
