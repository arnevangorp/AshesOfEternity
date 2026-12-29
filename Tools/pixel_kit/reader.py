"""The Reader: the ogre who signed for every letter at the big gate and kept them. Body from the owner's own ogre drawing (ConceptArt/Ogre 6bf34e25), read point by point at the size of the King; the letters, the sack and the stamp are new."""
import numpy as np,math,cv2,functools; from PIL import Image
import unclaimed_cut as U; from unclaimed_cut import R
P_='/home/claude/proj/ConceptArt/Ogre/6bf34e25-3a9c-473d-b375-8475b41eed93.png'; W,H,GY,CX=200,140,130,96; P0=7.7
PAPER=R('6e5a72 a8909a d6c2b4 efe2c8 fffaea'); WAX=R('4e1430 8c2440 c83c48 f07858 ffd0a0'); SACK=R('2e2238 4a3548 6e5058 94705f b8946f d8bc8c'); IRON=R('1f1a30 38324c 5a5270 857c9a b8b0c8 ece8f4'); WOOD=R('2e1f33 523448 7d4d50 ab7058 d49c74')
@functools.lru_cache(1)
def sheet():
    a=np.array(Image.open(P_).convert('RGB'))[:745,:600]; bg=np.median(a[:40,:40].reshape(-1,3),0); m=(np.abs(a.astype(int)-bg).sum(2)>17).astype(np.uint8); m[742:]=0; m[700:,240:340]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((37,7),np.uint8)); inv=1-m; n,l,s,_=cv2.connectedComponentsWithStats(inv,connectivity=4); big=[i for i in range(1,n) if s[i,4]>2600]; m=(~np.isin(l,big)|(m>0)).astype(np.uint8)
    q=a[m>0].astype(np.float32); rs=np.random.RandomState(1); _,_,c=cv2.kmeans(q[rs.randint(0,len(q),9000)],20,None,(3,30,.5),3,cv2.KMEANS_PP_CENTERS); cv2.setRNGSeed(3)
    g=c.mean(1,keepdims=True); c=np.clip((c-g)*1.18+g,0,255); c=np.clip((c-70)*1.22+72,8,250); return a,m,c,q
def body(o,cx=CX,gy=GY,p=P0,poly=None,at=(290,738),rot=0.,flip=False,dark=1.):
    a,m,c,_=sheet(); 
    if poly is not None: pm=np.zeros(m.shape,np.uint8); cv2.fillPoly(pm,[np.array(poly,np.int32)],1); m=m&pm
    y,x=np.mgrid[0:o.shape[0],0:o.shape[1]]; q=5; f=(np.arange(q)+.5)/q-.5; C=[];M=[]; t=math.radians(rot)
    for v in f:
        for u in f: X,Y=x+u-cx,y+v-gy; X,Y=X*math.cos(t)+Y*math.sin(t),-X*math.sin(t)+Y*math.cos(t); X=-X if flip else X; i,j=np.round(at[0]+X*p).astype(int),np.round(at[1]+Y*p).astype(int); ok=(i>=0)&(i<m.shape[1])&(j>=0)&(j<m.shape[0]); i,j=i*ok,j*ok; C.append(a[j,i]); M.append(m[j,i]*ok)
    C=np.array(C).astype(float); M=np.array(M)>0; on=M.mean(0)>=.5; C[~M]=np.nan; import warnings; warnings.simplefilter('ignore'); l=np.stack([np.nanmedian(C[...,k],0) for k in range(3)],-1)[on]; g=l.mean(1,keepdims=True); l=np.clip((l-g)*1.25+g,0,255); l=np.clip((l-66)*1.32+72,10,250); l=np.round(l/13)*13; o[on,:3]=np.clip(l*dark,0,255); o[on,3]=255; return on
def box(o,x0,y0,x1,y1,c):
    o[max(0,int(y0)):max(0,int(y1)),max(0,int(x0)):max(0,int(x1))]=(*c,255)
