"""The Last Shadow in the pixels of the other bosses: put together from pieces of the owner's own pixel drawings. Hood, mantle, belt and keys = Death's robe (Main character 73203f24, the sixth figure), gown and sleeve = Undead 23ff486c,
torn cape = Volcano 8e301a86, scythe = Weapons 6f218e98. Read point by point like the ogres: few tones, clear folds, pale trim, no black lines. Same picture(**k) as oldshadow.py (the first, smooth version)."""
import numpy as np,math,cv2,functools,warnings; from PIL import Image
warnings.simplefilter('ignore'); CA='/home/claude/proj/ConceptArt/'; W,H,GY,CX=324,240,188,152
R=lambda s:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in s.split()])
CLOTH=R('120e22 1d1733 2b224a 3d3166 544485 7160a8 9484c8'); CAPE=R('151029 221a3f 33275c 48387d 6350a0 8570c0 aa9ade'); TRIM=R('4a3f6c 7a6e9c a99fc4 d2cbe2 f2eefa'); STEEL=R('2a2148 463a70 6d60a0 9d92cc cdc6ee ffffff')
F=dict(a='Main character/73203f24-32bf-4ee3-aacd-d62ea6f7c6a0.png',b='Undead/23ff486c-aaf6-476f-8482-f160bc171c16.png',v='Volacno/8e301a86-723b-4339-8244-ac851ebbdafa.png',w='Weapons/6f218e98-894c-4e42-a444-eb68e798edeb.png')
@functools.lru_cache(8)
def sheet(n):
    a=np.array(Image.open(CA+F[n]).convert('RGB')); bg=cv2.GaussianBlur(np.median(a[:40,:40].reshape(-1,3),0)[None,None].repeat(3,0).repeat(3,1).astype(np.float32),(3,3),0)[0,0]; d=np.abs(a.astype(int)-bg).sum(2); m=(d>(30 if n!='v' else 26)).astype(np.uint8)
    if n in 'av': m[(a.astype(int).sum(2)<bg.sum()-24)]=1
    return a,cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
@functools.lru_cache(64)
def mask(n,poly,no,solid):
    a,m=sheet(n); pm=np.zeros(m.shape,np.uint8); cv2.fillPoly(pm,[np.array(poly,np.int32)],1); [cv2.fillPoly(pm,[np.array(q,np.int32)],0) for q in no]; return a,(pm if solid else pm&m)
def piece(o,n,poly,at,to,p,ramp,sx=1.,sy=1.,rot=0.,flip=False,lo=None,hi=None,gam=1.,trim=False,wave=0.,ph=0.,sway=0.,solid=False,dark=0,no=()):
    a,k=mask(n,tuple(poly),tuple(map(tuple,no)),solid); t=math.radians(rot); q=np.array(poly,float); u,v=(q[:,0]-at[0])/p*sx*(-1 if flip else 1),(q[:,1]-at[1])/p*sy; ox,oy=u*math.cos(t)-v*math.sin(t)+to[0],u*math.sin(t)+v*math.cos(t)+to[1]; e=3+int(abs(sway)*1.3); f=3+int(abs(wave)*1.6)
    x0,x1,y0,y1=max(0,int(ox.min())-e),min(o.shape[1],int(ox.max())+e),max(0,int(oy.min())-f),min(o.shape[0],int(oy.max())+f); full=np.zeros(o.shape[:2],bool)
    if x1<=x0 or y1<=y0: return full
    y,x=np.mgrid[y0:y1,x0:x1]; q=5; f=(np.arange(q)+.5)/q-.5; C=[];K=[]
    for v in f:
        for u in f:
            X,Y=x+u-to[0],y+v-to[1]
            if wave: Y=Y+np.round(wave*np.sin(X*.07+ph)*np.clip(-X/50.,0,1.5))
            if sway: X=X+np.round(sway*np.clip(Y/50.,0,1.2)*np.sin(ph+Y*.05))
            X,Y=X*math.cos(t)+Y*math.sin(t),-X*math.sin(t)+Y*math.cos(t); X=X/sx*(-1 if flip else 1); Y=Y/sy; i,j=np.round(at[0]+X*p).astype(int),np.round(at[1]+Y*p).astype(int); ok=(i>=0)&(i<k.shape[1])&(j>=0)&(j<k.shape[0]); i,j=i*ok,j*ok; C.append(a[j,i]); K.append(k[j,i]*ok)
    C=np.array(C).astype(np.float32); K=np.array(K)>0; on=K.mean(0)>=.5
    if not on.any(): return full
    c=C[:,on]; c[~K[:,on]]=np.nan; c=np.nanmedian(c,0); l=c@np.array([.3,.55,.15]); lo=np.percentile(l,4) if lo is None else lo; hi=np.percentile(l,97) if hi is None else hi
    g=np.clip((l-lo)/(hi-lo),0,1)**gam; col=ramp[np.clip(g*len(ramp)-dark,0,len(ramp)-1).astype(int)]
    if trim: e=(l>118)&(c[:,0]-c[:,2]>-4); col=np.where(e[:,None],TRIM[np.clip(((l-118)/22).astype(int),0,4)],col)
    s=o[y0:y1,x0:x1]; s[on,:3]=col; s[on,3]=255; full[y0:y1,x0:x1]=on; return full
