"""What the eruption leaves behind: big rocks that fell from the sky, the holes they made, and a house that was in the way."""
from ash_place import *
def boulder(w=60,h=48,seed=1,hot=1.):
    """a rock from inside the mountain: broken faces, still glowing in some of the cracks"""
    r=rnd(seed); W_,H_=w+10,h+12; o=cv(W_,H_); cx,cy=W_/2,H_*.52; Y,X=grid(o); n=7+seed%3; an=np.sort(np.arange(n)/n*6.283+r.rand(n)*.55); P=[(cx+math.cos(a)*(w/2)*(.74+.30*r.rand())*(1.08 if math.sin(a)>.3 else 1),cy+math.sin(a)*(h/2)*(.74+.30*r.rand())) for a in an]; P=[(x,min(y,H_-6) if y<cy+h*.24 else H_-5-r.randint(0,3)) for x,y in P]; m=F.pm(W_,H_,P,False)
    k=max(4,int(w/9)); S_=np.array([((r.rand()*2-1)*.82,(r.rand()*2-1)*.86) for _ in range(k)]); D=np.stack([np.hypot((X-cx)/(w/2)-a,((Y-cy)/(h/2)-b)*1.05) for a,b in S_]); q=np.argsort(D,0); near=q[0]; gap=np.take_along_axis(D,q[1:2],0)[0]-np.take_along_axis(D,q[:1],0)[0]
    lum=-S_[:,0]*.48-S_[:,1]*.92+(r.rand(k)-.5)*.5; rk=np.argsort(np.argsort(lum))/(k-1.); pal=[H('1a1226'),ROCK[0],ROCK[0],ROCK[1],ROCK[1],ROCK[2],ROCK[2],mixc(ROCK[2],ROCK[3],.7)]; c=np.array([pal[int(round(v*7))] for v in rk]); o[m,:3]=c[near][m]; o[m,3]=255
    ed=m&(gap<.055*60/w); ed&=~ndi.binary_opening(ed,np.ones((4,4))); lit_=np.array([rk[i] for i in range(k)])[near]; o[ed]=(*ROCK[0],255); up=ed&np.roll(~ed,-1,0)&(lit_>.45); o[up]=(*ROCK[4],255)
    if hot: g=np.zeros((H_,W_)); pair=near*31+q[1]*17+q[1]*near; g=(np.sin(pair*1.7+seed)>.05)&ed; o[g]=(*H('f0702e'),255); o[g&(clump(H_,W_,seed+2,3)>.55)]=(*H('ffd968'),255); hl=m&ndi.binary_dilation(g,np.ones((3,3)))&~ed; o[hl,:3]=(o[hl,:3]*.55+np.array(H('a8382e'))*.45).astype(np.uint8)
    e=m&~np.roll(m,1,0)&(X<cx+w*.25); o[e]=(*ROCK[4],255); t=m&(clump(H_,W_,seed+3,2)>.88); o[t,:3]=(o[t,:3]*.88).astype(np.uint8)
    if hot: b=m&~np.roll(m,-3,0); o[b&(clump(H_,W_,seed+8,2)>.35)]=(*H('b8402e'),255)
    return trim(outline(o))
def crater(w=96,h=36,seed=1):
    """the hole around it, with cracks that run away"""
    o=cv(w+40,h+24); Y,X=grid(o); cx,cy=(w+40)/2,(h+24)/2; r=rnd(seed); a=np.arctan2((Y-cy)/h,(X-cx)/w); wob=1+.09*np.sin(a*5+seed)+.05*np.sin(a*11+seed*2); d=np.hypot((X-cx)/(w/2),(Y-cy)/(h/2))/wob
    for i in range(9):
        an=i/9*6.283+r.rand()*.4; p=[(cx+math.cos(an)*w*.42,cy+math.sin(an)*h*.42),(cx+math.cos(an+.1)*w*.52,cy+math.sin(an+.1)*h*.56),(cx+math.cos(an-.05)*w*(.60+.08*r.rand()),cy+math.sin(an-.05)*h*(.72+.12*r.rand()))]; o[F.lm(w+40,h+24,p,2.4,1,False)]=(*GRASS[0],255)
    m=d<1; o[m]=(*GRASS[1],255); o[(d<1)&(d>.84)&(Y<cy)]=(*GRASS[0],255); o[(d<1.0)&(d>.86)&(Y>=cy)]=(*GRASS[3],255); q=d<.78; o[q]=(*GRASS[0],255); q=(d<.62)&(clump(h+24,w+40,seed,2)>.45); o[q]=(*H('5e2a3a'),255); q=(d<.44)&(clump(h+24,w+40,seed+1,2)>.45); o[q]=(*H('b8402e'),255); return o
