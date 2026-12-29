"""Azrael in the pixels of the ogres: 1 pixel = 2 game pixels, clear shapes, calm colours, like Gorath and the King (owner, 2026-12-28). The same figure as the approved mix (azrael_kit.py):
robe, armour and arms are the owner's own drawing, with the torn wing, the cloth over his eyes, the golden halo and the greatsword. Every layer becomes a map of colour numbers;
the layers move at the large size and only the finished picture is made small. python3 azrael_ogre.py [show]   writes assets/characters/enemies/azrael_fallen"""
import sys; SHOW=sys.argv[1:]
from azrael_kit import *; import azrael_kit as K, json
R_=lambda *a:[hx(c) if isinstance(c,str) else c for c in a]
CL=R_('1b1729','2a2440','3d3559','574c7a','7568a0','9c8fc4'); TE=R_('3c5f86','5a90b0','86c6d4','c4eef0'); ME=R_('3a354c','5d5872','88839c','b5b0c4','e6e2ee'); HA=R_('5b5f80','8a90b0','b7bdd6','e6eaf5'); GO=R_('8a6236','c99a4e','f2cf7c','fff4cc'); SK=R_('7f85a6','b9bfd8','eef1fa')
PALN=dict(P=CL,T=TE,M=ME,H=HA,G=GO,S=SK,W=R_('171526','2b2645','443f6d','65639c','8f97cc'),D=R_('0f0d18','1f1b30','37325a'),V=R_('4d3f78','7a68ae','a898d4','d6cdf0','ffffff')); BASE={}; PAL=[(0,0,0)]
for k,v in PALN.items(): BASE[k]=len(PAL); PAL+=v
PALA=np.array(PAL,np.uint8); SZ=(K.HH_,K.W_)
def lum(c): a=c[...,3]>0; x=c[...,:3].astype(np.float32); g=x@np.array((.3,.59,.11),np.float32); w=cv2.GaussianBlur(a.astype(np.float32),(0,0),2.); return a,cv2.GaussianBlur(np.where(a,g,0),(0,0),2.)/np.maximum(w,.2)
def tones(o,m,l,mat,ps):
    if m.any(): t=np.percentile(l[m],ps); o[m]=BASE[mat]+np.digitize(l[m],t)
def layer(c,mats):
    """one layer of the drawing as colour numbers"""
    clear(c); a,l=lum(c); o=np.zeros(SZ,np.uint8); r=c[...,:3].astype(int)
    if mats=='own':
        mx,mn=r.max(-1),r.min(-1); L=r@np.array((.3,.59,.11)); teal=a&(r[...,1]>r[...,0]+12)&(L>70); met=a&~teal&(mx-mn<34)&(L>96); met=ndi.binary_dilation(met,iterations=2)&a&~teal; tones(o,a&~teal&~met,l,'P',(24,48,70,86,96)); tones(o,teal,l,'T',(20,55,88)); tones(o,met,l,'M',(6,24,55,86))
    elif mats=='wing': teal=a&(r[...,1]>r[...,0]+22)&(r.sum(-1)>330); tones(o,a&~teal,l,'W',(26,52,76,93)); tones(o,teal,l,'T',(15,50,85))
    elif mats=='bones': mx,mn=r.max(-1),r.min(-1); L=r@np.array((.3,.59,.11)); bo=ndi.binary_dilation(a&(mx-mn<36)&(L>98),iterations=3)&a; teal=a&~bo&(r[...,1]>r[...,0]+22)&(r.sum(-1)>330); tones(o,a&~teal&~bo,l,'W',(26,52,76,93)); tones(o,teal,l,'T',(15,50,85)); tones(o,bo,l,'M',(4,16,40,72))
    elif mats=='sword': mx,mn=r.max(-1),r.min(-1); go=a&(r[...,0]>r[...,2]+18); tones(o,a&~go,l,'V',(16,42,66,86)); tones(o,go,l,'G',(20,60,90))
    else: k,ps=mats; tones(o,a,l,k,ps)
    return o
def over(o,b): m=b>0; o[m]=b[m]
def scaled(b,k,cx,cy,ky=None): M=np.array([[k,0,(1-k)*(cx+OX)],[0,ky or k,(1-(ky or k))*(cy+OY)]],np.float32); return cv2.warpAffine(b,M,(SZ[1],SZ[0]),flags=0)
WTB=np.ones(len(PAL)); 
for k,w in (('M',1.7),('G',1.8),('T',1.1),('H',1.15)): WTB[BASE[k]:BASE[k]+len(PALN[k])]=w
def shrink10(o,S=10):
    h,w=o.shape[0]//S,o.shape[1]//S; q=o[:h*S,:w*S].reshape(h,S,w,S).transpose(0,2,1,3).reshape(h*w,-1); acc=np.zeros((h*w,len(PAL)),np.float32)
    for k in np.unique(o): acc[:,k]=(q==k).sum(1)*WTB[k]
    acc[:,0]*=1.0; return acc.argmax(1).reshape(h,w).astype(np.uint8)
