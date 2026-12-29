"""The garb of the old wanderer (mission 1 after King Gorath), after the fourth figure of the owner's character sheet: dark coat, blue mantle over one shoulder,
clasp, pale sleeves, blue cloth from the belt and the long bone key. Painted on every picture of the traveler; mantle and cloth swing. Reads player, writes player_wanderer."""
from build_ashcloak import *; from scipy import ndimage as ndi
NOKEY=bool(os.environ.get('NOKEY'))              # after the key flew into the lava (secret quest): the same garb without it
D_=f'{G}/player_wanderer'+('_nokey' if NOKEY else '')
BL=C('4c4a69','69688b','8685aa','a3a3c3','c3c1da'); CO=C('29223a','3a3148','4f445c','675a72','827489'); BN=C('86747c','b7a49e','dccabb','f4e9da'); PL=C('8f86a4','bab0c8','dcd4e2'); LE=C('3f3040','5e4a54','7c646a')
def frame(a,view,cl,first,vx,down,ph,sway):
    h,w=a.shape[:2]; o=a.copy(); on=a[...,3]>0; Y,X=np.mgrid[0:h,0:w]; rgb=a[...,:3].astype(float); l=(rgb*[.3,.59,.11]).sum(-1); r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]
    ys=np.where(on.any(1))[0]; top=ys[0]; hx=np.where(on[top:top+14])[1].mean(); ny=top+17.; side=view in('right','left'); d=1 if view=='right' else -1; bx=hx+(0 if side else .3)
    hz=Y<top+14; skin=on&(r>150)&(r-b>30)&(l>110); body=on&~hz&~skin; low=Y>top+45
    pale=body&(l>118)&~low; o[pale,:3]=np.stack([np.interp(l,[110,150,185,215],[CO[i][c] for i in(1,2,3,4)]) for c in range(3)],-1)[pale]
    mid=body&~pale&~low; o[mid,:3]=np.stack([np.interp(l,[25,55,85,118],[CO[i][c] for i in(0,1,2,3)]) for c in range(3)],-1)[mid]
    # pale puffed sleeves stay pale (they sit between shoulder and bracer)
    sl=pale&(np.abs(X-bx)>(3 if side else 5.4))&(Y>top+20)&(Y<top+28) if not side else pale&(Y>top+22)&(Y<top+27)&(np.abs(X-bx)<3.5)
    if not down: o[sl,:3]=np.stack([np.interp(l,[118,160,200],[PL[i][c] for i in(0,1,2)]) for c in range(3)],-1)[sl]
    # mantle behind: hangs from the far shoulder
    N=5; fy=61
    if side: us=np.linspace(-6.,1.5,N); an=np.array([(hx+u*d-d*1.5,ny+.4*i) for i,u in enumerate(us)]); rest=np.array([((-1.9+i*.42)*d,3.) for i in range(N)])
    elif view=='up': us=np.linspace(-8.6,6.4,N); an=np.array([(hx+u,ny+abs(u)*.16) for u in us]); rest=np.array([(u*.13,3.) for u in us])
    else: us=np.linspace(-10.6,-3.,N); an=np.array([(hx+u,ny+3-(i*.5)) for i,u in enumerate(us)]); rest=np.array([(-.75+i*.26,3.) for i in range(N)])
    if first: cl.start(an,rest/np.linalg.norm(rest,axis=1)[:,None])
    cl.step(an,(-vx*(d if side else 0)*.9,0 if side else -.05),rest,.62,.80,fy-2.); P=cl.p; q=cv(w,h); M=lambda p:pm(w,h,[tuple(x) for x in p],False); T=lambda p:[tuple(x) for x in p]
    base=(2,1,3,2) if view=='up' else (1,0,1,0)
    for i in range(N-1): ink(q,M(T(P[i])+T(P[i+1][::-1])),BL[base[i]])
    for i in range(N): ink(q,lm(w,h,T(P[i][1:]),1.,None,False),BL[(4 if view=='up' else 3) if i in(0,N-1) else 0 if i%2 else (3 if view=='up' else 1)])
    for i in range(N): e,e2=P[i][-1],P[i][-2]; ink(q,lm(w,h,[tuple(e2),tuple(e+(e-e2)*(.35 if i%2 else 0))],1.8,1.,False),BL[3 if i%2 else 4])
    z=cv(w,h)
    if view!='up': over(z,q)
    over(z,o); by=ny+11.5
    if not down:
        s1=sway
        if view=='down':
            dk=M([(bx-7.4,by),(bx+1,by),(bx+.6,by+13),(bx-2.4,by+16),(bx-4.6,by+13),(bx-7.4+s1*.5,by+16),(bx-8.4+s1*.5,by+12)]); ink(z,dk,CO[1]); ink(z,dk&((X-int(bx)+Y//6)%4==0),CO[2]); ink(z,dk&~np.roll(dk,-1,0),CO[3])
            sk=M([(bx-1.4,by-1),(bx+7.2,by-1),(bx+8.8+s1,by+9),(bx+9.6+s1,by+18),(bx+6.6+s1,by+16),(bx+5.4+s1,by+21),(bx+2.6+s1*.7,by+17),(bx+1.2,by+19),(bx+.4,by+9)]); ink(z,sk,BL[2]); fold=(X-int(bx)+(Y-int(by))//4)%5; ink(z,sk&(fold==0),BL[1]); ink(z,sk&(fold==3),BL[3]); ink(z,sk&~np.roll(sk,1,1),BL[4]); ink(z,sk&~np.roll(sk,-1,0),BL[3]); ink(z,sk&~np.roll(sk,-1,1),BL[0])
            [ink(z,em(w,h,bx+x+s1*.8,by+y,.8,.8)&sk,BL[4]) for x,y in((5.,12.),(6.4,10.6),(4.,14.),(6.6,13.6))]
            pd=M([(bx+5.6,ny-1),(bx+9.6,ny+1),(bx+10.8,ny+5.4),(bx+6.6,ny+5.4)]); ink(z,pd,CO[3]); ink(z,pd&(Y.astype(int)%2==int(ny)%2),CO[4]); ink(z,pd&~np.roll(pd,-1,1),CO[1])
        elif view=='up':
            sk=M([(bx-7,by-1),(bx+7,by-1),(bx+8.4+s1,by+15),(bx+4.4+s1,by+18),(bx+1,by+15),(bx-3,by+18.6),(bx-7.6+s1,by+15)]); ink(z,sk,CO[1]); fold=(X-int(bx)+30)%5; ink(z,sk&(fold==0),CO[0]); ink(z,sk&(fold==2),CO[2]); ink(z,sk&~np.roll(sk,-1,0),CO[3])
            s2=M([(bx+2,by-1),(bx+7.4,by-1),(bx+9.4+s1,by+16),(bx+6+s1,by+19),(bx+4,by+14)]); ink(z,s2,BL[2]); ink(z,s2&~np.roll(s2,1,1),BL[3]); ink(z,s2&~np.roll(s2,-1,0),BL[4])
        else:
            c=bx-d*.6; sk=M([(c-5,by-1),(c+5,by-1),(c+5.4+s1,by+13),(c+2.4+s1,by+17),(c-.6+s1,by+14),(c-3.4+s1,by+17.6),(c-6+s1,by+13)]); ink(z,sk,BL[2]); fold=(X-int(c)+(Y-int(by))//5+30)%4; ink(z,sk&(fold==0),BL[1]); ink(z,sk&(fold==2),BL[3]); ink(z,sk&((X-c)*d<-2.4),CO[1]); ink(z,sk&~np.roll(sk,-1,0),BL[4])
        bl=(np.abs(Y-by)<1.1)&(z[...,3]>0)&(np.abs(X-bx)<(5.4 if side else 7.4)); ink(z,bl,LE[1]); ink(z,bl&(Y<by),LE[2]); kx=bx+(d*3.2 if side else -.4); (view!='up') and ink(z,em(w,h,kx,by,1.4,1.2),BN[2])
        if view!='up' and not NOKEY:       # the key on the belt
            kx=bx+(d*1.4 if side else -3.4)+sway*.4; ink(z,lm(w,h,[(kx,by+3.4),(kx+sway*.3,by+13)],1.2,None,False),BN[2]); ink(z,em(w,h,kx+.1,by+2.4,1.9,1.9)&~em(w,h,kx+.1,by+2.4,.8,.8),BN[1]); ink(z,lm(w,h,[(kx,by+11),(kx+1.6,by+11)],1.,None,False),BN[1]); ink(z,lm(w,h,[(kx,by+13),(kx+1.6,by+13)],1.,None,False),BN[3])
    # hands and bracers come out over the cloth
    hs=skin&(Y>top+17); near=ndi.binary_dilation(hs,np.ones((3,3)),2)&on&~hs&(Y<(np.where(hs)[0].max() if hs.any() else 0)-1)&(~hz); 
    if view!='up' or True: 
        z[near]=o[near]; ink(z,near&(l<118)&(np.abs(X-bx)>(2 if side else 5)),LE[1]); z[hs]=a[hs]
    if view=='up': over(z,q); far=np.abs(X-bx)>8.4; z[hs&far]=a[hs&far]; z[near&far]=o[near&far]
    # the mantle over one shoulder
    cx=hx-(d*1. if side else 0)
    if view=='down': col=[(cx-5.4,ny-3.4),(cx+5,ny-3.4),(cx+7.4,ny-.4),(cx+4,ny+2.6),(cx-.4,ny+5.4),(cx-4.4,ny+8.8),(cx-6.8,ny+7.6),(cx-8.4,ny+11.4),(cx-10.4,ny+8.6),(cx-11.8,ny+11.4),(cx-11.4,ny+4),(cx-9,ny-.4)]
    elif view=='up': col=[(cx-5,ny-3.4),(cx+5,ny-3.4),(cx+8.6,ny),(cx+9.6,ny+4),(cx+5,ny+5),(cx+1,ny+8),(cx-3,ny+6),(cx-7,ny+9),(cx-10.4,ny+5),(cx-9.4,ny)]
    else: col=[(cx-4.6,ny-3.4),(cx+4.6,ny-3.4),(cx+5.6*1.,ny),(cx+d*4.6,ny+4),(cx+d*1,ny+3),(cx-d*3,ny+8),(cx-d*5.4,ny+6.4),(cx-d*7.4,ny+9.4),(cx-d*7.2,ny+2),(cx-5.6,ny)] if d>0 else [(cx+4.6,ny-3.4),(cx-4.6,ny-3.4),(cx-5.6,ny),(cx-4.6,ny+4),(cx-1,ny+3),(cx+3,ny+8),(cx+5.4,ny+6.4),(cx+7.4,ny+9.4),(cx+7.2,ny+2),(cx+5.6,ny)]
    m=M(col); ink(z,m,BL[2]); dg=(Y*2+(X if view!='up' else np.abs(X-cx)).astype(int)*(1 if not side else d)+60).astype(int)%7; ink(z,m&(dg==0),BL[0]); ink(z,m&(dg==1),BL[1]); ink(z,m&((dg==4)|(dg==5)),BL[3]); ink(z,m&~np.roll(m,1,0),BL[4]); ink(z,m&~np.roll(m,-1,0),BL[4 if view!='up' else 3]); ink(z,m&~np.roll(m,-1,1)&(X>cx),BL[1])
    if view!='up':
        kx=cx+(d*3.6 if side else 5.2); ink(z,lm(w,h,[(kx+.2,ny+2),(kx+.2,ny+8.4)],1.7,None,False),BN[1]); ink(z,lm(w,h,[(kx-.4,ny+2),(kx-.4,ny+8)],1.,None,False),BN[3]); ink(z,em(w,h,kx,ny+.4,2.5,2.5),BN[2]); ink(z,em(w,h,kx,ny+.4,1.1,1.1),LE[0]); ink(z,em(w,h,kx-1,ny-1,.8,.8),BN[3])
    hd=on&(Y<ny-1)&(np.abs(X-hx)<11)&(hz|skin); z[hd]=a[hd]; return z
import lean_kit
SHEET=os.environ.get('SHEET','player')        # free = the pictures without arms
if __name__=='__main__':
    from scipy import ndimage as ndi
    a=np.array(Image.open(f'{S_}/{SHEET}.png').convert('RGBA')); j=json.load(open(f'{S_}/player.json')); a=lean_kit.straight(a,j); w,h=j['frame']; o=np.zeros_like(a); VX=dict(idle=.25,walk=1.7,run=3.1,attack=1.4,heavy=1.7,light=1.5,cast=1.8,hurt=2.5,down=0.)
    for r,n in enumerate(j['anchors']):
        mv,v=n.rsplit('_',1); cnt=len(j['anchors'][n]); cl=Cloth(5,6,np.array([6.,6.6,5.4,6.2,5.])); loop=mv in('idle','walk','run')
        for i in range(cnt*(4 if loop else 1)+(0 if loop else 6)):
            f=i%cnt if loop else max(0,i-6); sw=dict(idle=.4,walk=1.2,run=2.).get(mv,.8)*math.sin(2*math.pi*f/cnt)-(VX[mv]*.8*(1 if v=='right' else -1) if v in('right','left') else 0)
            o[r*h:r*h+h,f*w:f*w+w]=frame(a[r*h:r*h+h,f*w:f*w+w],v,cl,i==0,VX[mv]+(.5*math.sin(i*1.6) if mv!='down' else 0),mv=='down',i,sw)
    o=lean_kit.bend(o,j); os.makedirs(D_,exist_ok=True); Image.fromarray(o).save(f'{D_}/{SHEET}.png'); shutil.copy(f'{S_}/player.json',D_); open(f'{D_}/{SHEET}_frames.tres','w').write(open(f'{S_}/{SHEET}_frames.tres').read().replace('characters/player/',f'characters/{os.path.basename(D_)}/'))
    if os.path.isdir('/tmp/wd'):
        N=list(j['anchors']); W_=[('idle_down',0),('walk_down',2),('walk_down',5),('idle_right',0),('walk_right',1),('walk_right',4),('idle_up',0),('walk_up',2),('idle_left',0),('walk_left',2),('run_right',1),('run_right',5),('run_left',2),('run_down',2),('run_up',3),('attack_down',2),('attack_right',1),('cast_down',1),('hurt_down',0),('down_down',2),('down_right',2),('attack_up',1),('cast_right',1),('attack_left',2)]
        q=cv(w*8,h*3); q[:]=(84,82,110,255); [over(q,o[N.index(n)*h:N.index(n)*h+h,f*w:f*w+w],i%8*w,i//8*h) for i,(n,f) in enumerate(W_)]; Image.fromarray(q[...,:3]).resize((w*8*4,h*3*4),0).save('/tmp/wd/wand.png')
