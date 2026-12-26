"""Old stone ruins in the village style: pillars, the great pillar, arches, walls. Light from the upper left, violet shade, no outlines."""
from kit2 import *
P_=STONE; HOLLOW=ramp('4b5a62','6b7d6a'); MOSS=ramp('4f7360','7b9d69','a9b878')
def pxl(o,m,c): o[m]=(*c,255)
def box(o,x,y,fw,sw,h,seed=0,top=5,tone=0,rows=11):
    """a block of masonry: front face, darker side to the right that runs up into the picture, light top. x,y = lower left corner of the front"""
    r=rnd(seed*7+fw+h); F=mixc(P_[2],P_[3],.6+.3*tone); Lt=mixc(P_[3],P_[4],.4+.3*tone); D=mixc(P_[1],P_[2],.15)
    for i in range(sw): up=(i+1)//2; rect(o,x+fw+i,y-h-up,x+fw+i+1,y-up,D); (i>sw-3) and rect(o,x+fw+i,y-h-up,x+fw+i+1,y-up,P_[0])
    rect(o,x,y-h,x+fw,y,F); rect(o,x,y-h,x+2,y,Lt); rect(o,x+2,y-h+2,x+max(3,fw//4),y-1,mixc(F,Lt,.45)); rect(o,x+fw-2,y-h,x+fw,y,mixc(F,D,.35)); rect(o,x,y-2,x+fw,y,mixc(F,D,.5))
    if top:
        for k in range(top): sh=int(k*(sw/ max(1,top))); rect(o,x+sh,y-h-k-1,x+fw+sh,y-h-k,P_[4] if k else P_[4])
        rect(o,x,y-h,x+fw,y-h+1,P_[4])
    yy=y-h+rows+r.randint(-2,3)
    while rows and yy<y-4:
        rect(o,x+1,yy,x+fw,yy+1,D); rect(o,x+1,yy+1,x+fw,yy+2,Lt); [dot(o,x+fw+i,yy-(i+1)//2,P_[0]) for i in range(sw)]; vx=x+r.randint(4,max(5,fw-3)); rect(o,vx,yy+1,vx+1,min(y,yy+rows),D); yy+=rows+r.randint(-2,3)
    for _ in range(fw*h//150+1):        # chips and cracks
        a,b=x+r.randint(1,max(2,fw-3)),y-r.randint(2,max(3,h)); dot(o,a,b,D); dot(o,a+1,b+1,D); r.rand()<.5 and dot(o,a+1,b+2,D); r.rand()<.4 and dot(o,a,b-1,P_[4])
def mixc(a,b,f): return tuple(int(p*(1-f)+q*f) for p,q in zip(a,b))
def moss(o,seed,n,y0=0,y1=None):
    r=rnd(seed); m=o[...,3]>0; up=m&~np.roll(m,1,0); ys,xs=np.where(up); 
    for _ in range(n):
        if not len(ys): break
        i=r.randint(len(ys)); y,x=ys[i],xs[i]; w=r.randint(3,9)
        if y<y0 or (y1 and y>y1): continue
        for k in range(w):
            if x+k<o.shape[1] and o[min(y,o.shape[0]-1),x+k,3]: L=r.randint(1,4); [dot(o,x+k,y+j,MOSS[2 if j==0 else 1 if j<2 else 0]) for j in range(L) if y+j<o.shape[0] and o[y+j,x+k,3]]
def tufts(o,seed,n):
    h,w=o.shape[:2]; r=rnd(seed)
    for _ in range(n): x=r.randint(1,w-3); hh=r.randint(2,6); [rect(o,x+i,h-hh+abs(i-1),x+i+1,h,GRASS[3 if i==0 else 2]) for i in range(3)]
def pillar(fw=30,sw=14,h=120,seed=1,broken=0):
    """square hollow pillar with foot and head"""
    W=fw+sw+12; o=cv(W,h+16); y=h+15; x=5; ft=max(8,fw//3); hd=max(9,int(fw*.42))
    box(o,x-3,y,fw+5,sw+2,ft,seed,3,0,0); box(o,x,y-ft-1,fw,sw,h-ft-hd-(0 if not broken else -hd+broken),seed+1,0,0,0)
    top=y-ft-1-(h-ft-hd); a=x+fw//3; b=x+fw-max(3,fw//5)
    if not broken: rect(o,a,top+3,b,y-ft-5,P_[1]); rect(o,a,top+3,a+2,y-ft-5,P_[0]); rect(o,b-1,top+3,b,y-ft-5,P_[3]); rect(o,x+fw+sw//2-1,top-1,x+fw+sw//2+1,y-ft-sw//3-4,P_[0])
    r=rnd(seed+3)
    for _ in range(h//22): yy=r.randint(top+6,y-ft-6); L=r.randint(4,fw//2+2); xs=x+r.randint(1,fw//2); [dot(o,xs+i,yy+(i*r.randint(0,2))//2,P_[1]) for i in range(L)]; [dot(o,xs+i,yy-1,P_[4]) for i in range(0,L,3)]
    if not broken:
        t=top; box(o,x-3,t,fw+5,sw+2,hd,seed+2,0,0,0); n=max(6,sw//2+2)
        for k in range(n): sh=int(k*(sw+2)/n); rect(o,x-3+sh,t-hd-k-1,x+fw+2+sh,t-hd-k,P_[4])
        for k in range(2,n-2): sh=int(k*(sw+2)/n); rect(o,x+1+sh,t-hd-k-1,x+fw-2+sh,t-hd-k,P_[1] if k>=n-4 else HOLLOW[1])
    moss(o,seed,3 if fw<24 else 6); tufts(o,seed+5,W//7); return outline(o)
def great():
    """the great pillar in the middle"""
    o=cv(134,238); y=237
    box(o,3,y,84,40,20,3,5,0,0); box(o,9,y-22,74,36,140,5,0,0,0)
    for a,b in((30,38),(44,66)): rect(o,a,y-156,b,y-30,P_[1]); rect(o,a,y-156,a+3,y-30,P_[0]); rect(o,b-2,y-156,b,y-30,P_[3])
    rect(o,47,y-152,63,y-34,mixc(P_[1],P_[0],.5)); rect(o,94,y-164,98,y-50,P_[0]); rect(o,106,y-170,109,y-56,P_[0])
    r=rnd(4)
    for yy in range(y-148,y-30,17):
        for a,b in((9,30),(66,83)): e=yy+r.randint(-4,5); rect(o,a+1,e,b,e+1,P_[1]); rect(o,a+1,e+1,b,e+2,P_[3]); 
    for _ in range(26): a,b=r.randint(10,80),r.randint(y-158,y-26); L=r.randint(3,9); [dot(o,a+i,b+i//2,P_[1]) for i in range(L)]; dot(o,a,b-1,P_[4])
    t=y-162; box(o,3,t,84,40,26,8,0,0,0)
    for k in range(20): sh=k*2; rect(o,3+sh,t-26-k-1,87+sh,t-26-k,P_[4] if k%7 else P_[3])
    for _ in range(40): a,k=r.randint(4,84),r.randint(1,19); rect(o,a+k*2,t-26-k,a+k*2+r.randint(2,7),t-26-k+1,MOSS[r.randint(3)])
    # the block on top gets narrower upward
    bx,by,H_=30,t-35,34
    for k in range(H_): f=k/H_; a=int(bx+f*7); b=int(bx+52-f*6); c=int(bx+80-f*12); up=int((1-f)*0); rect(o,a,by-k-1,b,by-k,mixc(P_[2],P_[3],.6)); rect(o,a,by-k-1,a+3,by-k,P_[3]); rect(o,b,by-k-1,c,by-k,P_[1])
    for k in range(10): rect(o,int(bx+7+k*2.2),by-H_-k-1,int(bx+46+k*2.0),by-H_-k,P_[4])
    rect(o,bx+22,by-H_-6,bx+42,by-H_-3,MOSS[1]); rect(o,bx+24,by-H_-7,bx+44,by-H_-5,MOSS[2]); rect(o,bx+10,by-20,bx+44,by-19,P_[1]); rect(o,bx+30,by-19,bx+31,by-4,P_[1])
    box(o,0,y,20,8,34,9,4,1,17); moss(o,7,22); tufts(o,3,16); return outline(o)
def column(h=54,seed=1,broken=False):
    o=cv(30,h+12); y=h+11; box(o,3,y,17,7,7,seed,2,0,0); box(o,5,y-8,13,6,h-18,seed+2,0 if not broken else 3,0,12 if seed%2 else 0)
    if not broken: box(o,3,y-h+10,17,7,8,seed+1,5,0,0)
    else:
        for k in range(4): rect(o,5+k*3,y-h+9-(k*5)%7,8+k*3,y-h+12,P_[3])
    moss(o,seed,3); tufts(o,seed,4); return outline(o)
def blocks(kind=0):
    L=[[(2,0,16,6,10),(20,1,13,5,8)],[(1,0,14,6,9),(16,2,17,6,11),(8,-9,14,5,8)],[(2,0,12,5,8)],[(2,1,20,8,10),(26,0,11,5,7),(39,2,9,4,6)],[(3,0,9,4,6),(16,2,12,5,7)]][kind]
    w=max(a+c+d for a,b,c,d,e in L)+3; o=cv(w,34)
    for i,(x,dy,fw,sw,h) in enumerate(L): box(o,x,30+dy,fw,sw,h,i+kind*5,4,1 if (i+kind)%2 else 0,0)
    moss(o,kind,2); tufts(o,kind+2,3); return outline(o)
def wall(steps=(9,18,27,18,9),seed=1,w=13):
    """a broken wall of square stones that steps up and down"""
    n=len(steps); H_=max(steps)+12; o=cv(n*w+12,H_); y=H_-1; r=rnd(seed)
    for i in range(n-1,-1,-1):
        k=steps[i]
        for j in range(0,k,9): box(o,1+i*w+(0 if j%2 else r.randint(0,2)),y-j,w-1,5,9,seed+i*3+j,3 if j+9>=k else 0,int(r.rand()<.3),0)
    moss(o,seed,5); tufts(o,seed+1,n+2); return outline(o)
def arc(o,cx,cy,R,t,n,d=6):
    """half circle of wedge stones, thickness t, seen a little from the right"""
    H_,W=o.shape[:2]; Y,X=np.mgrid[0:H_,0:W]
    for i in range(d,-1,-1):
        a=np.hypot(X-cx-i,Y-cy+i//2); m=(a<=R)&(a>R-t)&(Y-cy+i//2<=0)
        if i: pxl(o,m,P_[1]); continue
        ang=np.degrees(np.arctan2(cy-Y,X-cx)); k=np.floor(ang/(180/n)); pxl(o,m,P_[2]); pxl(o,m&(k%2==0),mixc(P_[2],P_[3],.5)); pxl(o,m&(a>R-2),P_[4]); pxl(o,m&(ang>90)&(a>R-4)&(a<=R-2),P_[3]); pxl(o,m&(a<R-t+1.6),P_[0]); e=np.abs(ang-(k+.5)*(180/n))>(90/n-2.2); pxl(o,m&e&(a<R-1),P_[1])
def arch(gap=44,h=78,pw=18,seed=1):
    """free standing gateway"""
    R=gap//2+pw//2+2; W=gap+pw*2+22; o=cv(W,h+R+10); y=h+R+9; cx=5+pw+gap//2; hy=y-h+22
    for x in(4,4+pw+gap): box(o,x-2,y,pw+3,8,9,seed+x,2,0,0); box(o,x,y-10,pw,7,h-40,seed+x+1,0,0,15); box(o,x-2,y-h+30,pw+3,8,8,seed+x+2,2,0,0)
    arc(o,cx,hy,R+2,14,9,7); moss(o,seed,8); tufts(o,seed,7); return outline(o)
def colonnade(n=4,seed=1):
    """what is left of an aqueduct: low arches in a row, broken at both ends"""
    pw=14; g=26; W=n*(pw+g)+pw+18; o=cv(W,58); y=57
    for i in range(n+1):
        x=3+i*(pw+g); rect(o,x,y-46,x+pw,y-29,mixc(P_[2],P_[3],.6)); box(o,x-1,y,pw+2,6,7,seed+i,2,0,0); box(o,x,y-8,pw,6,22,seed+i*3,0,0,10)
        if i<n:
            bx=x+pw; rect(o,bx,y-46,bx+g,y-29,mixc(P_[2],P_[3],.6)); Y,X=np.mgrid[0:58,0:W]; d=np.hypot((X-bx-g/2+.5)/(g/2+1),(Y-(y-29))/13.); m=(d<1)&(Y<=y-29)&(X>=bx)&(X<bx+g); rim=(d<1.22)&(Y<=y-29)&(X>=bx)&(X<bx+g); pxl(o,rim,P_[3]); o[m]=0; low=(d<1)&(d>.80)&(Y<=y-29)&(X>bx+g/2)&(X<bx+g); pxl(o,low,P_[0])
    x1=3+n*(pw+g)+pw; rect(o,3,y-46,x1,y-42,P_[3]); rect(o,3,y-31,3,y-30,P_[1]); [rect(o,x,y-46,x+1,y-38,P_[1]) for x in range(12,x1,17)]
    for k in range(5): rect(o,3+k,y-46-k-1,x1+k,y-46-k,P_[4])
    for i in range(6): rect(o,x1+i,y-46-(i+1)//2,x1+i+1,y-29-(i+1)//2,P_[1])
    r=rnd(seed+4)
    for x in range(10,x1-8,23):         # stones that are gone from the top
        if r.rand()<.55: w=r.randint(6,13); o[y-52:y-46+r.randint(1,4),x:x+w]=0
    o[:y-36,:7]=0; o[:y-41,7:12]=0; moss(o,seed,12); tufts(o,seed,16); return outline(o)
def runestone():
    c=ramp('1e1a30','2c2744','3f3a5c','5a557c','7f7aa2'); o=cv(28,42)
    for y in range(4,41): f=11.5*min(1,math.sqrt(max(0,1-((12-y)/12)**2)) if y<12 else 1); rect(o,round(13-f),y,round(13+f),y+1,c[1]); rect(o,round(13-f),y,round(13-f)+3,y+1,c[2]); rect(o,round(13+f)-3,y,round(13+f),y+1,c[0]); dot(o,round(13-f),y,c[3])
    rect(o,8,3,18,4,c[4]); r=rnd(5)
    for y in range(12,33,5):
        for x in range(6,20,4): k=r.randint(4); g=H('7fd6cf') if r.rand()<.55 else c[3]; rect(o,x,y,x+1,y+3,g); k and dot(o,x+1,y+(k-1),g); k>2 and dot(o,x+2,y,g)
    tufts(o,2,7); return outline(o)
def armor_stand(full=True):
    """a wooden stand, with or without the Ironfang armor"""
    w=ramp('4a3040','7a4a48','a86c54','d09a70'); o=cv(30,40); rect(o,14,8,17,38,w[1]); rect(o,14,8,15,38,w[2]); rect(o,7,14,24,17,w[1]); rect(o,7,14,24,15,w[2]); rect(o,8,37,23,40,w[0]); rect(o,8,37,23,38,w[2])
    if full:
        L=ramp('3f3346','68505c','92706a','b98a78'); M=ramp('675c7a','a598ae','dccfd6','f4ecf2'); V=ramp('565440','7c7a4c','9d9a5c','c2be7a')
        rect(o,9,12,22,30,L[1]); rect(o,9,12,12,30,L[2]); rect(o,19,12,22,30,L[0]); [rect(o,9,y,22,y+1,L[0]) for y in(18,24)]; [dot(o,x,y,L[3]) for y in(16,21,27) for x in(11,15,19)]; rect(o,14,23,17,26,H('f4cb70'))
        rect(o,3,10,12,18,M[1]); rect(o,3,10,10,12,M[2]); rect(o,3,10,6,11,M[3]); rect(o,3,14,12,15,M[0]); rect(o,4,17,12,19,M[0]); rect(o,4,15,7,16,M[2])
        for k in range(9): rect(o,11+k,8+k//3,25,10+k//3+2,V[1 if k%3 else 2])
        rect(o,12,7,23,10,V[2]); rect(o,13,7,20,8,V[3]); rect(o,21,12,26,22,V[1]); rect(o,21,12,23,21,V[2]); rect(o,24,20,26,25,V[0]); [rect(o,x,29,x+3,33+(x%4),V[1 if x%2 else 2]) for x in range(9,21,3)]
    tufts(o,4,4); return o
def stairs():
    """three worn steps that lie in the grass under the great arch"""
    o=cv(66,46)
    for i in range(5): x,y=26-i*6,8+i*8; w=34-abs(i-2)*2; rect(o,x+2,y,x+w,y+5,DIRT[3]); rect(o,x+2,y,x+w-2,y+1,DIRT[4]); rect(o,x,y+1,x+w-1,y+5,DIRT[3]); rect(o,x+1,y+5,x+w-1,y+7,DIRT[1]); rect(o,x+w//2+i%2*5-3,y+1,x+w//2+i%2*5-2,y+5,DIRT[2])
    return o
ALL=dict(great_pillar=lambda:great(),pillar_a=lambda:pillar(34,16,142,1),pillar_b=lambda:pillar(31,15,122,2),pillar_c=lambda:pillar(27,13,100,3),pillar_d=lambda:pillar(24,11,82,4),column_a=lambda:column(58,1),column_b=lambda:column(48,2),column_c=lambda:column(40,3,True),column_d=lambda:column(66,5,True),blocks_a=lambda:blocks(0),blocks_b=lambda:blocks(1),blocks_c=lambda:blocks(2),blocks_d=lambda:blocks(3),blocks_e=lambda:blocks(4),wall_a=lambda:wall((9,18,27,18,9),1),wall_b=lambda:wall((27,18,18,9),2),wall_c=lambda:wall((9,18,18,27,27),3),wall_d=lambda:wall((18,9),4),wall_e=lambda:wall((9,9,18),6),arch_big=lambda:arch(50,92,20,1),arch_small=lambda:arch(36,70,15,3),colonnade=lambda:colonnade(4,2),runestone=lambda:runestone(),stairs=lambda:stairs())
if __name__=='__main__':
    W=cv(620,560); W[:]=(85,127,96,255); x=y=4; hh=0
    for n,f in ALL.items():
        s=f()
        if x+s.shape[1]>616: x=4; y+=hh+5; hh=0
        paste(W,s,x,y); x+=s.shape[1]+5; hh=max(hh,s.shape[0])
    Image.fromarray(W[:y+hh+4]).resize((1860,(y+hh+4)*3),0).save('/home/claude/v/ruins.png')