def parts():
    f0=K.feather; T={}
    def fat(c,r,ang,L,w,cs,sd=1,rag=0.,rng=None,curl=0.): return f0(c,r,ang,L,w*1.42,cs,sd,rag,rng,curl)
    K.feather=fat; c=new(); K.wing(c,(392,250),-1,BLUE,1.20,7,rag=2,gone=(2,6),spread=1.12,n1=7,n2=6); T['wing']=layer(c,'wing'); c=new(); K.bones(c,(506,256),1,BLUE,1.16); T['bones']=layer(c,'bones'); K.feather=f0
    c=new(); K.halo(c,X-6,Y-6,112,((-200,-66,0,0,-14),),hot='fff6da',mid='e6cf9c',dk='a08660',w=17); [K.shard(c,X+a,Y+b,t,k*1.6,('a08660','fff0c8')) for a,b,t,k in((70,-112,30,1.1),(116,-52,-50,1.),(144,20,10,.9))]; T['halo']=layer(c,('G',(16,45,80)))
    c=new(); K.hair_back(c,X,Y,SILV,280,sway=-4,wide=56); T['hairb']=layer(c,('H',(48,86,98))); c=new(); K.cloak(c); T['cloak']=np.where(c[...,3]>0,BASE['P']+(c[...,0]>40),0).astype(np.uint8)
    c=new(); K.body(c); T['body']=layer(c,'own'); c=new(); K.pauldrons(c); q=layer(c,'own'); L_=q.copy(); L_[:,X+OX:]=0; R__=q.copy(); R__[:,:X+OX]=0; q=scaled(L_,1.62,400,226); over(q,scaled(R__,1.62,496,226)); T['paul']=q
    c=new(); own(c,[(505,290),(560,300),(640,400),(640,460),(600,470),(560,460),(556,560),(530,560),(524,340)]); T['armr']=layer(c,'own'); c=new(); own(c,[(345,290),(372,300),(360,560),(325,640),(300,640),(318,440),(300,400),(262,420),(270,360),(306,300)]); T['arml']=layer(c,'own')
    c=new(); K.ribbon(c,X,Y,('151320','2b2740','4f486e')); T['ribbon']=scaled(np.where(c[...,3]>0,BASE['D']+1,0).astype(np.uint8),1.25,X,Y,1.5); c=new(); K.hair_top(c,X,Y,SILV,200,part=8,seed=6); q=scaled(layer(c,('H',(24,60,86))),1.22,X,Y); yy,xx=np.mgrid[0:SZ[0],0:SZ[1]]; dx=np.abs(xx-OX-X); dy=yy-OY-Y; q[(dy>34)&(dx<34+np.clip(dy-34,0,120)*.10)]=0; q[(dy>230)]=0; T['hairt']=q; c=new(); K.blade(c,(258,424),90,640); T['sword']=layer(c,'sword'); return T
FACE_=[".hhHHHhh.","hHHWWHHhg","hKKKKKKKg","hkKkkkKkg",".tSssStD.",".tSsDSt..","..SssSD..","..tddDt..","...SsD..."]
def face_(o,x,y):
    T=dict(h=BASE['H']+1,H=BASE['H']+2,W=BASE['H']+3,g=BASE['H'],K=BASE['D'],k=BASE['D']+1,S=BASE['S']+2,s=BASE['S']+1,D=BASE['S'],d=BASE['P']+3,t=BASE['T']+3)
    for j,r in enumerate(FACE_):
        for i,ch in enumerate(r):
            if ch!='.': o[y+j,x+i]=T[ch]
def rgb(o): q=np.zeros((*o.shape,4),np.uint8); q[...,:3]=PALA[o]; q[...,3]=(o>0)*255; return q

T=None
def rot(b,cx,cy,a,sx=1.,sy=1.,dx=0,dy=0):
    r=math.radians(a); c,s_=math.cos(r),math.sin(r); A_=np.array([[c*sx,-s_*sy],[s_*sx,c*sy]]); p=np.array((cx+OX,cy+OY),float); M=np.hstack([A_,(p+(dx,dy)-A_@p)[:,None]]); return cv2.warpAffine(b,M,(SZ[1],SZ[0]),flags=0)
def wave(b,ph,amp,y0,y1,k=.012,lift=0.):
    """cloth: still at y0, moves most at y1"""
    Y_,X_=np.mgrid[0:SZ[0],0:SZ[1]].astype(np.float32); t=np.clip((Y_-OY-y0)/(y1-y0),0,1)**1.4; side=np.clip((X_-OX-446)/330,-1,1); dx=amp*t*np.sin(ph+X_*k-t*2.2)+side*lift*t*50; dy=amp*.45*t*np.cos(ph+X_*k*1.4)*np.abs(side)-lift*t*np.abs(side)*60; return cv2.remap(b,X_-dx,Y_-dy,0,borderMode=cv2.BORDER_CONSTANT)
