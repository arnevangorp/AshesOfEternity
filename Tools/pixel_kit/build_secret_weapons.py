"""The two swords of the secret quest, from the owner's pictures of 28 December: the Molten Greatsword (it was already in the game, only sharper now) and the Sword of Death.
Kept in ash_parts/*.npz so the pictures are not needed again."""
import os,sys,numpy as np,cv2; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_+'/../art_pipeline'); from px import *
def src(name,pic,box,bg,thr,least):
    f=f'{H_}/ash_parts/{name}.npz'
    if not os.path.exists(f):
        a=np.array(Image.open(pic).convert('RGB'))[box[1]:box[3],box[0]:box[2]]; d=np.abs(a.astype(int)-np.array(bg)).sum(2); m=d>thr; m=ndi.binary_opening(m,np.ones((2,2))); lb,n=ndi.label(m,np.ones((3,3))); z=ndi.sum(m,lb,range(1,n+1)); k=np.r_[False,z>=least]; m=k[lb]; ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; q=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; np.savez_compressed(f,a=a[q],m=m[q])
    z=np.load(f); return z['a'],z['m']
def small(c,m,h,k=18,cover=.42,sx=1.):
    S=8; f=h*S/c.shape[0]; W=max(1,int(round(c.shape[1]*f*sx/S+.25)))*S; c=cv2.resize(c,(W,h*S),interpolation=0 if f>1 else cv2.INTER_AREA); m=cv2.resize(m.astype(np.uint8),(W,h*S),interpolation=0)>0; p=Pal(c,m,k); return down(p.idx(c).astype(np.int32),m,S,p,cover)
DEATH=lambda h,**k:small(*src('death_sword_skull','/mnt/user-data/uploads/a96c2111-image.png',(6,10,163,556),(45,47,70),36,40),h,**k)
def MOLTEN(h,**k):
    z=np.load(f'{H_}/ash_parts/molten_sword.npz'); return small(z['a'],z['m'],h,**k)
