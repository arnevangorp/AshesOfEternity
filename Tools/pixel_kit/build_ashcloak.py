"""The Ash Cloak on the traveler (armor of the last fight, after the fifth figure of his concept sheet). Same movements as always; the torn
cloak is hung on every single picture as cloth, so it swings when he runs. Reads player, writes player_ash."""
from dray_puppet import *; import json, shutil
G=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','characters')); S_,D_=f'{G}/player',f'{G}/player_ash'
ASH=C('2b2236','453850','5f506c','8a7a90','bdb0b8','e6dcd6','faf4ea'); PALE=C('8c7f88','b8abb0','ddd2ce','f6efe6')
def recolor(a,wide=99):
    o=a.copy(); rgb=a[...,:3].astype(float); l=(rgb*[.3,.59,.11]).sum(-1); r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]; on=a[...,3]>0; Y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]; ys=np.where(on.any(1))[0]; top=ys[0]; hairz=Y<top+16; skin=(r>150)&(r-b>30)&(l>110); m=on&~skin&~hairz
    X=np.mgrid[0:a.shape[0],0:a.shape[1]][1]; cx=np.where(on[top:top+14])[1].mean(); white=m&(l>140)&(b<=r+8)&(np.abs(X-cx)<wide); m[(l>140)&m&~white]=True; l=np.where(m&~white&(l>120),110,l); o[m,:3]=np.stack([np.interp(l,[20,50,80,110,140,190],[ASH[i][c] for i in range(6)]) for c in range(3)],-1)[m]; o[white,:3]=np.stack([np.interp(l,[140,180,220],[PALE[i][c] for i in(0,1,2)]) for c in range(3)],-1)[white]; return o,top
def frame(a,view,cl,first,vx,down):
    h,w=a.shape[:2]; o,top=recolor(a,3.6 if view in('down','up') else 4.5); on=a[...,3]>0; hx=np.where(on[top:top+14])[1].mean() if on.any() else w/2; ny=top+18.; fy=61
    side=view in('right','left'); d=1 if view=='right' else -1
    if side: us=np.linspace(-6.5,3.5,6); an=np.array([(hx-d*0+u*d-d*1.5,ny+.4*i) for i,u in enumerate(us)]); rest=np.array([((-2.2+i*.42)*d,3.) for i in range(6)])
    else: us=np.linspace(-9.5,9.5,6); an=np.array([(hx+u,ny+abs(u)*.18) for u in us]); rest=np.array([(u*.18,3.) for u in us])
    if first: cl.start(an,rest/np.linalg.norm(rest,axis=1)[:,None])
    cl.step(an,(-vx*(d if side else 0),0 if side else -.05),rest,.62,.80,fy-1.); P=cl.p; q=cv(w,h); M=lambda p:pm(w,h,p,False)
    for i in range(5): ink(q,M([tuple(x) for x in P[i]]+[tuple(x) for x in P[i+1][::-1]]),ASH[(2,1,2,1,1)[i] if view!='up' else (2,3,2,3,2)[i]] if view=='up' else ASH[(1,0,1,0,1)[i]])
    for i in range(6): ink(q,lm(w,h,[tuple(x) for x in P[i][1:]],1.,None,False),ASH[3 if i in(0,) else 0 if i%2 else 1])
    r=rnd(4)
    for i in range(6):
        e=P[i][-1]; e2=P[i][-2]; e2=e2+(P[i][-3]-e2)*(.5 if i%2 else -.2); ink(q,lm(w,h,[tuple(e2),tuple(e)],1.9,1.,False),PALE[0 if i%2 else 1]); 
        if i<5: m=(P[i][-1]+P[i+1][-1])/2; z=(P[i][-2]*.35+P[i+1][-2]*.35+m*.6)/1.3 if False else (P[i][-2]+P[i+1][-2])/2*.5+m*.5; ink(q,lm(w,h,[tuple(z),tuple(m-np.array([0,(1.5 if i%2 else 3)]))],1.4,1.,False),PALE[0])
    if view=='up' and not down:            # the sign on the back: a bare tree in a ring
        c=(P[2]+P[3])/2; pt=lambda k,u:tuple(c[k]+(P[3][k]-P[2][k])*u); [ink(q,lm(w,h,L_,1.1,None,False),PALE[2]) for L_ in([pt(2,0),pt(5,0)],[pt(3,0),pt(2,-.9),pt(1,-1.)],[pt(3,0),pt(2,.9),pt(1,1.)],[pt(4,0),pt(3,-.7)],[pt(4,0),pt(3,.7)])]
    z=cv(w,h); head=on&(np.mgrid[0:h,0:w][0]<top+17)
    if view=='up': over(z,o); over(z,q)
    else: over(z,q); over(z,o)
    # collar over the shoulders, clasp
    cx=hx-(d*1.5 if side else 0); W=(7.5 if side else 10.5); col=[(cx-W*.62,ny-2),(cx+W*.62,ny-2),(cx+W,ny+3.5),(cx+W*.7,ny+6),(cx+W*.3,ny+4.4),(cx,ny+7.5),(cx-W*.35,ny+4.6),(cx-W*.72,ny+7),(cx-W,ny+4)]; m=M(col); ink(z,m,PALE[2]); ink(z,m&~np.roll(m,1,0),PALE[3]); ink(z,m&~np.roll(m,-1,0),PALE[0]); ink(z,m&~np.roll(m,-1,1),PALE[1])
    if view!='up': kx=cx-(3 if not side else -d*3); ink(z,em(w,h,kx+.5,ny+2.5,1.9,1.9),ASH[1]); ink(z,em(w,h,kx+.5,ny+2.5,.9,.9),PALE[3])
    if view=='down': [ink(z,lm(w,h,L_,1.,None,False)&(z[...,3]>0),PALE[2]) for L_ in([(hx+6,ny+9),(hx+5,ny+16)],)]
    hm=head&~((np.mgrid[0:h,0:w][0]>ny-3)&(np.abs(np.mgrid[0:h,0:w][1]-hx)>6)); z[hm]=o[hm]; return z