LONG=[(430,140),(330,150),(300,210),(250,330),(60,470),(80,560),(60,690),(100,790),(230,815),(360,790),(400,690),(372,545),(352,545),(352,340),(440,300)]
FRONT=[(430,140),(330,150),(300,210),(250,330),(60,470),(80,560),(60,690),(100,790),(200,690),(300,640),(352,545),(352,340),(440,300)]
GOWN=[(1060,835),(1090,740),(1190,620),(1330,430),(1360,330),(1480,330),(1510,430),(1640,600),(1745,700),(1745,835)]
MANTLE=[(1700,205),(1735,195),(1825,195),(1860,205),(1890,300),(1935,480),(1930,600),(1912,655),(1880,690),(1855,610),(1810,600),(1790,615),(1765,600),(1700,610),(1680,690),(1630,660),(1615,600),(1620,470),(1660,290)]
BOOTS=[(1715,612),(1845,612),(1845,720),(1715,720)]
HOOD=[(1775,40),(1830,70),(1862,150),(1862,185),(1845,215),(1790,212),(1762,212),(1705,215),(1688,185),(1690,150),(1720,70)]
FACE=[(1777,112),(1808,128),(1822,150),(1826,178),(1800,206),(1752,206),(1726,178),(1730,150),(1746,126)]
SLEEVE=[(1490,235),(1548,228),(1600,325),(1642,395),(1642,468),(1585,455),(1545,365),(1500,330)]; DRAPE=[(1535,345),(1590,335),(1592,420),(1560,640),(1528,640),(1522,430)]
def scythe(o,a,b,size=1.,flip=1):
    """pole and blade of his own scythe drawing; a = below, b = where the blade begins"""
    a,b=np.array(a,float),np.array(b,float); L=np.hypot(*(b-a)); d=(b-a)/L; r=math.degrees(math.atan2(d[0],-d[1])); fl=flip<0
    piece(o,'w',[(690,385),(790,385),(790,1335),(690,1335)],(725,390),tuple(b),935/L,STEEL,rot=r,flip=fl,lo=40,hi=205,sx=1.6)
    piece(o,'w',[(620,120),(1010,120),(1010,420),(620,420)],(724,392),tuple(b),7.6/size,STEEL,rot=r,flip=fl,lo=70,hi=225)
