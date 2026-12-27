"""Logo for Discord and other round pictures: the scythe of Death bent around a white lily, ash rising from it. 64 x 64 big pixels.
python build_logo.py -> Website/assets/icons/logo.png (1024) and logo.gif (moving)"""
import os,math,numpy as np
from PIL import Image
R=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); N=64
H=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4)); BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
SKY=[H(c) for c in('140f26','1d1538','2b1d50','40286c','5f3787','8a4a98','b9629a','e58f8c')]; ST=[H(c) for c in('4a4470','7a74a4','b3aed4','dcd8f0','ffffff')]
WO=[H(c) for c in('2a1b30','4c3444','74505a')]; BO=[H(c) for c in('a08a86','e6d8c4')]; RE=[H(c) for c in('7c2f48','b04a5a')]; GO=[H(c) for c in('ffb860','ffe0a0')]
Y,X=np.mgrid[0:N,0:N]; D=lambda cx,cy:np.hypot(X-cx,Y-cy)
lily=np.array(Image.open(R+'/Website/assets/icons/favicon.png').convert('RGBA').resize((34,34),0) if Image.open(R+'/Website/assets/icons/favicon.png').size[0]==68 else Image.open(R+'/Website/assets/icons/favicon.png').convert('RGBA'))
lily[(lily[...,1].astype(int)>lily[...,0].astype(int)+15)]=0        # without the stem
def draw(t=0.):
    o=np.zeros((N,N,3),np.uint8); g=1-np.clip(np.hypot((X-33)*1.,(Y-39)*1.15)/36,0,1); v=g**1.25*6.6+.25*math.sin(t*2*math.pi)*g; k=np.clip(np.floor(v+BAY[Y%4,X%4]*.9),0,7).astype(int)
    for i,c in enumerate(SKY): o[k==i]=c
    for i,(x,y) in enumerate(((20,24),(45,25),(28,17),(42,19),(6,30),(9,44),(57,50),(27,24),(38,21),(50,57),(5,20),(36,58))):
        o[y,x]=ST[3] if math.sin(t*2*math.pi+i*2.1)>-.3 else ST[1]
    # shaft: a slightly bent piece of old wood on the left
    def sx(y): return 13.6+(y-6)*.155+1.5*math.sin((y-6)*.075)
    for y in range(3,61):
        x=int(round(sx(y))); w=[WO[2],WO[1],WO[0]]
        if 30<=y<=39: w=[RE[1],RE[0],WO[0]] if y%3 else [RE[0],WO[0],WO[0]]
        if y in(29,40,17,18,57): w=[BO[1],BO[1],BO[0]]
        for i,c in enumerate(w): o[y,x+i]=c
    for x,y in((13,3),(14,2),(14,3),(15,3)): o[y,x]=BO[1]
    # blade: a moon sickle that goes around the flower
    a=np.degrees(np.arctan2(Y-32.,X-32.)); s=(a+142)%360; L=196.; u=s/L; on=u<=1; ro=28.6-1.2*u; th=8.6*np.sin(np.pi*np.clip(.5+u*.5,0,1))**.8*(1-.12*u)+.35; d=ro-D(32,32); m=on&(d>=0)&(d<=th); q=d/np.maximum(th,.01)
    sh=np.where(q<.2,1,np.where(q<.52,2,np.where(q<.8,3,4))); sh=np.where((q<.14)&(u<.8),0,sh); sh=np.where(th<2.4,4,sh)
    for i,c in enumerate(ST): o[m&(sh==i)]=c
    gl=m&(np.abs(((s-(t*300-40))%360)-8)<7)&(q>.3); o[gl]=ST[4]
    for y in range(11,17):       # where blade and wood meet
        for x in range(12,20):
            if abs(x-15.5)+abs(y-13.5)<4: o[y,x]=BO[1] if x+y<29 else BO[0]
    o[13:15,15:17]=RE[0]
    # soft light around the flower, then the flower
    A=lily[...,3]>0; h,w=A.shape; y0,x0=29,33-w//2; P=np.zeros((N,N),bool); P[y0:y0+h,x0:x0+w][A[:N-y0]]=True; near=np.zeros_like(P)
    for dy,dx in((1,0),(-1,0),(0,1),(0,-1)): near|=np.roll(P,(dy,dx),(0,1))
    o[near&~P]=SKY[2]; z=o[y0:y0+h,x0:x0+w]; z[A[:N-y0]]=lily[:N-y0][A[:N-y0]][:,:3]
    # ash that rises out of it
    for i in range(15):
        f=(i*.381+t)%1; x=33+math.sin(i*2.4+f*3.2)*(3+9*f); y=31-f*22; c=GO[1] if f<.25 else GO[0] if f<.5 else H('f07a78') if f<.72 else ST[2]
        if f<.95:
            for dx,dy in(((0,0),(1,0),(0,1),(1,1)) if i%3==0 and f<.6 else ((0,0),)): o[int(y)+dy,int(x)+dx]=c
    return o
if __name__=='__main__':
    I=Image.fromarray(draw(.0)); O=R+'/Website/assets/icons/'; I.resize((1024,1024),0).save(O+'logo.png')
    F=[Image.fromarray(draw(i/24)) for i in range(24)]; p=Image.new('RGB',(N,N*3)); [p.paste(F[i*8],(0,N*i)) for i in range(3)]; p=p.quantize(128)
    G=[f.quantize(palette=p,dither=0).resize((512,512),0) for f in F]; G[0].save(O+'logo.gif',save_all=True,append_images=G[1:],duration=90,loop=0)
    if os.path.isdir('/tmp/wd'):
        from PIL import ImageDraw
        c=Image.new('RGB',(1500,820),(49,51,56)); M=Image.new('L',(800,800),0); ImageDraw.Draw(M).ellipse((0,0,799,799),fill=255); B=I.resize((1024,1024),0)
        c.paste(B.resize((800,800),0),(10,10),M)
        for s,x,y in((256,850,20),(128,1130,20),(80,1280,20),(40,1380,20),(24,1440,20)): c.paste(B.resize((s,s),1),(x,y),M.resize((s,s)))
        c.save('/tmp/wd/logo_view.png')
