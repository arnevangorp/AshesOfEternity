"""The axe from the cold cave. The owner drew it as a sword (ConceptArt/Water_sword.png) and wants it as an axe: his own grip, pommel, ring with the stone and point, taken over in small
pixels; the pole, the blade and the wave behind it are drawn here in his colours. Also its special: a stream of the water of the ogre island. python3 water_axe.py OUT.png"""
import os,sys,math,numpy as np,cv2; from PIL import Image; from scipy import ndimage as ndi
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=next(p for p in(f'{HERE}/../../ConceptArt/Water_sword.png','/tmp/k4/sword.png') if os.path.exists(p)); hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
ST=[hx(c) for c in('6a688f','8684ab','a3a2c6','c0bfdc','dedcee','f7f3fa')]; WA=[hx(c) for c in('1f4480','3068a8','4690cc','7abce4','b6e2f2','f4fbfb')]; GO=[hx(c) for c in('7a5a60','a88478','d2b09c','f3e2d2')]; NA=[hx(c) for c in('222b4e','33457a','4a60a0')]
S=8; W,H=62,96; F=5.75
def ref(y0,y1):
    """a piece of his sword, made small. Rows of his picture"""
    a=np.array(Image.open(SRC).convert('RGB'))[y0:y1]; m=np.abs(a.astype(int)-a[2,2]).sum(2)>34; m=ndi.binary_closing(ndi.binary_opening(m,np.ones((3,3))),iterations=7); h,w=int((y1-y0)/F),int(a.shape[1]/F); o=np.zeros((h,w,4),np.uint8)
    for j in range(h):
        for i in range(w):
            q=np.s_[int(j*F)+1:int((j+1)*F),int(i*F)+1:int((i+1)*F)]
            if m[q].mean()>.5: o[j,i,:3]=np.median(a[q][m[q]],0); o[j,i,3]=255
    return o
def paste(o,p,x,y): h,w=p.shape[:2]; z=o[y:y+h,x:x+w]; m=p[:z.shape[0],:z.shape[1],3]>0; z[m]=p[:z.shape[0],:z.shape[1]][m]
PALET=[(0,0,0)]+ST+WA+GO+NA; sT,wA,gO=1,7,13
class Big:
    def __init__(s): s.o=np.zeros((H*S,W*S),np.uint8)
    def curve(s,p,n=9,closed=True):
        p=[np.array(q,float) for q in p]; m=len(p); o=[]
        for i in range(m if closed else m-1):
            a,b,c,d=(p[(i-1)%m],p[i],p[(i+1)%m],p[(i+2)%m]) if closed else (p[max(0,i-1)],p[i],p[i+1],p[min(m-1,i+2)])
            for k in range(n): t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
        return o if closed else o+[p[-1]]
    def shape(s,p,t,clip=None,smooth=True): q=np.array(s.curve(p) if smooth else p)*S; m=np.zeros_like(s.o); cv2.fillPoly(m,[np.round(q).astype(np.int32)],1); m=m>0; m=m if clip is None else m&clip; s.o[m]=t; return m
    def line(s,p,w0,w1,t,clip=None):
        q=s.curve(p,12,False); n=len(q); m=np.zeros_like(s.o); [cv2.circle(m,tuple(np.round(c*S).astype(int)),max(1,int((w0+(w1-w0)*i/(n-1))*S/2)),1,-1) for i,c in enumerate(q)]; m=m>0; m=m if clip is None else m&clip; s.o[m]=t; return m
    def small(s):
        q=s.o.reshape(H,S,W,S).transpose(0,2,1,3).reshape(H*W,-1); acc=np.stack([(q==k).sum(1) for k in range(len(PALET))],1).astype(float); on=(q>0).sum(1)>=S*S*.45; acc[:,0]=0; b=np.where(on,acc.argmax(1),0).reshape(H,W); o=np.zeros((H,W,4),np.uint8); o[...,:3]=np.array(PALET,np.uint8)[b]; o[...,3]=(b>0)*255; return o
CX=25
def blue(o):
    """his stones and waves, a little more like the sea"""
    c=o[...,:3].astype(int); m=(o[...,3]>0)&(c[...,2]>c[...,0]+14)&(c[...,1]>c[...,0]+8); l=c@np.array((.3,.59,.11)); T=[np.array(w)@np.array((.3,.59,.11)) for w in WA]; o=o.copy(); o[m,:3]=np.stack([np.interp(l,T,[w[i] for w in WA]) for i in range(3)],-1)[m]; return o
def wave(b,p,w=5.,curl=None):
    """a wave: dark below, foam on its back"""
    m=b.line(p,w,w*.5,wA+1); q=[(x+.5,y-.5) for x,y in p]; b.line(q,w*.62,w*.3,wA+2,m); q=[(x-.2,y-w*.26) for x,y in p]; b.line(q,w*.34,w*.24,wA+4,m)