import lean_kit
SHEET=os.environ.get('SHEET','player')        # free = the pictures without arms
if __name__=='__main__':
    a=np.array(Image.open(f'{S_}/{SHEET}.png').convert('RGBA')); j=json.load(open(f'{S_}/player.json')); a=lean_kit.straight(a,j); w,h=j['frame']; o=np.zeros_like(a); VX=dict(idle=.25,walk=1.7,run=3.1,attack=1.4,heavy=1.7,light=1.5,cast=1.8,hurt=2.5,down=0.)
    for r,n in enumerate(j['anchors']):
        mv,v=n.rsplit('_',1); cnt=len(j['anchors'][n]); cl=Cloth(6,6,np.array([6.3,7.0,6.6,7.1,6.5,6.7])); loop=mv in('idle','walk','run')
        for i in range(cnt*(4 if loop else 1)+(0 if loop else 6)):
            f=i%cnt if loop else max(0,i-6); z=frame(a[r*h:r*h+h,f*w:f*w+w],v,cl,i==0,VX[mv]+(.5*math.sin(i*1.6) if mv!='down' else 0),mv=='down'); o[r*h:r*h+h,f*w:f*w+w]=z
    o=lean_kit.bend(o,j); os.makedirs(D_,exist_ok=True); Image.fromarray(o).save(f'{D_}/{SHEET}.png'); shutil.copy(f'{S_}/player.json',D_); open(f'{D_}/{SHEET}_frames.tres','w').write(open(f'{S_}/{SHEET}_frames.tres').read().replace('characters/player/','characters/player_ash/'))
    N=list(j['anchors']); q=cv(w*8,h*9); q[:]=(90,80,140,255); [over(q,o[N.index(n)*h:N.index(n)*h+h],0,i*h) for i,n in enumerate(('idle_down','walk_down','walk_right','walk_up','run_right','run_left','attack_down','attack_up','down_down'))]; Image.fromarray(big(q,2)[...,:3]).save('/tmp/wd/ash.png')
