"""Two moments of the films with the King of the Volcano, 640 x 360: he wakes up on his throne, and he takes the lava out of the mountain."""
import sys,math,numpy as np,cv2; from PIL import Image; from scipy import ndimage as ndi
import castle_shot as CS, volcano_king as V
hx=CS.hx; LV=CS.LV; W,H=640,360; B=np.tile(CS.B4,(H//4+1,W//4+1))[:H,:W]; Y,X=np.mgrid[0:H,0:W]
def halo(o,x,y,r,c,a): d=np.clip(1-np.hypot(X-x,Y-y)/r,0,1); d=np.clip(np.floor(d*6+(B-.5)*.8)/6,0,1)*a; o[:]=o*(1-d[...,None])+c*d[...,None]
def wake(k=1.,hot=1.):
    """close by. First only the fire in his shoulder, then the man. Nobody sees his eyes. k: how much light there is on him, hot: how much there is in the cracks"""
    import volcano_king_maps as V2
    o=np.zeros((H,W,3)); r=np.random.RandomState(4); o[:]=hx('0d0816')
    for x in range(0,W,26):
        t=r.randint(0,60)+abs(x-330)*.18; o[int(t):,x:x+26]=hx('2a1d38'); o[int(t):,x:x+7]=hx('3a2a48'); o[int(t):,x+19:x+26]=hx('1c1328'); o[int(t):int(t)+3,x:x+26]=hx('5a4258')
    for sx in(-1,1):
        for j,(x0,dx) in enumerate(((190,50),(290,20))):
            for y in range(0,H): xx=330+sx*(x0+dx*(y/360.)+9*math.sin(y*.03+j)+3*math.sin(y*.11)); w=5+3*math.sin(y*.05+j)+2*math.sin(y*.13); a=int(xx-w); b=int(xx+w); o[y,max(0,a):max(0,b)]=LV[1]; o[y,max(0,a+2):max(0,b-2)]=LV[2]; w>5 and o.__setitem__(np.s_[y,max(0,a+5):max(0,b-5)],LV[3])
            halo(o,330+sx*(x0+dx*.5),180,110,LV[1],.30)
    o*=.25+.75*k
    if not hasattr(wake,'m'): wake.m=V2.load(tall=150)['front']
    m=wake.m; S2=4; h,w=m.shape[0]//S2,m.shape[1]//S2; q=m[:h*S2,:w*S2].reshape(h,S2,w,S2).transpose(0,2,1,3).reshape(h*w,-1); acc=np.stack([(q==i).sum(1) for i in range(V2.NC)],1).astype(float); on=(q>0).sum(1)>=8; acc[:,0]=0; acc[:,V2.F0:]*=1.6; b=np.where(on,acc.argmax(1),0).reshape(h,w); ys=np.where(b.any(1))[0]; b=b[ys[0]:]; b=np.repeat(np.repeat(b,2,0),2,1); xs=np.where(b[:300].any(0))[0]; cx=(xs[0]+xs[-1])//2; y0=34; hh=min(H-y0,b.shape[0]); z=b[:hh,max(0,cx-320):cx+320]; col=V2.PAL[z].astype(float); on=z>0; ho=z>=V2.F0; YY,XX=np.mgrid[0:hh,0:z.shape[1]]; l=(.60+.40*np.clip((XX-90)/300.,0,1))*k; col=np.where(ho[...,None],col*hot,col*l[...,None]+np.array((9,5,16))*(1-k)); t=o[y0:y0+hh,(W-z.shape[1])//2:(W-z.shape[1])//2+z.shape[1]]; t[on]=col[on]; e=on&(~np.roll(on,2,1)|~np.roll(on,-2,1)); t[e]=t[e]*(1-.55*k)+LV[1]*.55*k
    g=cv2.GaussianBlur((ho*1.).astype(np.float32),(0,0),13); g=np.clip(np.floor(np.clip(g*2.6,0,1)*5)/5*.42*hot,0,1)[...,None]; t[:]=np.where(ho[...,None],t,t*(1-g)+LV[2]*g)
    for i in range(70): x,y=r.randint(W),r.randint(H); o[y:y+2,x:x+2]=LV[2+r.randint(3)]*k
    return np.clip(o,0,255).astype(np.uint8)
def fuse(ph=0.):
    """the wall is gone, and every river of the mountain runs to him"""
    s=CS.Shot(); s.sky(); s.mountain(ph); o=s.o[14:14+H].copy(); r=np.random.RandomState(2)
    for x in range(0,W): t=300+int(6*math.sin(x*.05)); o[t:,x]=hx('33233f')
    # what is left of the wall
    w=CS.Shot(); w.bricks(0,0,W,H,CS.RK,4,.1,26,14); wall=w.o[:H]; d=np.hypot((X-320)/300.,(Y-150)/205.); n=CS.noise(34,8,2)[:H,:W]; jag=d+(np.floor(n*7)/7-.5)*.42; m=(jag>.98)&(Y<318); o[m]=wall[m]*.62; e=m&~ndi.binary_erosion(m,iterations=4); o[e]=hx('8a4a4a')*.8; e2=m&~ndi.binary_erosion(m,iterations=2); o[e2]=LV[1]*.8
    fl=Y>=308; w=CS.Shot(); w.bricks(0,300,W,H,CS.PV,9,-.4,44,13); o[fl]=w.o[:H][fl]*.60; o[(Y>=306)&(Y<309)]=hx('150e1f')
    for i in range(26): x,y=r.randint(W),r.randint(300,352); k=r.randint(5,20); o[y-k//2:y+k//3,x:x+k]=hx('3b2948'); o[y-k//2:y-k//2+2,x:x+k]=hx('a27c84')
    cx,cy=320,176; halo(o,cx,cy,230,LV[2],.50); halo(o,cx,cy,120,LV[3],.45)
    # the lava comes
    for i,(x0,y0,bx,by,w0) in enumerate(((318,60,250,130,6),(300,58,190,60,7),(344,58,430,40,8),(250,120,120,210,7),(392,118,540,200,7),(-10,250,120,330,10),(650,240,520,330,10),(-10,96,130,30,8),(650,84,520,20,8),(100,384,180,250,8),(560,384,470,250,8))):
        q=[]; N=140
        for k in range(N+1): t=k/N; x=(1-t)**2*x0+2*t*(1-t)*bx+t*t*cx; y=(1-t)**2*y0+2*t*(1-t)*by+t*t*cy; a=math.sin(t*math.pi)*9; q.append((x+a*math.sin(t*13+i+ph),y+a*math.cos(t*11+i*2+ph)))
        for lay,(c,f) in enumerate(((LV[0],1.35),(LV[1],1.),(LV[2],.66),(LV[3],.36))):
            z=np.zeros((H,W),np.uint8); [cv2.circle(z,(int(x),int(y)),max(1,int(w0*f*(.75+.35*math.sin(k*.21+i-ph)))),1,-1) for k,(x,y) in enumerate(q)]; o[z>0]=c
    p=V.rgba(V.small(V.molten(V.KING['fight'],'fight',ph))); p=np.repeat(np.repeat(p,2,0),2,1); on=p[...,3]>0; ys=np.where(on.any(1))[0]; xs=np.where(on.any(0))[0]; p=p[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; h,w=p.shape[:2]; x0,y0=cx-w//2,cy-h//2+4; m=p[...,3]>0; t=o[y0:y0+h,x0:x0+w]; ed=ndi.binary_dilation(np.pad(m,3),iterations=3)[3:-3,3:-3]&~m; t[ed]=LV[4]; t[m]=p[...,:3][m]
    for i in range(130): a=r.rand()*6.28; d=60+r.rand()*230; x,y=int(cx+math.cos(a)*d),int(cy+math.sin(a)*d*.7); k=2+r.randint(3); (0<y<H-5) and (0<x<W-5) and o.__setitem__(np.s_[y:y+k,x:x+k],LV[1+r.randint(4)])
    import json; S=np.array(Image.open('/home/claude/proj/Game/assets/characters/player_blackcloak/player.png').convert('RGBA')); N=list(json.load(open('/home/claude/proj/Game/assets/characters/player_blackcloak/player.json'))['anchors']); a=S[N.index('idle_up')*80:N.index('idle_up')*80+80,:160]; m=a[...,3]>0; t=o[H-96:H-16,118-80+0:118+80]; t[m]=a[...,:3][m]*.75; e=m&~np.roll(m,1,1)|m&~np.roll(m,-1,1)|m&~np.roll(m,1,0); t[e]=LV[1]*.9
    return np.clip(o,0,255).astype(np.uint8)
if __name__=='__main__': Image.fromarray(np.concatenate([wake(.0,1.),wake()],0)).resize((1280,1440),0).save('/tmp/k4/films.png')
