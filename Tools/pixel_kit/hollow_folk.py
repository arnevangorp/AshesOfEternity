"""Everybody on the shore of the third island: five older, stranger ones of you, and the first undead, made from the owner's own drawings (ConceptArt/Undead) in few clean tones.
Run it: writes the pictures for the designs."""
import re,json,os,sys,math,pickle,numpy as np,cv2
from PIL import Image
from scipy import ndimage as ndi
HERE=os.path.dirname(os.path.abspath(__file__)); A=f'{HERE}/../../Game/assets/characters/'; H=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)])
def frames(d,n='player'):
    t=open(f'{A}{d}/{n}_frames.tres').read(); im=np.array(Image.open(f'{A}{d}/{n}.png').convert('RGBA')); sub={m.group(1):tuple(map(int,map(float,m.group(2).split(', ')))) for m in re.finditer(r'id="([^"]+)"\]\natlas = [^\n]*\nregion = Rect2\(([^)]*)\)',t)}
    return {k:[im[y:y+h,x:x+w].copy() for x,y,w,h in(sub[q] for q in re.findall(r'SubResource\("([^"]+)"\)',f))] for f,k in re.findall(r'"frames": \[(.*?)\],\s*"loop": \w+,\s*"name": &?"(\w+)"',t,re.S)}
def npc(n): j=json.load(open(f'{A}npcs/{n}/{n}.json')); w,h=j['frame'][:2]; return np.array(Image.open(f'{A}npcs/{n}/{n}.png').convert('RGBA'))[:h,:w].copy()
def lum(o): return o[...,:3]@np.array((.3,.59,.11))
def cloth(o,cols,y0=24,keep=None):
    """other clothes: everything that is not skin or hair gets its tones from cols"""
    o=o.copy(); a=o[...,3]>0; r,g,b=[o[...,i].astype(int) for i in range(3)]; Y=np.mgrid[0:o.shape[0],0:o.shape[1]][0]; top=np.where(a.any(1))[0][0]; skin=(r>178)&(r-b>26)&(r-b<92)&(g>120); hair=(np.abs(r-b)<34)&(lum(o)>140); m=a&~skin&~(hair&(Y<top+y0)); l=lum(o); v=np.clip((l-20)/170.,0,.999)*len(cols); C=np.array([H(c) for c in cols]); o[m,:3]=C[v.astype(int)][m]; return o
def px(o,pts,c):
    for x,y in pts:
        if 0<=y<o.shape[0] and 0<=x<o.shape[1]: o[y,x]=(*H(c),255)