def wreck(seed=4):
    """a house of the village after a rock came through the roof: the right half still stands"""
    hw=trim(ruinhouse(0)); h2,w2=hw.shape[:2]; W_,H_=w2+96,h2+30; o=cv(W_,H_); Y,X=grid(o); b=cv(W_,H_); paste(b,hw,62,H_-6-h2); cut=62+w2*.50+(H_-6-Y)*.20+(clump(H_,W_,seed,5)-.5)*13; r=rnd(seed); wall=(X>=62)&(X<62+w2)&(Y>H_-6-20+(clump(1,W_,seed+1,5)[0]*12)[None])
    back=(b[...,3]>0)&(X>cut-20)&(X<=cut)&(Y>H_-h2+22); o[back]=(*H('2a1a2e'),255)                      # you look into the dark room
    keep_=(b[...,3]>0)&((X>cut)|wall); o[keep_]=b[keep_]; e=keep_&~np.roll(keep_,1,1)&(X>62+w2*.3); o[e]=(*WOOD[3],255); e=keep_&~np.roll(keep_,2,1)&~e&(X>62+w2*.3); o[e]=(*WOOD[1],255)
    for x0,y0,x1,y1 in((62+w2*.5,H_-h2+22,62+w2*.18,H_-38),(62+w2*.58,H_-h2+4,62+w2*.30,H_-h2+16),(62+w2*.52,H_-h2+40,62+w2*.26,H_-24),(14,H_-8,56,H_-22),(W_-34,H_-6,W_-4,H_-14)): L_=F.lm(W_,H_,[(x0,y0),(x1,y1)],4.6,4,False); o[L_]=(*WOOD[1],255); u=L_&~np.roll(L_,1,0); o[u]=(*WOOD[3],255)
    R_=boulder(92,72,seed+9); paste(o,R_,int(62+w2*.10-R_.shape[1]/2+6),H_-8-R_.shape[0])
    for i in range(34): x=r.randint(6,int(62+w2*.72)); y=H_-2-r.randint(0,10); w_=r.randint(5,12); c=THATCH if i%3 else WALL; rect(o,x,y-5,x+w_,y,c[1+i%2]); rect(o,x,y-5,x+w_,y-4,c[3]); rect(o,x,y-1,x+w_,y,c[0])
    for x,y,k in((62+w2*.52,H_-h2+16,1.1),(62+w2*.62,H_-h2+4,.9),(62+w2*.36,H_-12,.9),(26,H_-10,.7),(62+w2*.80,H_-h2+6,.7)): f=CK.KK.flame(1); f=cv2.resize(f,None,fx=k,fy=k,interpolation=0); paste(o,f,int(x-f.shape[1]/2),int(y-f.shape[0]+6))
    return trim(outline(o))
SIZES=((116,88),(82,62),(56,42),(40,30),(28,20))
def pics(s): s.pic.update(wreck=wreck(),**{f'boulder_{i}_{k}':boulder(a,b,i*7+k*3+2) for i,(a,b) in enumerate(SIZES) for k in range(3)},**{f'crater_{i}':crater(int(a*1.35),int(b*.62),i+2) for i,(a,b) in enumerate(SIZES)})
def drop_(s,x,y,i,k=0,hole=True):
    """one rock that came down here"""
    if hole: s.flat(f'crater_{i}',x,y-2)
    n=f'boulder_{i}_{k}'; s.item(n,x,y+2,0,0 if hole else .3,True,over=False,m=0); s.light(x,y-10,30+SIZES[i][0]*.4,(255,130,60),.30)
def smoke(s,x,y,h=90,seed=1):
    """a thin line of smoke"""
    def f(o):
        r=rnd(seed); X0,Y0=x*SN,y*SN
        for j in range(12): t=j/11; q=5+13*t; xx=X0+math.sin(t*4+seed)*10*t+18*t; yy=Y0-h*t; a=np.s_[max(0,int(yy-q)):min(Hh,max(1,int(yy+q)+1)),max(0,int(xx-q)):min(W,max(1,int(xx+q)+1))]; g=o[a]; yy_,xx_=np.mgrid[a[0],a[1]]; m=(np.hypot(xx_-xx,yy_-yy)<q)&(F.bayer(Hh,W)[a]<.62*(1-t)+.10); g[m,:3]=(g[m,:3]*.45+np.array((70,52,74))*.55).astype(np.uint8)
    s.top.append(f)
if __name__=='__main__':
    D=type('D',(),{'pic':{}})(); pics(D); im=cv(900,420); im[:]=(116,91,118,255); x=6; y=130
    for n,o in D.pic.items():
        if x+o.shape[1]>890: x=6; y+=96
        paste(im,o,x,y-o.shape[0]); x+=o.shape[1]+8
    Image.fromarray(im).resize((1800,840),0).convert('RGB').save('/tmp/v2/dmg.png')
