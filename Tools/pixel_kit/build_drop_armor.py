"""Two suits of armor that enemies leave behind, painted on every picture of the traveler (cloth swings by itself). Reads player.
highorc  the armor of the high orcs (Palace Ogre, ConceptArt/Ogre/4b2b1e75): big studded shoulder, steel breastplate, crossed straps, wide belt, torn olive cloth
ashbound the armor of the Ashbound Warrior (ConceptArt/Volacno/699a54e0): charred plates with fire still in the cracks, a torn cape the colour of old roses
Run: python build_drop_armor.py highorc|ashbound   (SHEET=free for the pictures without arms)"""
from build_ashcloak import *; from scipy import ndimage as ndi
ST=C('33243a','573f57','7a5f78','9c8097','c2a4b0','ecd6d0'); OL=C('332f2b','4b4739','69634a','857d5c','a3986f'); LE=C('2e2029','4e343a','6f4a4a','946a60','b98f7c'); PT=C('261d31','392a44','4f3a56','664d69')
CH=C('17111d','291d30','3f2e45','5b4560','7d6480','a38a9e'); RO=C('351b29','592c3a','83454e','a96462','cb8b7c'); EM=C('8a2a26','dc4a24','ff8a34','ffd468')
def solid(z,m,R,k,dark=1,seed=0):
    """a plate: light from the upper left, dark below, a few pixels of wear"""
    if not m.any(): return m
    ink(z,m,R[k]); p=np.pad(m,1); up=m&~p[:-2,1:-1]; lf=m&~p[1:-1,:-2]; dn=m&~p[2:,1:-1]; rt=m&~p[1:-1,2:]; ink(z,(np.roll(up,1,0)&m)&~dn,R[min(len(R)-1,k+1)]); ink(z,rt,R[max(0,k-1)]); ink(z,dn,R[max(0,k-dark)]); ink(z,lf&~dn,R[min(len(R)-1,k+1)]); ink(z,up,R[min(len(R)-1,k+2 if k+2<len(R) else k+1)])
    if seed: Y,X=np.mgrid[0:m.shape[0],0:m.shape[1]]; q=m&~up&~dn&~lf&~rt; ys,xs=np.where(q); r=rnd(seed); [ink(z,q&(Y==ys[i])&(X==xs[i]),R[max(0,k-1)]) for i in (r.permutation(len(ys))[:max(0,len(ys)//9)] if len(ys) else ())]
    return m
def cloth_(z,m,R,k,bx,lean=0,step=4):
    """hanging cloth with folds"""
    Y,X=np.mgrid[0:m.shape[0],0:m.shape[1]]; ink(z,m,R[k]); f=(X-int(round(bx))+lean*(Y//5)+400)%step; ink(z,m&(f==0),R[k-1]); ink(z,m&(f==2),R[min(len(R)-1,k+1)]); ink(z,m&~np.roll(m,-1,1),R[max(0,k-1)]); ink(z,m&~np.roll(m,1,1),R[min(len(R)-1,k+1)])
class F_:
    """what every picture of him has: where the head, neck, belt, hands and boots are"""
    def __init__(s,a,view,down):
        s.a,s.view,s.down=a,view,down; h,w=s.hw=a.shape[:2]; s.on=on=a[...,3]>0; s.Y,s.X=np.mgrid[0:h,0:w]; rgb=a[...,:3].astype(float); s.l=(rgb*[.3,.59,.11]).sum(-1); r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]
        ys=np.where(on.any(1))[0]; s.top=ys[0]; s.hx=np.where(on[s.top:s.top+14])[1].mean(); s.ny=s.top+17.; s.side=view in('right','left'); s.d=1 if view=='right' else -1; s.bx=s.hx+(-s.d*1.2 if s.side else -.4); s.by=s.ny+11.5
        r_,b_=rgb[...,0],rgb[...,2]; s.old=on&(b_-r_>12)&(s.l>70)&(s.Y>=s.top+(12 if view in('down','up') else 9))&(s.Y<s.top+20)&((view in('down','up'))|((s.X-s.hx)*(1 if view=='right' else -1)<0)); s.hz=s.Y<s.top+14; s.skin=on&(r>150)&(r-b>30)&(s.l>110); s.hands=s.skin&(s.Y>s.top+17); s.boot=on&(s.Y>s.top+43)&(r-b>14)&(s.l>50); s.body=on&~s.hz&~s.skin
    M=lambda s,p: pm(s.hw[1],s.hw[0],[tuple(x) for x in p],False); Ln=lambda s,p,q,b=None: lm(s.hw[1],s.hw[0],[tuple(x) for x in p],q,b,False); El=lambda s,x,y,a,b: em(s.hw[1],s.hw[0],x,y,a,b)
    def map_(s,o,m,R,lv): o[m,:3]=np.stack([np.interp(s.l,lv,[c[k] for c in R]) for k in range(3)],-1)[m]
    def forearm(s): 
        hs=s.hands&((s.X-s.bx)*s.d>4 if s.side else np.abs(s.X-s.bx)>5); far=(s.X-s.bx)*s.d>3.4 if s.side else np.abs(s.X-s.bx)>6.6; return ndi.binary_dilation(hs,np.ones((3,3)),4)&s.body&far&(s.Y<=(np.where(hs)[0].max() if hs.any() else 0))&(s.Y>s.ny+7.4)
    def shin(s):
        """top three rows of every boot, column by column"""
        b=s.boot; t=np.zeros_like(b); 
        for k in range(3): t|=b&~np.roll(np.roll(b,1,0),k,0)&np.roll(b,0,0)
        up=np.cumsum(b,0); return b&(up<=5)
def studs(z,f,P,R): [(ink(z,f.El(x,y,1.3,1.3),R[3]),ink(z,f.El(x-.4,y-.5,.7,.7),R[5])) for x,y in P]
def tatter(f,x0,x1,y0,L,sway,seed,flare=.12):
    """a torn piece of cloth between x0 and x1, about L long"""
    r=rnd(seed); n=max(3,int((x1-x0)/2.2)); low=[]
    for i in range(n+1): u=i/n; x=x0+(x1-x0)*u; low.append((x+(x-(x0+x1)/2)*flare+sway*(.7+.3*(i%2)),y0+L*(1.-.34*(i%2))-abs(u-.5)*L*.42+r.uniform(-1,1)))
    return f.M([(x0,y0),(x1,y0)]+low[::-1])
def highorc(a,view,cl,first,vx,down,ph,sway):
    f=F_(a,view,down); a=a.copy(); f.map_(a,f.old,OL,[60,100,130,160,200]); o=a.copy(); hx,ny,bx,by,d,side=f.hx,f.ny,f.bx,f.by,f.d,f.side; M,Ln,El=f.M,f.Ln,f.El; h,w=f.hw
    f.map_(o,f.body,PT,[25,55,90,150]); up=f.body&(f.Y<by+1); f.map_(o,up,[LE[0],LE[1],LE[2],LE[3]],[30,70,120,190]); f.map_(o,f.boot,LE,[45,70,95,125,170]); f.map_(o,f.body&(f.Y<ny),OL,[30,60,90,130,170]); z=cv(w,h); over(z,o)
    k=f.shin(); cu=np.cumsum(f.boot,0); ink(z,k,ST[2]); ink(z,k&(cu<=1),ST[4]); ink(z,k&(cu==4),LE[1]); ink(z,k&(cu==5),ST[1]); ink(z,k&(cu==2)&~np.roll(k,1,1),ST[3]); st=k&(cu==2)&np.roll(k,1,1)&~np.roll(k,2,1); ink(z,st,ST[5])
    if down:
        m=f.body&(f.Y<f.top+30); f.map_(z,m,ST,[25,50,80,110,150,200]); z[f.skin]=a[f.skin]; hd=f.on&f.hz; z[hd]=a[hd]; return z
    s1=sway
    # torn cloth from the belt
    if view=='down': P_=[(bx-6.6,bx-2.6,9,3),(bx+2.6,bx+6.8,9,5),(bx-3.6,bx+3.8,17,7)]
    elif view=='up': P_=[(bx-6.8,bx-1.8,12,3),(bx+1.8,bx+6.8,12,5),(bx-3.4,bx+3.4,18,9)]
    else: P_=[(bx-4.6,bx+.6,14,3),(bx-.4,bx+4.6,13,5)]
    for i,(x0,x1,L,sd) in enumerate(P_): m=tatter(f,x0,x1,by,L,s1,sd); cloth_(z,m,OL,2 if i!=len(P_)-1 or side else 3,bx,1)
    if view!='right' and view!='left': ho=El(bx+1.6+s1*.5,by+9,.6,1.2)|El(bx-1.8+s1*.4,by+6.4,.6,.6); ink(z,ho,PT[1])
    # breastplate
    if view=='down': B=[(bx-6.4,ny+3),(bx+6.4,ny+3),(bx+6.8,ny+7),(bx+4.6,by-1),(bx+1.6,by-.2),(bx-1.6,by-.2),(bx-4.6,by-1),(bx-6.8,ny+7)]
    elif view=='up': B=[(bx-6.4,ny+3),(bx+6.4,ny+3),(bx+6.4,ny+8),(bx+4,by-1),(bx-4,by-1),(bx-6.4,ny+8)]
    else: B=[(bx-3.4*1.,ny+3),(bx+3.4,ny+3),(bx+d*5.2,ny+7),(bx+d*4.2,by-1),(bx-d*3.6,by-1),(bx-d*4,ny+7)]
    m=solid(z,M(B),ST,2,1,5); 
    if view=='down': ink(z,El(bx-.4,ny+6.2,4.4,2.4)&m,ST[3]); ink(z,El(bx-1.2,ny+5.6,2.2,1.2)&m,ST[4]); ink(z,El(bx-1.6,ny+5.4,.9,.6)&m,ST[5]); ink(z,Ln([(bx-7,by-3.2),(bx-1.6,by-2.2),(bx+1.6,by-2.2),(bx+7,by-3.2)],1.)&m,ST[0])
    # crossed straps with square buckles
    if view=='down': S=[[(bx-6,ny+1.6),(bx+4.6,by)],[(bx+6,ny+1.6),(bx-4.6,by)]]; S=[[(bx-4.4,ny+1),(bx-.4,ny+4)]]; K_=[(bx-2.6,ny+2.8)]
    elif view=='up': S=[[(bx-6,ny+3),(bx+5,by)],[(bx+6,ny+3),(bx-5,by)]]; K_=[]
    else: S=[[(bx-d*2,ny+3),(bx+d*4.2,by-1)]]; K_=[(bx+d*2,ny+6.6)]
    for p in S: q=Ln(p,2.4)&(z[...,3]>0); ink(z,q,LE[2]); ink(z,q&~np.roll(q,1,0),LE[3]); ink(z,q&~np.roll(q,-1,0),LE[1])
    for x,y in K_: ink(z,M([(x-1.6,y-1.6),(x+1.6,y-1.6),(x+1.6,y+1.6),(x-1.6,y+1.6)]),ST[4]); ink(z,El(x,y,.8,.8),LE[2])
    # belt, buckle, pouches
    W=4.8 if side else 7.2; q=M([(bx-W,by-1.6),(bx+W,by-1.6),(bx+W,by+1.6),(bx-W,by+1.6)]); ink(z,q,LE[1]); ink(z,q&~np.roll(q,1,0),LE[2]); ink(z,q&~np.roll(q,-1,0),LE[0])
    pp=[(bx-5.,by+1.4),(bx+5.,by+1.4)] if not side else [(bx-d*2.4,by+1)]
    if view=='up': pp.append((bx,by+.6))
    for i,(x,y) in enumerate(pp): u=1.9 if i<2 else 2.7; q=solid(z,M([(x-u,y),(x+u,y),(x+u,y+4.6),(x-u,y+4.6)]),LE,2); ink(z,Ln([(x-u,y+2),(x+u,y+2)],1.)&q,LE[1]); ink(z,El(x+.1,y+2.6,.6,.6),ST[4])
    if view!='up': x=bx+(d*3.8 if side else .2); q=M([(x-(1.4 if side else 2.4),by-2),(x+(1.4 if side else 2.4),by-2),(x+(1.4 if side else 2.4),by+2),(x-(1.4 if side else 2.4),by+2)]); ink(z,q,ST[4]); ink(z,q&~np.roll(q,-1,0),ST[2]); ink(z,El(x,by,.9 if side else 1.4,.9),LE[0])
    # forearms: leather with a steel plate, then the hands
    fa=f.forearm(); 
    if fa.any(): ink(z,fa,LE[2]); ink(z,fa&(f.Y%3==0),LE[1]); outer=fa&(~np.roll(fa,1,1) if not side else np.roll(fa,-1,1)); lf=fa&(f.X<bx); rt=fa&(f.X>bx); e=(lf&(~np.roll(fa,1,1)|~np.roll(fa,2,1)))|(rt&(~np.roll(fa,-1,1)|~np.roll(fa,-2,1))); ink(z,e,ST[2]); ink(z,e&~np.roll(e,1,0),ST[3]); ink(z,e&~np.roll(e,-1,0),ST[1]); ys=np.where(e)[0]; ink(z,e&(f.Y==int(np.median(ys)) if len(ys) else e),ST[5])
    z[f.hands]=a[f.hands]
    # shoulders
    def pauldron(x,y,big,s):
        """s = which way it points"""
        if big:
            q=M([(x-s*3.6,y+3.4),(x+s*4.8,y+2.6),(x+s*5.6,y+6.4),(x+s*4.2,y+8),(x-s*2.6,y+7.6)]); ink(z,q,ST[1]); ink(z,q&(f.Y>=y+6)&(f.Y<y+7),ST[3]); ink(z,q&~np.roll(q,-1,0),ST[0])
            q=M([(x-s*4.8,y+3.6),(x-s*4.6,y-2),(x-s*2,y-4.4),(x+s*1.6,y-4),(x+s*4.4,y-1.6),(x+s*6.,y+2.6),(x+s*5.6,y+4.4),(x-s*4.4,y+5)]); ink(z,q,ST[2]); lt=(f.X-x)*.55+(f.Y-y)*1.; ink(z,q&(lt<-1.2),ST[3]); ink(z,q&~np.roll(q,1,0),ST[4])
            rim=q&(f.Y>=y+2)&(f.Y<y+4); ink(z,rim,ST[3]); ink(z,q&(f.Y>=y+1)&(f.Y<y+2),ST[1]); ink(z,q&~np.roll(q,-1,0),ST[0]); ink(z,Ln([(x-s*3.4,y-2.6),(x-s*3.4,y+1)],1.)&q,ST[1])
            for a_,b_,o_ in((-.4,-1.4,0),(3.2,-3.2,1),(6.4,-.2,1),(3.4,2.6,0)):      # pyramids, two of them stand out against the sky
                if o_: ink(z,M([(x+s*(a_-2),y+b_+2.2),(x+s*(a_+.6),y+b_-1.6),(x+s*(a_+1.4),y+b_+2.4)]),ST[4]); ink(z,El(x+s*(a_+.4),y+b_-1.,.6,.6),ST[5]); ink(z,El(x+s*(a_+.9),y+b_+1.4,.7,.7),ST[2])
                else: ink(z,El(x+s*a_,y+b_,1.1,1.1),ST[4]); ink(z,El(x+s*a_-.4,y+b_-.4,.6,.6),ST[5])
        else: solid(z,M([(x-s*2.6,y-1.2),(x+s*1.4,y-2),(x+s*3.2,y+.8),(x+s*3.2,y+3.4),(x-s*2.4,y+3.2)]),ST,2,1,3)
    if view=='down': pauldron(bx+8.8,ny+4.2,False,1)
    elif view=='up': pauldron(bx-8.8,ny+4.2,False,-1)
    # olive scarf: around the neck, over one shoulder, a torn point on the chest
    cx=hx-(d*1. if side else 0)
    if view=='down': col=[(cx-5,ny-3.2),(cx+5,ny-3.2),(cx+8.6,ny-.6),(cx+11.4,ny+2.6),(cx+12,ny+6),(cx+9.8,ny+4.4),(cx+9,ny+8.4),(cx+7,ny+4.4),(cx+5.4,ny+7.4),(cx+3.6,ny+3.4),(cx+1.6,ny+4.8),(cx-.6,ny+1.8),(cx-3.4,ny+1),(cx-5.6,ny+.4),(cx-6.4,ny-1)]
    elif view=='up': col=[(cx-5,ny-3.2),(cx+5,ny-3.2),(cx+7,ny),(cx+5.6,ny+4.4),(cx+3.4,ny+10),(cx+1.6,ny+7.4),(cx-.6,ny+13),(cx-2.8,ny+8.4),(cx-5.4,ny+11),(cx-6.8,ny+5.6),(cx-9.4,ny+8.4),(cx-11.6,ny+5.4),(cx-10.6,ny+1.4),(cx-8,ny-1)]
    else: col=[(cx-d*4.6,ny-3.2),(cx+d*4.6,ny-3),(cx+d*5.6,ny+.6),(cx+d*3.4,ny+5),(cx+d*1.,ny+3),(cx-d*2,ny+4),(cx-d*3.6+s1*.3,ny+10),(cx-d*5.6+s1*.5,ny+8),(cx-d*7.4+s1*.8,ny+14),(cx-d*9+s1*.8,ny+9),(cx-d*8.4,ny+3),(cx-d*6.4,ny-.6)]
    m=M(col); ink(z,m,OL[2]); dg=(f.Y*2+(np.abs(f.X-cx) if not side else (f.X-cx)*d).astype(int)+80).astype(int)%8; ink(z,m&(dg==0),OL[1]); ink(z,m&(dg==1)&(f.X%5!=0),OL[1]); ink(z,m&(dg==4),OL[3]); ink(z,m&~np.roll(m,1,0),OL[4]); ink(z,m&~np.roll(m,-1,0),OL[1])
    if view=='up': ink(z,El(cx-3.4,ny+5.6,.9,1.4)&m,OL[0])
    if view=='down': pauldron(bx-8.6,ny+2.6,True,-1)
    elif view=='up': pauldron(bx+8.6,ny+2.6,True,1)
    elif view=='right': pauldron(bx-.6,ny+4.4,True,-1)
    else: pauldron(bx+.4,ny+4.6,False,1); 
    hd=f.on&(f.Y<ny-1)&(np.abs(f.X-hx)<11)&(f.hz|f.skin); z[hd]=a[hd]; return z
def ashbound(a,view,cl,first,vx,down,ph,sway):
    f=F_(a,view,down); a=a.copy(); f.map_(a,f.old,RO,[60,100,130,160,200]); o=a.copy(); hx,ny,bx,by,d,side=f.hx,f.ny,f.bx,f.by,f.d,f.side; M,Ln,El=f.M,f.Ln,f.El; h,w=f.hw
    f.map_(o,f.body,CH[:5],[25,50,80,115,190]); f.map_(o,f.boot,CH,[40,60,85,105,130,175])
    f.map_(o,f.body&(f.Y<ny),RO,[30,60,90,130,170]); k=f.shin()
    # cape: hangs from the shoulders, longer on one side, always torn
    N=6; L=np.array([5.0,5.8,5.4,6.0,5.6,5.0] if not side else [5.6,6.0,5.4,5.8,5.0,4.4]); us=np.linspace(-6.8,6.4,N) if not side else np.linspace(-4.8,1.,N)
    if side: an=np.array([(hx+u*d-d*1.4,ny+.4*i) for i,u in enumerate(us)]); rest=np.array([((-1.0+i*.22)*d,3.) for i in range(N)])
    else: an=np.array([(hx+u,ny+abs(u)*.18) for u in us]); rest=np.array([(u*.05,3.) for u in us])
    if cl.seg.tolist()!=L.tolist(): cl.seg=L
    if first: cl.start(an,rest/np.linalg.norm(rest,axis=1)[:,None])
    cl.step(an,(-vx*(d if side else 0)*.72,0 if side else -.05),rest,.62,.80,58.); P=cl.p; q=cv(w,h); T=lambda p:[tuple(x) for x in p]
    for i in range(N-1): ink(q,M(T(P[i])+T(P[i+1][::-1])),RO[(2,1,2,1,2)[i] if view=='up' else (1,0,1,0,1)[i]])
    for i in range(N): ink(q,Ln(P[i][1:],1.),RO[3 if i in(0,N-1) or (view=='up' and i%2==0) else 1 if view=='up' else 0])
    for i in range(N): e,e2=P[i][-1],P[i][-3 if i%2 else -2]; ink(q,Ln([e2,e+(e-e2)*(.3 if i%2 else -.1)],2.,1.),RO[2 if i%2 else 3])
    for i in range(N-1):              # notches at the hem and burning edges
        c=(P[i][-1]+P[i+1][-1])/2; q[El(c[0],c[1]+.6,1.1,2.4 if i%2 else 1.6)]=0
        if (i+ph//2)%3==0: ink(q,El(*P[i][-1],.8,.8)&(q[...,3]>0),EM[2])
    lab_,n_=ndi.label(q[...,3]>0,np.ones((3,3))); cn=np.bincount(lab_.ravel()); cn[0]=0; q[lab_!=cn.argmax()]=0; z=cv(w,h)
    if view!='up': over(z,q)
    over(z,o); ink(z,k,CH[3]); ink(z,k&~np.roll(f.boot,1,0),CH[5]); ink(z,k&~np.roll(k,-1,0),CH[1]); cr=f.boot&(np.cumsum(f.boot,0)==6)|(f.boot&(np.cumsum(f.boot,0)==5)&np.roll(~f.boot,1,1)); ink(z,cr&(f.X%4==0),EM[1])
    if down: hd=f.on&(f.hz|f.skin); z[hd]=a[hd]; return z
    s1=sway
    if view=='down': P_=[(bx-5.2,bx-.8,10,4),(bx-.4,bx+5.2,12,8)]
    elif view=='up': P_=[(bx-5.2,bx+5.2,11,6)]
    else: P_=[(bx-3.6,bx+3.8,11,4)]
    for i,(x0,x1,L_,sd) in enumerate(P_): m=tatter(f,x0,x1,by+1,L_,s1,sd); cloth_(z,m,RO,2,bx,1,4)
    # breast: two charred plates over each other, fire in the cracks
    if view!='up':
        A=[(bx-5.6,ny+2),(bx+5.6,ny+2),(bx+5.6,ny+6),(bx+4.2,ny+8.4),(bx-4.2,ny+8.4),(bx-5.6,ny+6)] if not side else [(bx-3.8,ny+2),(bx+3.8,ny+2),(bx+d*5.2,ny+6),(bx+d*3.6,ny+8.4),(bx-d*3.8,ny+8.4)]
        B=[(bx-4.4,ny+7.4),(bx+4.4,ny+7.4),(bx+4.4,by),(bx-4.4,by)] if not side else [(bx-3.6,ny+7.4),(bx+3.6,ny+7.4),(bx+d*4,by),(bx-d*3.6,by)]
        solid(z,M(B),CH,2,1,4); m=solid(z,M(A),CH,3,2,7); ink(z,El(bx-(2.6 if not side else -d*1.4),ny+4.4,1.8,1.1)&m,CH[4])
        if not side: ink(z,Ln([(bx,ny+2.4),(bx+.2,ny+8)],1.)&m,CH[1])
        C1=[[(bx+1.8,ny+4),(bx+3.4,ny+5.6),(bx+2.4,ny+7.6)],[(bx-3.,ny+8.8),(bx-1.6,ny+10.2)]] if not side else [[(bx+d*.6,ny+3.4),(bx+d*2.6,ny+5.6),(bx+d*1.6,ny+8.4),(bx+d*2.4,ny+10.4)]]
        for c in C1: ink(z,Ln(c,1.)&(z[...,3]>0),EM[1])
        ink(z,El(*(C1[0][1]),1.1,.9),EM[2]); ink(z,El(C1[0][1][0]+.2,C1[0][1][1],.6,.6),EM[3])
    # belt of knotted cloth
    W=3.8 if side else 5.4; q2=M([(bx-W,by-1),(bx+W,by-1),(bx+W,by+1.6),(bx-W,by+1.6)]); ink(z,q2,CH[2]); ink(z,q2&~np.roll(q2,1,0),CH[4]); ink(z,q2&~np.roll(q2,-1,0),CH[0]); 
    if view!='up': x=bx+(d*3 if side else -2.6); ink(z,El(x,by+.4,1.7,1.5),RO[3]); ink(z,Ln([(x,by+1),(x-1+s1*.4,by+8)],1.6,1.),RO[3]); ink(z,Ln([(x+1,by+1),(x+1.6+s1*.4,by+6)],1.4,1.),RO[2])
    fa=f.forearm()
    if fa.any(): ink(z,fa,CH[2]); lf=fa&(f.X<bx); rt=fa&(f.X>bx); e=(lf&~np.roll(fa,1,1))|(rt&~np.roll(fa,-1,1)); ink(z,e,CH[4]); ink(z,fa&(f.Y%5==0),CH[1]); ys=np.where(fa)[0]; mid=int(np.median(ys)); ink(z,fa&(f.Y==mid)&(f.X%3==0),EM[1])
    z[f.hands]=a[f.hands]
    if view=='up': far=np.abs(f.X-bx)>9; keep=z.copy(); over(z,q); hh=(f.hands|fa)&far; z[hh]=keep[hh]
    def plate(x,y,s,w_=1.):
        for i,(dy,k_) in enumerate(((3.4,2),(.6,3))): solid(z,M([(x-s*2.2*w_,y+dy-1.4),(x+s*.6,y+dy-2.4),(x+s*2.4*w_,y+dy-.8),(x+s*(2.9-.3*i)*w_,y+dy+1.6),(x-s*2.2*w_,y+dy+1.6)]),CH,k_,1)
        ink(z,Ln([(x+s*.2,y-.4),(x+s*1.,y+1.2),(x+s*.6,y+2.4)],1.),EM[1]); ink(z,El(x+s*1.,y+1.,.6,.6),EM[2])
    if view=='down': plate(bx+7.4,ny+3.2,1); plate(bx-7.,ny+3.2,-1)
    elif view=='up': plate(bx+7.4,ny+3.4,1); plate(bx-7.4,ny+3.4,-1)
    else: plate(bx-d*.4,ny+4.2,-d)
    # the cape comes over one shoulder and closes in front
    cx=hx-(d*1. if side else 0)
    if view=='down': col=[(cx-4.8,ny-3.2),(cx+4.8,ny-3.2),(cx+6,ny-.8),(cx+4.4,ny+1),(cx+1.2,ny+1.2),(cx-1.6,ny+1.8),(cx-4,ny+3.2),(cx-5.2,ny+2.6),(cx-6.2,ny+6),(cx-7.4,ny+3.6),(cx-8.6,ny+5.2),(cx-8.8,ny+1.6),(cx-7.2,ny-1)]
    elif view=='up': col=[(cx-5,ny-3.2),(cx+5,ny-3.2),(cx+7.4,ny-.6),(cx+8.6,ny+3),(cx+6.4,ny+2.4),(cx+4.6,ny+5.6),(cx+2,ny+3.4),(cx-1,ny+6),(cx-3.4,ny+3.8),(cx-6,ny+5.2),(cx-8.4,ny+2.8),(cx-7.2,ny-.6)]
    else: col=[(cx-d*4.6,ny-3.2),(cx+d*4.6,ny-3),(cx+d*4.8,ny+.2),(cx+d*2.6,ny+2.2),(cx,ny+1.8),(cx-d*2.6,ny+4.2),(cx-d*4.2,ny+3),(cx-d*5.8,ny+5),(cx-d*6.2,ny+1.4),(cx-d*5.2,ny-1.4)]
    m=M(col); ink(z,m,RO[3]); dg=(f.Y*2+(np.abs(f.X-cx) if not side else (f.X-cx)*d).astype(int)+80).astype(int)%8; ink(z,m&(dg==0),RO[2]); ink(z,m&(dg==1)&(f.X%5!=0),RO[1]); ink(z,m&~np.roll(m,1,0),RO[4]); ink(z,m&~np.roll(m,-1,0),RO[1])
    if view!='up': x=cx+(d*3 if side else 4.4); ink(z,El(x,ny+1.6,1.9,1.9),CH[1]); ink(z,El(x,ny+1.6,1.1,1.1),EM[2]); ink(z,El(x-.3,ny+1.2,.5,.5),EM[3])
    hd=f.on&(f.Y<ny-1)&(np.abs(f.X-hx)<11)&(f.hz|f.skin); z[hd]=a[hd]; return z
SUITS=dict(highorc=highorc,ashbound=ashbound); VX=dict(idle=.25,walk=1.7,run=3.1,attack=1.4,heavy=1.7,light=1.5,cast=1.8,hurt=2.5,down=0.)
def sheet_(kind,name='player',only=None):
    """all pictures of one suit; only = names of the rows that are needed"""
    a=np.array(Image.open(f'{S_}/{name}.png').convert('RGBA')); j=json.load(open(f'{S_}/player.json')); a=lean_kit.straight(a,j); w,h=j['frame']; o=np.zeros_like(a); paint=SUITS[kind]
    for r,n in enumerate(j['anchors']):
        if only and n not in only: continue
        mv,v=n.rsplit('_',1); cnt=len(j['anchors'][n]); cl=Cloth(6,6,np.array([6.,6.6,6.,6.8,6.4,5.4])); loop=mv in('idle','walk','run')
        for i in range(cnt*(4 if loop else 1)+(0 if loop else 6)):
            f=i%cnt if loop else max(0,i-6); sw=dict(idle=.4,walk=1.2,run=2.).get(mv,.8)*math.sin(2*math.pi*f/cnt)-(VX[mv]*.8*(1 if v=='right' else -1) if v in('right','left') else 0)
            o[r*h:r*h+h,f*w:f*w+w]=paint(a[r*h:r*h+h,f*w:f*w+w],v,cl,i==0,VX[mv]+(.5*math.sin(i*1.6) if mv!='down' else 0),mv=='down',i,sw)
    return lean_kit.bend(o,j),j
if __name__=='__main__':
    for kind in(sys.argv[1:] or list(SUITS)):
        D=f'{G}/player_{kind}'; os.makedirs(D,exist_ok=True)
        for name in('player','free'):
            s,_=sheet_(kind,name); Image.fromarray(s).save(f'{D}/{name}.png'); open(f'{D}/{name}_frames.tres','w').write(open(f'{S_}/{name}_frames.tres').read().replace('characters/player/',f'characters/player_{kind}/'))
        shutil.copy(f'{S_}/player.json',D); print(kind,s.shape)