def R(o,x0,y0,x1,y1,c): o[max(0,y0):y1,max(0,x0):x1]=(*H(c),255)
def grow(o,l,r,t,b): return np.pad(o,((t,b),(l,r),(0,0)))
def pale(o,k=.35,c='8fa4c8'): o=o.copy(); m=o[...,3]>0; o[m,:3]=(o[m,:3]*(1-k)+H(c)*k).astype(np.uint8); return o
def head(o): a=o[...,3]>0; y=np.where(a.any(1))[0][0]; xs=np.where(a[y+6])[0]; return int(xs.mean()),y
def fisher():
    """he lives in the house in the water. He came by boat, and has been waiting for the next one ever since"""
    o=cloth(npc('npc_oldwanderer'),('1c2a3e','27405a','356076','4b8490','6fa8a8')); o=grow(o,6,22,16,0); x,y=head(o); R(o,x-13,y+4,x+14,y+6,'8a6e58'); R(o,x-13,y+4,x+14,y+5,'c4a27c'); R(o,x-7,y-1,x+8,y+4,'a88866'); R(o,x-7,y-1,x+8,y,'d8bc94'); R(o,x-7,y+3,x+8,y+4,'6a4a52')
    for i in range(46): px(o,[(x+9+i//2,y+34-i)],'9a7460'); 
    for i in range(30): px(o,[(x+31,y-11+i)],'b8d0dc')
    px(o,[(x+31,y+19),(x+30,y+20),(x+31,y+20),(x+32,y+20)],'8ff8dc'); return o
def echo():
    """he only says your own last words back to you. His hair grew over his eyes, he does not need them"""
    o=frames('player')['idle_down'][0]; o=cloth(o,('241f3c','3a3458','544c78','746a98','9a90b8')); x,y=head(o); r=np.random.RandomState(3)
    for i in range(-7,8): L=9+r.randint(0,4)+(9 if abs(i)>4 else 0); R(o,x+i,y+5,x+i+1,y+8+L,('c4bcd8','a9a0c4','ded8ec')[i%3])
    o=pale(o,.22); h=o.shape[0]; b=np.where((o[...,3]>0).any(1))[0][-1]
    for yy in range(b-16,b+1):
        for xx in range(o.shape[1]):
            if r.rand()<(yy-b+17)/15.*.8: o[yy,xx]=0       # his legs are nearly gone
    return o
def keeper():
    """he keeps the lanterns burning. Nobody asked him, and nobody knows what they burn on"""
    o=cloth(npc('npc_oldwanderer'),('1a1830','2c2a4c','474470','69659a','938ec0')); o=grow(o,10,16,4,0); x,y=head(o); X=x+17
    R(o,x+9,y+30,X+1,y+32,'5c5290'); R(o,X-3,y+31,X+5,y+33,'3a3e68'); R(o,X-3,y+33,X+5,y+44,'1c6a78'); R(o,X-2,y+34,X+4,y+43,'35c4b0'); R(o,X-1,y+35,X+3,y+42,'8ff8dc'); R(o,X,y+37,X+2,y+41,'f2fffa'); R(o,X-3,y+44,X+5,y+46,'3a3e68')
    m=(o[...,3]>0); q=m&~np.roll(m,-1,1); q[:, :x]=False; q[:y+22]=False; o[q,:3]=(o[q,:3]*.4+H('8ff8dc')*.6).astype(np.uint8); return o
def false_():
    """he is sure that HE is the real one, and that you are the old one. He has made your sword out of a plank"""
    o=frames('player')['idle_down'][0]; o=grow(o,16,6,4,0); x,y=head(o); r=np.random.RandomState(6); [R(o,x+i,y+8,x+i+1,y+16+r.randint(0,6),('b8b0c0','d6d0da')[i%2]) for i in(-9,-8,-7,7,8,9)]; o=pale(o,.16,'a890c0')
    px(o,[(x-3,y+15),(x-2,y+16),(x-1,y+16),(x,y+16),(x+1,y+16),(x+2,y+16),(x+3,y+15)],'3a2030')          # the smile
    for i in range(30): R(o,x-12-i//3,y+42-i,x-9-i//3,y+43-i,('8a6456','a87e66')[i%7<5])
    R(o,x-15,y+38,x-6,y+40,'6a4650'); a=o[...,3]>0; k=(r.rand(*a.shape)<.05)&a; k[:y+20]=False; o[k,:3]=H('4a3850'); return o
def sitter():
    """he counts everybody who comes past. He has lost count, and begins again with you"""
    o=cloth(npc('npc_oldwanderer_sit'),('2a2240','43385c','62547c','85769e','aa9cc0')); o=grow(o,8,8,2,12); x,y=head(o); r=np.random.RandomState(2)
    for i in range(-6,7): L=26+int(10*math.cos(i*.4))+r.randint(0,4); [px(o,[(x+i+int(math.sin(k*.22)*1.5*(k/20.)),y+14+k)],('d8d2e6','bdb6d2','eeeaf6')[(i+k//5)%3]) for k in range(L)]
    return o
def other():
    """the last one: you, but in the black cloak with the hood down, and tired of waiting. Your own head and your own scarf (black now) on the shoulders of the cloak, the hood lies in folds behind the neck"""
    C=[H(c) for c in('07070b','0e0f16','181a24','252834','363b4b','4e566c','7b86a0')]; o=frames('player_blackcloak')['idle_down'][0].copy(); f=frames('player')['idle_down'][0]; fx,fy=head(f); x,y=head(o); hh,ww=o.shape[:2]; Y,X=np.mgrid[0:hh,0:ww]; D=4
    o[(Y<y+16)&(np.abs(X-x)<14)]=0; m=(o[...,3]>0)&(Y>=y+15)&(Y<y+23)&(np.abs(X-x)<9); o[m,:3]=C[2]
    def fold(cx,cy,a,b,c): m=((X-cx)/a)**2+((Y-cy)/b)**2<=1; o[m,:3]=c; o[m,3]=255
    fold(x,y+19,10.6,5.6,C[5]); fold(x+.6,y+19.6,10.2,5.4,C[3]); fold(x+.6,y+19.4,8,4,C[1])                                         # the hood that lies in the neck
    sc=f[fy+13:fy+22,fx-9:fx+10].copy(); a=sc[...,3]>0; r,g,b=[sc[...,i].astype(int) for i in range(3)]; a&=(b>=r-6); v=lum(sc); t=np.digitize(v,(62,84,104,124)); z=o[y+13+D:y+22+D,x-9:x+10]; z[a,:3]=np.array(C)[np.clip(t+1,1,5)][a]; z[a,3]=255
    hd=f[fy:fy+15,fx-10:fx+11].copy(); a=hd[...,3]>0; r,g,b=[hd[...,i].astype(int) for i in range(3)]; scarf=(np.mgrid[0:15,0:21][0]>12)&~((r>140)&(r-b>20)); a&=~scarf; z=o[y+D:y+D+15,x-10:x+11]; z[a]=hd[a]; hair=a&(np.abs(r-b)<34)&(lum(hd)>120); z[hair,:3]=np.clip(z[hair,:3]*np.array((.80,.80,.95)),0,255).astype(np.uint8)
    for dx in(-1,2): z[10,10+dx-1]=(*H('b070ff'),255)
    return o
def drawn(f,box,tall,n=9,wide=1.,thr=20,med=5,seed=1,dark=.0,sat=1.1):
    """from a drawing of the owner to the pixels of the game: few clean tones, no line around it. tall = height in pixels"""
    a=np.array(Image.open(f).convert('RGB')); x0,y0,x1,y1=box; a=a[y0:y1,x0:x1]; bg=np.median(np.concatenate([a[:6].reshape(-1,3),a[:, :6].reshape(-1,3)]),0); d=np.abs(a.astype(int)-bg).sum(2); m=ndi.binary_opening(d>thr,iterations=1); m=ndi.binary_closing(m,iterations=2); lb,c=ndi.label(m); sz=ndi.sum(m,lb,range(1,c+1)); m=np.isin(lb,1+np.where(np.array(sz)>120)[0]); ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; a=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; m=m[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
    S=8; h=tall*S; w=int(a.shape[1]*h/a.shape[0]*wide)//S*S; I=cv2.resize(cv2.bilateralFilter(a,7,34,5),(w,h),interpolation=cv2.INTER_CUBIC if h>a.shape[0] else cv2.INTER_AREA); M=cv2.resize(m.astype(np.uint8),(w,h),interpolation=cv2.INTER_NEAREST)>0; lab=cv2.cvtColor(I,cv2.COLOR_RGB2LAB).astype(np.float32); p=lab[M]; cv2.setRNGSeed(seed); _,k,cen=cv2.kmeans(p[::7],n,None,(3,40,.2),4,cv2.KMEANS_PP_CENTERS); idx=np.argmin(((p[:,None]-cen[None])**2).sum(2),1); q=np.zeros((h,w),np.uint8); q[M]=idx+1; q=np.where(M,cv2.medianBlur(q,med),0); acc=np.stack([(q==i).reshape(h//S,S,w//S,S).sum((1,3)) for i in range(n+1)],-1).astype(float); L=cen[:,0]; acc[...,1:]*=1+.35*np.abs(L-L.mean())/max(1,np.ptp(L)); on=acc[...,1:].sum(-1)>S*S*.42; b=acc[...,1:].argmax(-1); C=cv2.cvtColor(np.clip(cen,0,255).astype(np.uint8)[None],cv2.COLOR_LAB2RGB)[0].astype(float); g=C.mean(1,keepdims=True); C=np.clip(g+(C-g)*sat,0,255); mid=np.average(C.mean(1)); C=np.clip(mid+(C-mid)*1.22+6,0,255); o=np.zeros((h//S,w//S,4),np.uint8); o[on,:3]=C[b][on].astype(np.uint8); o[on,3]=255; nb=ndi.convolve(on.astype(int),[[0,1,0],[1,0,1],[0,1,0]],mode='constant'); o[nb==0]=0; return o
def undead():
    import glob; D=f'{HERE}/../../ConceptArt/Undead/'; f=glob.glob(D+'35ab841a*')[0]; g=glob.glob(D+'23ff486c*')[0]
    return dict(wisp=drawn(f,(90,200,370,720),30,7),ghoul=drawn(f,(440,160,940,880),33*1,8,1.08),guard=drawn(f,(1040,0,1774,887),48,9),caller=drawn(g,(0,120,400,880),44,9),sentinel=drawn(g,(420,0,1010,860),62,10))
def everybody():
    two=lambda o:o[:,:,:]                                                   # the people are already in game pixels (1 of theirs = 1 of ours)
    return {**{k:f() for k,f in dict(fisher=fisher,echo=echo,keeper=keeper,false=false_,sitter=sitter,cloak=other).items()},**undead()}
if __name__=='__main__':
    D=everybody(); T=lambda o:(lambda a:o[np.where(a.any(1))[0][0]:np.where(a.any(1))[0][-1]+1,np.where(a.any(0))[0][0]:np.where(a.any(0))[0][-1]+1])(o[...,3]>0); D={k:T(v) for k,v in D.items()}; print({k:v.shape for k,v in D.items()}); pickle.dump(D,open('/home/claude/v/hollow_folk.pkl','wb')); W=Image.new('RGB',(1500,620),(52,66,98)); x=6;y=6;hh=0
    for k,o in D.items():
        im=Image.fromarray(o); im=im.resize((im.width*4,im.height*4),0)
        if x+im.width>1490: x=6; y+=hh+14; hh=0
        W.paste(im,(x,y),im); x+=im.width+22; hh=max(hh,im.height)
    W.save('/tmp/k4/folk.png')