def axe():
    b=Big()
    # the pole
    m=b.shape([(CX-2.1,14),(CX+2.1,14),(CX+2.1,71),(CX-2.1,71)],sT+1,None,False); b.shape([(CX-2.1,14),(CX-.7,14),(CX-.7,71),(CX-2.1,71)],sT+4,m,False); b.shape([(CX-.9,14),(CX+.8,14),(CX+.8,71),(CX-.9,71)],sT+2,m,False)
    # the blade: a big half moon
    B=[(CX+2,24),(CX+11,21),(CX+20,12),(CX+25,7.5),(CX+31,16),(CX+34,29),(CX+31.5,42),(CX+25,51),(CX+20.5,47),(CX+12,38.5),(CX+2,37)]; m=b.shape(B,sT+2); b.shape([(CX+18,14.5),(CX+25,7.5),(CX+31,16),(CX+34,29),(CX+31.5,42),(CX+25,51),(CX+19.4,46),(CX+25,38),(CX+26.6,29),(CX+24.6,20)],sT+3,m); b.line([(CX+25.4,8),(CX+30.6,17),(CX+33.2,29),(CX+30.8,41.4),(CX+25.2,50.4)],2.8,2.8,sT+5,m); b.line([(CX+20,13.6),(CX+25.6,21),(CX+27.4,29),(CX+25.6,38.4),(CX+20.4,46)],1.1,1.1,sT+0,m); b.shape([(CX+2,31),(CX+14,33),(CX+22,43),(CX+20,47),(CX+12,38.5),(CX+2,37)],sT+1,m); b.line([(CX+2.6,24.6),(CX+11,21.8),(CX+20,13)],1.3,1.3,sT+5,m)
    # the sea on it: a breaker behind, one that runs over the blade, and water around the pole
    def foam(q,r=1.9):
        for i,(x,y) in enumerate(q): cv2.circle(b.o,(int(x*S),int(y*S)),int((r+.5*math.sin(i*2.3))*S),wA+4,-1)
        for i,(x,y) in enumerate(q): cv2.circle(b.o,(int((x-.35)*S),int((y-.5)*S)),int((r*.66+.4*math.sin(i*2.3))*S),wA+5,-1)
    M=b.shape([(CX+1,41),(CX-6,41.4),(CX-13,38),(CX-18,31),(CX-19.4,23),(CX-16.6,16),(CX-10.6,12.8),(CX-5,15.4),(CX-3.8,20.6),(CX-7,24),(CX-10.4,22),(CX-10.6,24.6),(CX-9.6,29),(CX-5,32.4),(CX+1,33)],wA+2); b.line([(CX+1,40),(CX-6,40.2),(CX-12.4,36.6),(CX-16.8,30.4),(CX-18,23)],2.2,1.4,wA+1,M); b.line([(CX,37.6),(CX-6,37.2),(CX-11.6,33),(CX-14.4,27),(CX-14.2,21)],1.8,1.2,wA+3,M); b.line([(CX,34.8),(CX-5.4,34.2),(CX-10,30.4),(CX-12,25),(CX-11.6,20)],1.1,1.,wA+4,M)
    foam([(CX-18.4,20),(CX-16.8,16.4),(CX-13.8,13.8),(CX-10.4,12.8),(CX-7,14),(CX-4.8,16.6),(CX-4.4,19.8),(CX-6.6,22.6)]); foam([(CX-1.6,24.6)],1.)
    M=b.shape([(CX+1,37.4),(CX+8,37),(CX+15,33),(CX+20,27.6),(CX+22.6,28.4),(CX+25,26),(CX+24.4,22),(CX+20.6,19.6),(CX+16.4,21.4),(CX+13,26),(CX+7,30),(CX+1,31)],wA+2); b.line([(CX+1,36.4),(CX+8,35.8),(CX+14.6,31.8),(CX+19.4,26)],1.8,1.2,wA+1,M); b.line([(CX+1,33),(CX+7.6,31.8),(CX+13.6,28),(CX+17.4,23)],1.5,1.,wA+3,M); foam([(CX+15.6,22.4),(CX+18,20.2),(CX+21,19.4),(CX+23.8,21),(CX+25,23.8),(CX+23.6,26.6)],1.6)
    for p in([(CX+4.2,64.6),(CX+.6,63),(CX-3.6,60.4),(CX-4.6,57.4)],[(CX-4.4,58),(CX-1.6,55),(CX+3.2,52.6),(CX+4.8,49)],[(CX+4.6,49.6),(CX+2.4,46.4),(CX-2.4,44.4),(CX-4.6,41.6)]): m=b.line(p,3.4,3.6,wA+2); b.line([(x-.3,y+.9) for x,y in p],1.,1.,wA+1,m); b.line([(x,y-.9) for x,y in p],1.,1.1,wA+4,m)
    foam([(CX-5.6,57.4),(CX-4.2,55.6)],1.3); foam([(CX+5.6,49.4),(CX+5,47.2)],1.3)
    o=b.small(); tip=ref(18,90); xs=np.where((tip[...,3]>0).any(0))[0]; tip=tip[:,xs[0]:xs[-1]+1]; paste(o,tip,CX-tip.shape[1]//2,5)
    ring=blue(ref(286,372)); c=ring[:,11:23]; paste(o,c,CX-6,23)                              # his ring with the blue stone, in the heart of the axe
    grip=blue(ref(362,530)); xs=np.where((grip[...,3]>0).any(0))[0]; grip=grip[:,xs[0]:xs[-1]+1]; ys=np.where((grip[...,3]>0).any(1))[0]; grip=grip[ys[0]:ys[-1]+1]; paste(o,grip,CX-grip.shape[1]//2,H-grip.shape[0]); return o
if __name__=='__main__':
    o=axe(); im=Image.new('RGBA',(220,100),(58,54,84,255)); im.alpha_composite(Image.fromarray(o),(2,2)); r=ref(0,531); im.alpha_composite(Image.fromarray(r),(74,2)); im.alpha_composite(Image.fromarray(ref(286,372)),(120,2)); im.resize((1320,600),0).convert('RGB').save('/tmp/k4/axe.png')
