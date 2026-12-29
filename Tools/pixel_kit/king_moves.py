"""Pictures of the fight with the King of the Volcano, for the design pages: every move on the floor of his arena, in half game pixels."""
import sys,os,math,numpy as np,cv2; from PIL import Image; from scipy import ndimage as ndi
import volcano_king as V, water_axe as WX
H=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],float); FI=[H(c) for c in('b8361c','ee6a22','ffab3e','fff0a8')]; WA=[H(c) for c in('1f3d7a','2a5fa8','3888cc','62b6e6','a8e0f6','f2fcff')]
K2=np.array(Image.open('/home/claude/v/k2.png').convert('RGB'))[::2,::2]; SN=1.82; PW,PH=300,168
P1={n:V.rgba(V.small(V.KING[n])) for n in V.KING}; P2={(n,i):V.rgba(V.small(V.molten(V.KING[n],n,i*1.57))) for n in V.KING for i in(0,1)}
HERO=np.array(Image.open('/home/claude/proj/Game/assets/characters/player_blackcloak/player.png').convert('RGBA'))
def hero(row,f=0,flip=False): import json; N=list(json.load(open('/home/claude/proj/Game/assets/characters/player_blackcloak/player.json'))['anchors']); r=N.index(row); a=HERO[r*80:r*80+80,f*160:f*160+160]; a=a[::2,::2]; return a[:,::-1] if flip else a
class Pic:
    def __init__(s,cx=1418,cy=430,dim=.80,w=PW,h=PH): x,y=int(cx*SN-w/2),int(cy*SN-h/2); s.o=K2[y:y+h,x:x+w].astype(float)*dim; s.w,s.h=w,h; s.Y,s.X=np.mgrid[0:h,0:w]
    def put(s,p,x,y,a=1.,tint=None,foot=True,sh=True):
        """(x,y) is between the feet"""
        p=np.asarray(p); on=p[...,3]>0; ys=np.where(on.any(1))[0]; xs=np.where(on.any(0))[0]; p=p[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; h,w=p.shape[:2]
        if sh: q=((s.X-x)/(w*.42))**2+((s.Y-y)/5.)**2<1; s.o[q]=s.o[q]*.6
        x0,y0=int(x-w/2),int(y-h if foot else y-h/2)
        for j in range(max(0,-y0),min(h,s.h-y0)):
            for i in range(max(0,-x0),min(w,s.w-x0)):
                if p[j,i,3]: c=p[j,i,:3].astype(float); c=c if tint is None else c*.25+tint*.75; s.o[y0+j,x0+i]=s.o[y0+j,x0+i]*(1-a)+c*a
    def halo(s,x,y,r,c,a=.5): d=np.clip(1-np.hypot(s.X-x,(s.Y-y)*1.1)/r,0,1); d=np.floor(d*5)/5*a; s.o=s.o*(1-d[...,None])+np.asarray(c,float)*d[...,None]
    def mask(s,m,c): s.o[m]=c
    def lava(s,m,seed=2,t=(7,3,1.2)):
        r=np.random.RandomState(seed); P_=np.stack([r.rand(140)*s.w,r.rand(140)*s.h],1); from scipy.spatial import cKDTree; D,_=cKDTree(P_).query(np.stack([s.X.ravel(),s.Y.ravel()],1),k=2); e=(D[:,1]-D[:,0]).reshape(s.h,s.w); s.o[m]=FI[0]; s.o[m&(e<t[0])]=FI[1]; s.o[m&(e<t[1])]=FI[2]; s.o[m&(e<t[2])]=FI[3]; ri=ndi.binary_dilation(m,iterations=2)&~m; s.o[ri]=H('2a1620'); gl=np.clip(1-ndi.distance_transform_edt(~m)/14.,0,1)*.4; gl[m]=0; s.o=s.o*(1-gl[...,None])+FI[1]*gl[...,None]
    def arc(s,x,y,r,a0,a1,w,c,ky=.7):
        d=np.hypot(s.X-x,(s.Y-y)/ky); a=np.degrees(np.arctan2((s.Y-y)/ky,s.X-x)); t=np.clip((a-a0)/(a1-a0),0,1); m=(a>a0)&(a<a1)&(np.abs(d-r)<w*np.sin(t*math.pi)**.7); s.o[m]=c
    def lines(s,x,y,n,L,c,seed=1,dy=60):
        r=np.random.RandomState(seed)
        for _ in range(n): yy=int(y+r.randint(-dy//2,dy//2)); xx=int(x+r.randint(0,30)); l=r.randint(L//3,L); s.o[max(0,yy):yy+1,max(0,xx):max(0,xx+l)]=c
    def img(s,z=3): return Image.fromarray(np.clip(s.o,0,255).astype(np.uint8)).resize((s.w*z,s.h*z),0)
def fist(p,up=False): f=p[50:72,3:24] if True else p; f=f.copy(); return np.rot90(f,1) if up else f
F1=P1['fight']; OFF=P1['fight'].shape[0]-0
def cut(p,box): x0,y0,x1,y1=box; return p[y0:y1,x0:x1]
def lavafist(h=54,seed=1):
    """an arm of lava that comes out of the floor, with a closed hand"""
    w=40; S=6; o=np.zeros((h*S,w*S),np.uint8); D=lambda x,y,rx,ry,t,a=0: cv2.ellipse(o,(int(x*S),int(y*S)),(int(rx*S),int(ry*S)),a,0,360,t,-1); q=np.array([(12,h),(14,h*.62),(13,h*.42),(28,h*.42),(27,h*.62),(30,h)])*S; cv2.fillPoly(o,[q.astype(np.int32)],1); cv2.fillPoly(o,[(np.array([(17,h),(18,h*.6),(18,h*.4),(24,h*.4),(23,h*.62),(25,h)])*S).astype(np.int32)],2); D(20,h*.27,12.5,h*.20,1); D(20,h*.27,11,h*.175,2)
    for i in range(4): D(11+i*6,h*.17,3.9,h*.085,1); D(11+i*6,h*.165,2.9,h*.06,3)
    D(13,h*.33,7,h*.055,1,14); D(13.5,h*.325,5.6,h*.036,3,14); D(22,h*.30,5,h*.06,3); D(21,h*.62,2,h*.14,3)
    q=o.reshape(h,S,w,S).transpose(0,2,1,3).reshape(h*w,-1); b=np.array([np.bincount(v,minlength=5).argmax() for v in q]).reshape(h,w); r=np.zeros((h,w,4),np.uint8); C=[H('3a1420')]+FI; m=b>0; r[m,:3]=np.array([FI[0],FI[0],FI[1],FI[2],FI[3]])[b[m]]; r[m,3]=255; e=m&~ndi.binary_erosion(m); r[e,:3]=H('6a1c18'); return r
def water(L,seed=3,H_=30):
    """the special of the axe: water of the ogre island, from left to right"""
    Y,X=np.mgrid[0:H_,0:L].astype(float); m=H_/2+np.sin(X*.11)*1.6; w=9.5+1.4*np.sin(X*.21+1)+np.sin(X*.37); w=w*np.clip((X+5)/16.,0,1)*1.; d=np.abs(Y-m)/np.maximum(w,.1); o=np.zeros((H_,L,4),np.uint8); n=np.sin(X*.19+np.sin(Y*.6)*1.4)+np.sin(X*.07+Y*.45+2); C=lambda M,k:o.__setitem__(M,(*WA[k],255)); C(d<1,2); C((d<.8)&(n>-.6),1); C((d<.72)&(n>.7),3); C((d<.6)&(n<-1.2),0); C((d<1)&(d>.80),4); C((d<1)&(d>.86)&(Y<m),5); C((d<.75)&(np.abs(np.sin(X*.13+Y*.8))<.10),4); r=np.random.RandomState(seed)
    for _ in range(L//4): x=r.randint(6,L-3); y=int(np.clip(m[0,x]+r.choice([-1,1])*(w[0,x]+r.randint(1,6)),0,H_-2)); k=1+(r.rand()<.4); o[y:y+k,x:x+k]=(*WA[4+r.randint(2)],255)
    return o
def moves():
    M=[]
    # 1 seven fists
    s=Pic(); s.put(P1['fight'],120,142); f=cut(F1,(3,50,24,72))[:,::-1]; f_=P1['fight']; h=hero('hurt_left'); s.put(h,232,140)
    for i,(x,y) in enumerate(((172,70),(186,92),(176,112),(196,78),(202,104),(212,88))): s.lines(x-46,y,3,40,H('d0aea8'),i,8); s.put(f,x,y,.55+.08*i,None,False,False)
    s.arc(212,92,16,-80,80,3,H('f7efe0'),1.); M.append(s)
    # 2 behind you
    s=Pic(1300,440); 
    for i,x in enumerate((60,96,134,176)): s.put(P1['side'][:,::-1],x,128+i*3,.14+.10*i,H('ee6a22'),True,False)
    s.put(P1['fight'],236,142); s.put(hero('idle_left',0),170,146); s.halo(236,90,50,FI[1],.16); M.append(s)
    # 3 open hands
    s=Pic(1540,430); s.put(P1['fight'],150,142); s.put(hero('attack_left',1),216,144); s.arc(196,88,26,-110,60,3,H('f2ecf8'),.9); s.halo(186,78,30,H('fff0c8'),.55)
    for a in range(0,360,30): 
        for r_ in range(12,24): x,y=int(186+math.cos(math.radians(a))*r_),int(78+math.sin(math.radians(a))*r_); s.o[y,x]=H('fff6dc')
    M.append(s)
    # 4 the shoulder
    s=Pic(1540,360); s.put(P1['fight'],214,140); s.lines(0,88,34,150,H('b09aa8'),5,90); s.halo(180,70,34,FI[1],.35); r=np.random.RandomState(3)
    for _ in range(26): x,y=214+r.randint(18,66),r.randint(40,136); k=r.randint(2,8); s.o[y:y+k,x:x+k]=H('6b5070'); s.o[y,x:x+k]=H('b8929f')
    s.put(hero('run_down',2),78,150); M.append(s)
    # 5 hands out of the floor
    s=Pic(dim=.70); s.put(P2['front',0],72,128); lf=lavafist(); 
    for x,y in((140,150),(178,112),(214,152),(252,118)): m=((s.X-x)/19.)**2+((s.Y-y)/7.)**2<1; s.lava(m,x); s.put(lf,x,y+2,1.,None,True,False); s.halo(x,y-24,34,FI[1],.18)
    s.put(hero('run_left',1),284,140); m=((s.X-196)/20.)**2+((s.Y-134)/8.)**2; s.o[(m<1)&(m>.7)]=FI[2]; M.append(s)
    # 6 the floor goes
    s=Pic(dim=.62); r=np.random.RandomState(8); pl=np.zeros((s.h,s.w),bool); S_=((60,136,46,18),(150,150,34,14),(222,140,36,15),(268,108,28,12),(96,96,30,12),(178,104,34,13))
    for x,y,a,b in S_: q=np.array([(x+math.cos(t)*a*(.85+r.rand()*.2),y+math.sin(t)*b*(.85+r.rand()*.2)) for t in np.linspace(0,6.28,11)[:-1]],np.int32); z=np.zeros((s.h,s.w),np.uint8); cv2.fillPoly(z,[q],1); pl|=z>0
    keep=s.o.copy()/.62*.86; low=np.roll(pl,5,0); s.lava(np.ones((s.h,s.w),bool),4,(4.4,2.,.7)); s.o[low&~pl]=H('33233f'); s.o[np.roll(pl,5,0)&~np.roll(pl,4,0)]=H('150e1f'); s.o[pl]=keep[pl]; s.o[pl&~np.roll(pl,1,0)]=H('b8929f'); s.put(P2['fight',1],222,142); s.put(hero('run_left',3),62,140); M.append(s)
    # 7 hundred fists
    s=Pic(dim=.60); s.put(P2['back',0],150,106); lf=lavafist(40)[::-1]; r=np.random.RandomState(6)
    for x,y in((34,60),(80,104),(120,140),(204,128),(236,70),(266,130),(48,146),(180,60) if 0 else (284,96)): q=((s.X-x)/15.)**2+((s.Y-y-4)/5.)**2<1; s.o[q]*=.45; s.put(lf[:,:],x,y,1.,None,True,False); s.lines(x-1,y-60,1,3,FI[2]); [s.o.__setitem__(np.s_[max(0,y-52-k*5):max(0,y-49-k*5),x-7+k*3:x-5+k*3],FI[1]) for k in range(5)]
    s.put(hero('run_right',2),158,150); M.append(s)
    # 8 the black sun
    s=Pic(dim=.34); s.halo(150,48,120,FI[1],.55); d=np.hypot(s.X-150,s.Y-32); n=np.sin(s.X*.4+s.Y*.3)+np.sin(s.X*.17-s.Y*.5); s.lava(d<27+n,9); s.o[(d<25)&(d>21)&(n>0)]=FI[3]; s.put(P2['front',1],150,136,1.,None,True,False); 
    for rr in(66,100): e=np.hypot((s.X-150),(s.Y-150)/.34); s.o[np.abs(e-rr)<2.4]=FI[1]; s.o[np.abs(e-rr)<1]=FI[3]
    s.put(hero('idle_left'),262,146); M.append(s)
    # 9 water
    s=Pic(dim=.80); g=P1['fight'].copy(); on=g[...,3]>0; l=g[...,:3]@np.array((.3,.59,.11)); red=(g[...,0].astype(int)-g[...,2]>40); g[on,:3]=np.stack([np.interp(l,[20,90,180],[H(c)[i] for c in('2a3145','6f7f95','c9dbe2')]) for i in range(3)],-1)[on]; s.put(g,218,142); w=water(98); s.put(w,150,112,1.,None,False,False); s.halo(202,110,30,WA[5],.5); r=np.random.RandomState(4)
    for _ in range(12): x,y,k=202+r.randint(-20,44),r.randint(16,70),r.randint(5,12); s.halo(x,y,k*1.7,H('e6eef2'),.5)
    s.put(hero('cast_right',1),70,142); ax=WX.axe(); a=np.array(Image.fromarray(ax).resize((31,48),0).rotate(-62,expand=True,resample=0)); s.put(a,92,114,1.,None,False,False); M.append(s)
    return M
if __name__=='__main__':
    M=moves(); o=Image.new('RGB',(PW*3*3+20,PH*3*3+20))
    for i,s in enumerate(M): o.paste(s.img(),(i%3*(PW*3+10),i//3*(PH*3+10)))
    o.save('/tmp/k4/moves.png')