def picture(ph=0.,bob=0.,wl=0.,wr=0.,ws=1.,sword=122.,amp=9.,lift=0.,hal=0.,air=False,rib=0.):
    o=np.zeros(SZ,np.uint8); d=bob
    over(o,rot(T['wing'],392,250,wl,ws,ws,0,d)); over(o,rot(T['bones'],506,256,wr,ws,ws,0,d)); over(o,rot(T['halo'],X,Y,hal,1,1,0,d*1.5)); over(o,rot(wave(T['ribbon'],ph*1.,0,0,1),X+30,Y,rib,1,1+.12*math.sin(ph),0,d))
    b=np.zeros(SZ,np.uint8); [over(b,T[n]) for n in('cloak','body')]; b=wave(b,ph,amp,420,835,lift=lift); q=np.zeros(SZ,np.uint8)
    over(o,rot(T['hairb'],X,Y,1.2*math.sin(ph-.6),1,1,0,d)); M=rot(b,446,835,0,1,1-d/640.,0,0); over(o,M)
    for n,sd in(('arml',-1),('armr',1)): over(o,rot(wave(T[n],ph+sd,amp*.7,300,640),(360,526)[sd>0],280,sd*1.5*math.sin(ph-.4),1,1,0,d))
    a_=1.5*math.sin(ph-.4); over(o,rot(T['sword'],258,424,sword-90,1,1,12,-30+d)); over(o,rot(T['hand'],360,280,-a_,1,1,0,d)); over(o,rot(T['paul'],X,240,0,1,1,0,d)); over(o,rot(T['hairt'],X,Y,.8*math.sin(ph-.5),1,1,0,d))
    if not air: o[int(836+OY):,:]=np.where(o[int(836+OY):,:]>=BASE['V'],o[int(836+OY):,:],0)
    s=shrink10(o); face_(s,(X+OX)//10-4,int(round((Y+OY+d)/10.))-5); on=s>0; n=sum(np.roll(on,v,(0,1)).astype(int) for v in((0,1),(0,-1),(1,0),(-1,0))); s[on&(n==0)]=0; return s
def anims():
    A={}; tau=2*math.pi
    A['idle']=[picture(i/12*tau,-4+4*math.cos(i/12*tau),2.6*math.sin(i/12*tau),-2.2*math.sin(i/12*tau-.4),rib=5*math.sin(i/12*tau)) for i in range(12)]
    e=lambda t:t*t*(3-2*t)
    A['spread']=[picture(i*.7,-4-10*e(i/7),13*e(i/7)*1.6,-11*e(i/7),1+.10*e(i/7),amp=9+8*i/7,lift=.35*i/7,rib=10*math.sin(i)) for i in range(8)]
    A['fly']=[picture(i/10*tau,-14-8*math.sin(i/10*tau+.6),8+26*math.sin(i/10*tau),-6-20*math.sin(i/10*tau),1.10,sword=112,amp=22,lift=.55+.15*math.sin(i/10*tau),air=True,rib=14*math.sin(i/10*tau+1)) for i in range(10)]
    return A
def pack(A,fps=dict(idle=7,spread=9,fly=13),id_='azrael_fallen'):
    n=[(k,i,o) for k,L in A.items() for i,o in enumerate(L)]; h,w=n[0][2].shape; cols=6; big=np.zeros((-(-len(n)//cols)*h,cols*w,4),np.uint8); subs=[]; an=[]; pos={}
    for j,(k,i,o) in enumerate(n): x,y=j%cols*w,j//cols*h; big[y:y+h,x:x+w]=rgb(o); pos[k,i]=(x,y)
    for a,(k,L) in enumerate(A.items()):
        fr=[]
        for i in range(len(L)): x,y=pos[k,i]; subs.append(f'[sub_resource type="AtlasTexture" id="f_{a}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({x}, {y}, {w}, {h})\n'); fr.append('{\n"duration": 1.0,\n"texture": SubResource("f_%d_%d")\n}'%(a,i))
        an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_side",\n"speed": %.1f\n}'%(', '.join(fr),'false' if k=='spread' else 'true',k,fps[k]))
    d=f'{H_}/../../Game/assets/characters/enemies/{id_}'; os.makedirs(d,exist_ok=True); Image.fromarray(big).save(f'{d}/{id_}.png'); json.dump(dict(id=id_,frame=[w,h],foot=[(446+OX)//10,(835+OY)//10],body=[90,148],hover=0,directions=['side'],pixel=2,fall=1,anchors={}),open(f'{d}/{id_}.json','w'),separators=(',',':')); open(f'{d}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(subs)+2,id_,id_,'\n'.join(subs),', '.join(an))); print(id_,big.shape,len(subs))
if __name__=='__main__':
    T=parts(); c=new(); own(c,[(268,372),(286,350),(318,360),(316,395),(290,414),(272,410)]); T['hand']=scaled(np.where(c[...,3]>0,BASE['S']+(c[...,0]>120)+(c[...,0]>185),0).astype(np.uint8),.85,276,400); A=anims(); pack(A)
    if SHOW:
        L=A['idle'][:12:4]+A['spread'][2::5]+A['fly'][::3]; h,w=L[0].shape; im=Image.new('RGBA',(w*5,h*2),(70,66,92,255)); [im.alpha_composite(Image.fromarray(rgb(o)),(i%5*w,i//5*h)) for i,o in enumerate(L[:10])]; im.resize((im.width*2,im.height*2),0).convert('RGB').save('/tmp/v4/az.png')