W_=os.path.join(H_,'..','..','Game','assets')
def bright(o,k,b): o=o.copy(); hot=(o[...,0]>190)&(o[...,0].astype(int)-o[...,2]>80); m=(o[...,3]>0)&~hot; o[m,:3]=np.clip(o[m,:3]*k+b,0,255).astype(np.uint8); return o
def stream(L=96,n=8,H=52):
    """a stream of lava that runs over the ground, seen from above, one pixel is one game pixel. No outline: the edge glows into the ground.
    n pictures of a middle piece that fits to itself, then n of the head. A net of bright veins runs along with it, with darker skin between"""
    from scipy.spatial import cKDTree
    o=np.zeros((H*2,L*n,4),np.uint8); Y,X=np.mgrid[0:H,0:L].astype(float); r=np.random.RandomState(11); K=30; P=np.stack([r.uniform(0,L,K),r.uniform(6,H-6,K)],1); dark=r.rand(K)<.30; sp=[(r.uniform(0,L),r.uniform(-1,1),r.randint(3),r.uniform(.5,1.)) for _ in range(26)]
    for f in range(n):
        p=2*np.pi*f/n; q=2*np.pi*X/L; m=H/2+np.sin(q*2-p)*2.6+np.sin(q+p)*1.6; w0=12.8+1.7*np.sin(q*3-p*2)+1.*np.sin(q*2+p)+.6*np.sin(q*7-p*3)
        sh=(P+[f*L/n,0])%[L,1e9]; Q=np.concatenate([sh+[k*L,0] for k in(-1,0,1)]); wx=np.sin(q*2+Y*.25+p)*2.4; wy=np.sin(q*3-p)*1.8; D,I=cKDTree(Q*[1.,1.5]).query(np.stack([(X+wx).ravel(),(Y+wy).ravel()*1.5],1),k=2); e=(D[:,1]-D[:,0]).reshape(H,L); cell=(I[:,0]%K).reshape(H,L); skin=dark[cell]
        for part in(0,1):
            w=w0 if part==0 else w0*np.sqrt(np.clip((L-9-X)/24.,0,1)); d=np.abs(Y-m)/np.maximum(w,.01); up=(m-Y)/np.maximum(w,.01); t=np.zeros((H,L,4),np.uint8); ok=w>.8
            def c(M,k,al=255): t[M&ok]=(*k,al)
            c(d<1.42,(255,120,40),46); c(d<1.2,(255,130,44),104)                       # light on the ground around it
            c(d<1.,(228,76,30)); c(d<.90,(240,92,30)); c(d<.70,(248,112,32)); c(d<.42,(255,136,40))
            c((d<.86)&skin&(e>3.4),(222,72,32)); c((d<.80)&skin&(e>5.6),(196,56,34))            # skin that cools
            c((d<.90)&(e<2.2),(255,158,48)); c((d<.84)&(e<1.2),(255,206,86)); c((d<.62)&(e<.6),(255,240,168))      # the veins
            c((d<1.)&(d>.86)&(up>0),(255,150,52))                                     # light along the upper edge
            if part==1: F_=(X>L-9-24)&(d<1.)&((L-9-X)<4.5+2*np.sin(Y*.7+p)); c(F_,(255,206,86)); c(F_&(d<.5),(255,240,168))
            for i,(sx,sy,k,s) in enumerate(sp):                                        # drops that jump off
                h=(f/n+i*.137)%1.; x=int((sx+f*L/n)%L); 
                if part==1 and x>L-22: continue
                y=m[0,x]+np.sign(sy)*(w[0,x]*.8+h*9*s)-np.sin(h*np.pi)*5*s; z=2 if h<.45 and k else 1; C=((255,226,130),(255,168,60),(240,104,38))[min(2,int(h*3))]; y=int(np.clip(y,0,H-2)); t[y:y+z,x:x+z]=(*C,255)
            for i in range(5):                                                       # bubbles
                x=int((i*19+7+f*L/n)%L); h=(f/n+i*.31)%1.; y=int(m[0,x]+np.sin(i*2.1)*w[0,x]*.45)
                if part==1 and x>L-26: continue
                R=1+int(h*2.6); g=np.abs(np.hypot(X-x,Y-y)-R)<.6; h<.8 and c(g&(d<.9),(255,236,150))
            o[part*H:part*H+H,f*L:f*L+L]=t
    return o
if __name__=='__main__':
    import json; p=f'{W_}/weapons/weapon_sprites.json'; raw=open(p).read(); s=json.loads(raw); L=[]
    for n,o,g in(('molten_greatsword',bright(MOLTEN(58),1.28,8),.845),('sword_of_death',DEATH(52),.80)): Image.fromarray(o).save(f'{W_}/weapons/{n}.png'); s[n]=dict(size=[o.shape[1],o.shape[0]],grip=[round(o.shape[1]/2,1),round(o.shape[0]*g,2)],source='owner, 28 Dec 2026'); n=='molten_greatsword' and s[n].update(grip=[9.0,47.0],hands=[44.5,50.0]); L.append(o); print(n,o.shape)
    open(p,'w').write(json.dumps(s,indent=1 if '\n ' in raw else None)); f=stream(); Image.fromarray(f).save(f'{W_}/effects/fx_lava_stream.png'); L.append(f[:,:192]); ic=np.zeros((30,26,4),np.uint8); ic[2:28]=np.array(Image.fromarray(f[52:104,44:96]).resize((26,26),0)); Image.fromarray(ic).save(f'{W_}/effects/lava_icon.png')
    o=Image.new('RGBA',(1500,760),(74,62,98,255)); x=10
    for a in L: q=Image.fromarray(a); q=q.resize((q.width*7,q.height*7),0); o.alpha_composite(q,(x,20)); x+=q.width+20
    o.convert('RGB').save('/tmp/wd/s.png')