REST=dict(cape=0.,ph=0.,rot=0.,hand=None,eyes=1,sink=0,lean=0,rise=0,kneel=0,cx=1.,sc=((CX+34,GY-6),(CX+37,78)),scs=1.,scf=1,cf=1.)
def picture(**k):
    P={**REST,**k}; o=np.zeros((H,W,4),np.uint8); up=int(round(P['rise'])); dn=int(P['kneel']*20); g=GY-up; le=P['lean']; cx=CX; ph=P['ph']; t=g+dn-104; w=2.+P['cape']
    # the cape in the wind: a dark layer that hangs close to him, one in the middle, a light one on top
    c=np.zeros_like(o); piece(c,'v',LONG,(420,170),(cx+4+le,t+6),5.0,CAPE,sx=1.1,sy=.86,rot=10+P['rot']*.6,lo=36,hi=118,wave=w*.7,ph=ph+2.1,dark=1.9)
    piece(c,'v',LONG,(420,170),(cx-2+le,t+10),4.7,CAPE,rot=46+P['rot'],sy=1.1*P['cx'],lo=36,hi=118,wave=w,ph=ph+1.3,dark=1.1); piece(c,'v',FRONT,(420,170),(cx-3+le,t+5),4.8,CAPE,rot=24+P['rot'],lo=36,hi=118,wave=w,ph=ph)
    n,l,s,_=cv2.connectedComponentsWithStats((c[...,3]>0).astype(np.uint8),connectivity=8); main=l==1+s[1:,4].argmax(); o[main]=c[main]
    hs=(g+dn)-(t+36); piece(o,'b',GOWN,(1420,340),(cx+le*.5,t+36),495/hs,CLOTH,sx=.72,lo=34,hi=128,gam=.9,sway=.8+P['cape']*.18,ph=ph)
    if P['hand']: arm(o,P,(cx+le,t),back=True)
    piece(o,'a',MANTLE,(1777,200),(cx+le,t),5.0,CLOTH,sx=1.1,rot=le*.7,lo=42,hi=126,trim=True,sway=.5+P['cape']*.1,ph=ph,no=(BOOTS,))
    if P['hand']: q=piece(np.zeros_like(o),'a',[(1828,350),(1880,350),(1880,475),(1828,475)],(1777,200),(cx+le,t),5.0,CLOTH,sx=1.1,rot=le*.7,solid=True,sway=.5+P['cape']*.1,ph=ph); q&=o[...,3]>0; v=(np.arange(W)[None,:]+0*np.arange(H)[:,None]); o[q,:3]=CLOTH[np.where(v%4==1,1,0)][q]
    # head: a hood with nobody in it
    hx,hy=cx+le*1.35,t+6; piece(o,'a',HOOD,(1777,212),(hx,hy),6.7,CLOTH,rot=le*.9,lo=42,hi=132,trim=True); piece(o,'a',FACE,(1777,212),(hx,hy),6.7,R('0a0716'),rot=le*.9,solid=True)
    if P['kneel']>.02:      # what lies on the ground ends in rags, not in a line
        n=np.random.RandomState(8).rand(W//4+2); e=np.interp(np.arange(W),np.arange(len(n))*4,n)*9*min(P['kneel']*2,1.)+np.clip((CX-24-np.arange(W))*.05,0,5); o[np.arange(H)[:,None]>GY+2-e[None,:].round()]=0
    if P['hand']: arm(o,P,(cx+le,t))
    elif P['sc']: scythe(o,*P['sc'],P['scs'],P['scf'])
    if P['eyes']:
        ex,ey=int(round(hx)),int(round(hy))-8
        for x,s in((ex-4,1),(ex+2,-1)): o[ey,x:x+3]=(*STEEL[5],255); o[ey+1,x+(s>0):x+2+(s>0)]=(*CAPE[6],255); o[ey-1,(x if s>0 else x+2)]=(*CAPE[5],255)
    if P['sink']: s=int(P['sink']); o=np.roll(o,s,0); o[:s]=0; o[GY+1:]=0
    return o
def arm(o,P,c,back=False):
    x0,y0=c[0]+16,c[1]+17; x1,y1=P['hand']; d=np.array((x1-x0,y1-y0)); L=max(np.hypot(*d),8.); r=math.degrees(math.atan2(d[1],d[0]))-math.degrees(math.atan2(425-262,1606-1512)); p=max(188/L,4.3)
    if back: ex,ey=x0+d[0]*.62,y0+d[1]*.62; piece(o,'b',DRAPE,(1555,350),(ex,ey+1),8.2,CLOTH,rot=-min(max(P['cape'],-4),8)*-2.,lo=32,hi=110,trim=False,sx=1.5,sway=.6,ph=P['ph']); return
    if P['sc']: scythe(o,*P['sc'],P['scs'],P['scf'])
    e=np.zeros_like(o); piece(e,'b',SLEEVE,(1512,262),(x0,y0),p,CLOTH,rot=r,lo=30,hi=118,trim=True,sx=1.,sy=1.); m=e[...,3]>0; o[m]=e[m]
    # his hand around the pole
    x,y=int(round(x1)),int(round(y1))
    for j,row in enumerate(((-2,3,2),(-3,3,3),(-3,3,2),(-2,3,1))): o[y-2+j,x+row[0]:x+row[1]]=(*TRIM[row[2]],255)
if __name__=='__main__':
    import json,sys; z=5; L=[picture(),picture(hand=(CX+31,GY-54),sc=((CX+33,GY-6),(CX+31,72))),picture(hand=(CX+36,GY-90),sc=((CX+36,GY-48),(CX+36,20)),rise=6,cape=4)]
    S=Image.new('RGB',(2100,2*H*z),(62,74,86)); 
    for i,o in enumerate(L[:2]): im=Image.fromarray(o).crop((0,0,210,H)).resize((210*z,H*z),0); S.paste(im,(i*1050,0),im)
    x=20
    for n in('magma_knight','azrael','reader'):
        G='../../Game/assets/characters/enemies/'; j=json.load(open(G+n+f'/{n}.json')); q=Image.open(G+n+f'/{n}.png').convert('RGBA').crop((0,0,*j['frame'][:2])); q=q.crop(q.getbbox()); q=q.resize((q.width*z,q.height*z),0); S.paste(q,(x,H*z+10),q); x+=q.width+20
    S.save('/tmp/h/v.png')
