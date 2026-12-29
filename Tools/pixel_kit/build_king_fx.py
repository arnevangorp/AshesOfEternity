"""Effects of the last volcano level: the arm of lava, the stream of water of the axe, the axe itself, and the pictures of the films (king_awake, volcano, castle).
python3 build_king_fx.py [fx|films]"""
import sys,os,math,json,numpy as np,cv2; from PIL import Image
H_=os.path.dirname(os.path.abspath(__file__)); GAME=os.path.normpath(H_+'/../../Game'); A=GAME+'/assets/'; WHAT=sys.argv[1:] or ['fx','films']; sys.argv=sys.argv[:1]
def fx():
    import king_moves as M, water_axe as WX
    Image.fromarray(M.lavafist(54)).save(A+'effects/fx_lava_fist.png')
    # the water of the ogre island: the full tile of its river, 256 pixels that fit to themselves
    t=np.array(Image.open(A+'environment/village/terrain_water.png').convert('RGBA')); T=32; w=t.shape[1]//32; full=None
    for r in range(4):
        for c in range(4):
            q=t[r*8*T:(r*8+8)*T,c*8*T:(c*8+8)*T]
            if q.shape[:2]==(256,256) and (q[...,3]==255).all(): full=q
    assert full is not None; L,HH,n=96,52,8; o=np.zeros((HH*2,L*n,4),np.uint8); Y,X=np.mgrid[0:HH,0:L].astype(float); FO=[np.array([int(s[i:i+2],16) for i in(0,2,4)]) for s in('a4dfdc','eefcf8','62b3c4','23426c')]; r_=np.random.RandomState(5); sp=[(r_.uniform(0,L),r_.choice([-1,1]),r_.randint(3),r_.uniform(.5,1.)) for _ in range(30)]
    src=np.concatenate([full]*2,1); src=np.concatenate([src]*2,0)
    for f in range(n):
        p=2*math.pi*f/n; q=2*math.pi*X/L; m=HH/2+np.sin(q*2-p)*2.4+np.sin(q+p)*1.4; w0=13.+1.6*np.sin(q*3-p*2)+1.*np.sin(q*2+p)+.7*np.sin(q*7-p*3)
        for part in(0,1):
            wd=w0 if part==0 else w0*np.sqrt(np.clip((L-9-X)/22.,0,1)); d=np.abs(Y-m)/np.maximum(wd,.01); up=(m-Y)/np.maximum(wd,.01); z=np.zeros((HH,L,4),np.uint8); ok=wd>.8
            # the water runs along: 96 wide pieces of the tile, faster than the edge
            u=(np.abs((X*2-f*L*2/n)%192-96)).astype(int); v=((Y*2+20)%256).astype(int); c=src[v,u,:3].astype(float); k=.86+.22*np.clip(up,-1,1); c=np.clip(c*1.18*k[...,None]+np.array((4,12,18)),0,255); b=ok&(d<1.); z[b,:3]=c[b]; z[b,3]=255
            s_=lambda M_,cc:(z.__setitem__((ok&M_,slice(0,3)),cc),z.__setitem__((ok&M_,3),255))
            s_((d<1.)&(d>.84),FO[0]); s_((d<1.)&(d>.90)&(up>0),FO[1]); s_((d<.8)&(np.abs(((X-f*L/n)%32)-8-np.sin(Y*.7)*3)<1.2)&(np.sin(Y*1.9+np.floor(((X-f*L/n)%L)/32)*2)>.2),FO[1]); s_((d<.8)&(np.abs(((X-f*L/n+16)%48)-20+np.sin(Y*.5)*4)<1.),FO[0])
            if part==1: F_=(X>L-9-22)&(d<1.)&((L-9-X)<5+2*np.sin(Y*.8+p)); s_(F_,FO[1]); s_((X>L-9-22)&(d<1.)&(np.abs((L-9-X)-8-2*np.sin(Y*.6+p))<1.6),FO[0])
            for i,(sx,sy,k_,s) in enumerate(sp):
                h=(f/n+i*.137)%1.; x=int((sx+f*L/n)%L)
                if part==1 and x>L-20: continue
                y=int(np.clip(m[0,x]+sy*(wd[0,x]*.85+h*11*s)-np.sin(h*np.pi)*6*s,0,HH-3)); e=2 if h<.5 and k_ else 1; z[y:y+e,x:x+e]=(*FO[1 if h<.5 else 0],255)
            o[part*HH:part*HH+HH,f*L:f*L+L]=z
    Image.fromarray(o).save(A+'effects/fx_water_stream.png'); a=WX.axe(); h_=68; w_=int(round(62*h_/96.)); b=np.repeat(np.repeat(a,12,0),12,1).astype(np.float32); al=cv2.resize(b[...,3],(w_,h_),interpolation=cv2.INTER_AREA)/255.; col=cv2.resize(b[...,:3]*(b[...,3:]/255.),(w_,h_),interpolation=cv2.INTER_AREA)/np.maximum(al[...,None],.01); P=np.unique(a[a[...,3]>0][:,:3],axis=0).astype(np.float32); near=P[((col[:,:,None]-P[None,None])**2).sum(-1).argmin(-1)]; o2=np.zeros((h_,w_,4),np.uint8); o2[...,:3]=near; o2[...,3]=(al>.5)*255; xs=np.where(o2[...,3].any(0))[0]; o2=o2[:,xs[0]:xs[-1]+1]; o2=np.pad(o2,((0,0),(0,o2.shape[1]%2),(0,0))); Image.fromarray(o2).save(A+'weapons/water_axe.png'); a=o2; gx=25*h_/96.-xs[0]+.5; p=A+'weapons/weapon_sprites.json'; j=json.load(open(p)); j['water_axe']=dict(size=[a.shape[1],a.shape[0]],grip=[round(gx,2),round(a.shape[0]*.80,2)],hands=[round(a.shape[0]*.62,2),round(a.shape[0]*.84,2)],source='owner, 28 Dec 2026'); json.dump(j,open(p,'w'),indent=1); print('axe',a.shape,j['water_axe'])
def strip(L,n,size=None):
    """all pictures of a film in one sheet, few colours. L: list of HxWx3"""
    h,w=L[0].shape[:2]; cols=max(1,min(len(L),15000//w)); rows=-(-len(L)//cols); assert cols*rows==len(L) or True; o=np.zeros((h*rows,w*cols,3),np.uint8); [o.__setitem__(np.s_[i//cols*h:i//cols*h+h,i%cols*w:i%cols*w+w],a) for i,a in enumerate(L)]; im=Image.fromarray(o); im=im.quantize(160,method=2,dither=0); im.save(f'{A}films/{n}.png'); print(n,o.shape,len(L),cols,rows,os.path.getsize(f'{A}films/{n}.png')//1024,'KB'); return cols,rows
def films():
    import castle_shot as C, king_films as F, king_change as K
    R={}; P=[C.picture(i*2*math.pi/8) for i in range(8)]; R['castle']=strip(P,'k_castle')
    R['dark']=strip([F.wake(0.,.75+.25*math.sin(i*math.pi/2))[42:318] for i in range(4)],'k_dark'); R['lit']=strip([F.wake(1.,1.)[42:318]],'k_lit')
    BG=K.sky_frames(); d=K.volcano(BG); L=[np.clip(d(i/15.,None),0,255).astype(np.uint8)[42:318] for i in range(48)]; R['volcano']=strip(L,'k_volcano'); print(R)
[globals()[w]() for w in WHAT]