def letter(o,x,y,seal=True,w=9,h=6,d=0,tilt=0):
    """one letter that was never delivered"""
    x,y=int(x),int(y)
    for i in range(w):
        k=int(round(i*tilt)); box(o,x+i,y+k,x+i+1,y+h+k,PAPER[3-d]); box(o,x+i,y+k,x+i+1,y+k+1,PAPER[4-d]); box(o,x+i,y+h-1+k,x+i+1,y+h+k,PAPER[1]); v=int((1-abs(i-(w-1)/2)/((w-1)/2))*(h*.55)); box(o,x+i,y+v+k,x+i+1,y+v+1+k,PAPER[2-min(d,1)])
    box(o,x+w-1,y+int(round((w-1)*tilt)),x+w,y+h+int(round((w-1)*tilt)),PAPER[1])
    if seal: k=int(round(w/2*tilt)); box(o,x+w//2-1,y+h//2-1+k,x+w//2+1,y+h//2+1+k,WAX[2]); box(o,x+w//2-1,y+h//2-1+k,x+w//2,y+h//2+k,WAX[3])
def sack(o,cx,cy,rx,ry,seed=1):
    Y,X=np.mgrid[0:o.shape[0],0:o.shape[1]]; n=cv2.resize(np.random.RandomState(seed).rand(o.shape[0]//7+2,o.shape[1]//5+2).astype(np.float32),(o.shape[1],o.shape[0]),interpolation=cv2.INTER_CUBIC)-.5; d=np.hypot((X-cx)/rx,(Y-cy)/ry)+n*.10; m=d<1; t=np.clip(3.2-((X-cx)/rx*.9+(Y-cy)/ry*1.6)+n*2.2-np.where(np.abs(np.sin((X-cx)*.16+(Y-cy)*.05))>.94,1.2,0),0,5).round().astype(int); o[m,:3]=SACK[t][m]; o[m,3]=255
def stamp(o,a,b,hot=1.,flip=1,s=1.):
    """his weapon: the stamp of the post office, as big as a hammer. a = below, b = top"""
    U.HH,U.W=o.shape[:2]; a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.hypot(*(b-a)); n=np.array([-d[1],d[0]]); U.stroke(o,[tuple(a+(b-a)*t) for t in np.linspace(0,1,14)],4.4,4.4,WOOD,3.,2); U.HH,U.W=128,176
    q=lambda u,v:tuple((b+n*u*s+d*v*s))
    def quad(p,c): m=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(m,[np.round(np.array(p)).astype(np.int32)],1); o[m>0,:3]=c; o[m>0,3]=255
    quad([q(-9,-4),q(9,-4),q(9,3),q(-9,3)],IRON[2]); quad([q(-9,0),q(9,0),q(9,3),q(-9,3)],IRON[3]); quad([q(-12,3),q(12,3),q(12,9),q(-12,9)],IRON[1]); quad([q(-12,6),q(12,6),q(12,9),q(-12,9)],IRON[2]); quad([q(-13,9),q(13,9),q(13,13),q(-13,13)],WAX[2] if hot else IRON[3]); quad([q(-11,11),q(11,11),q(11,14),q(-11,14)],WAX[3] if hot else IRON[4]); hot and quad([q(-5,12),q(5,12),q(5,14),q(-5,14)],WAX[4])
ARML=[(30,330),(155,330),(160,470),(150,545),(45,545),(30,470)]; ARMR=[(425,330),(548,330),(548,470),(525,545),(432,545),(425,470)]; UPR=[(405,175),(490,175),(540,340),(530,365),(432,365),(400,260)]; UPL=[(60,235),(185,235),(160,345),(150,365),(50,365)]
REST=dict(arm=None,sc=((CX+26,GY-1),(CX+32,32)),hot=1,mouth=0)
def picture(**k):
    P={**REST,**k}; o=np.zeros((H,W,4),np.uint8); q=np.random.RandomState(6)
    # the sack on his back, so full that it has burst open
    sack(o,CX-30,GY-60,30,40,3); sack(o,CX+22,GY-70,24,32,5); sack(o,CX-8,GY-88,30,24,8); m=o[...,3]>0; o[m,:3]=(o[m,:3]*.74+np.array((40,28,66))*.2).astype(np.uint8)
    for i in range(30): a=q.uniform(-2.9,-.2); r=q.uniform(.80,1.12); letter(o,CX-6+math.cos(a)*36*r-6,GY-88+math.sin(a)*22*r-2,q.rand()<.7,q.randint(8,12),q.randint(5,8),q.randint(0,2),q.uniform(-.5,.5))
    U.HH,U.W=H,W; [U.stroke(o,[(CX+u*x0,GY-88),(CX+u*(x0+3),GY-70),(CX+u*x0,GY-52)],2.6,2.6,SACK,2,1) for u,x0 in((-1,48),(1,40))]; U.HH,U.W=128,176
    body(o)
    # a cloak of letters where the old cloth was, sewn together with red thread
    sh=[(CX+9,GY-75),(CX+17,GY-74),(CX+24,GY-70),(CX-8,GY-71),(CX+2,GY-70),(CX+12,GY-68),(CX+21,GY-64),(CX+5,GY-63),(CX+15,GY-61),(CX+23,GY-57)]
    for i,(x,y) in enumerate(sh): letter(o,x-4,y,i%2==0,10,7,(i+1)%2*1 if i>7 else 0,(-.25,.15,.3,-.1)[i%4])
    for i,(x,y) in enumerate(((CX-9,GY-37),(CX-2,GY-36),(CX+5,GY-37),(CX-6,GY-31),(CX+2,GY-30),(CX-2,GY-24))): letter(o,x-3,y,i%2==0,9,7,i%2,(.12,-.1,.2)[i%3])
    for x,y in((CX-17,GY-44),(CX+11,GY-44),(CX-13,GY-45),(CX+15,GY-45)): letter(o,x,y,False,6,5,0,.3)
    # ink on his fingers and around his mouth: he follows the lines with them
    if P['arm']:
        U.HH,U.W=H,W; x0,y0=CX+22,GY-58; x1,y1=P['arm']; U.HH,U.W=128,176
    P['sc'] and stamp(o,*P['sc'],hot=P['hot'])
    if P['sc']: body(o,CX,GY,poly=[(436,440),(548,440),(548,548),(432,548)]) if not P['arm'] else None
    m=o[...,3]>0; up=m&~np.roll(m,1,0); o[up,:3]=np.clip(o[up,:3]*.72+np.array((255,236,214))*.28,0,255).astype(np.uint8); dn=m&~np.roll(m,-1,0); o[dn,:3]=(o[dn,:3]*.62+np.array((54,38,92))*.38).astype(np.uint8); return o
if __name__=='__main__':
    import json; z=6; o=picture(); S=Image.new('RGB',(1900,H*z),(58,64,92)); im=Image.fromarray(o).resize((W*z,H*z),0); S.paste(im,(0,0),im); x=W*z
    for n in('king','ogre_brute'): G='../../Game/assets/characters/enemies/'; j=json.load(open(G+n+f'/{n}.json')); q=Image.open(G+n+f'/{n}.png').convert('RGBA').crop((0,0,*j['frame'][:2])); q=q.crop(q.getbbox()); q=q.resize((q.width*z,q.height*z),0); S.paste(q,(x,GY*z-q.height+6),q); x+=q.width+30
    S.save('/tmp/h/rd.png')
