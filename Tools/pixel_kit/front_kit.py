"""The palace of the King from the outside: one wide front with towers, a keep behind it, lit windows, tusks and the great door."""
from fort_kit import *; import json
N0,N1,N2,N3,N4,N5=[H(c) for c in('3a3360','544c80','6f67a0','8f86bd','b3aad4','dad3ec')]; LT=[H(c) for c in('8a4a4e','d98a4c','ffc46a','fff0b4')]; RF=[H(c) for c in('2c2348','43305c','613c68','84506e','a86a78')]; GG=[H(c) for c in('8a5a36','cf9242','ffd06e','fff2bc')]; BN=[H(c) for c in('4a1f3e','752d4c','9c4058','bf5c62')]
class Pal:
    """palette with a haze: far parts are paler and bluer"""
    def __init__(s,far): s.C=[mixc(c,H('7a72ac'),far) for c in(N0,N1,N2,N3,N4,N5)]; s.R=[mixc(c,H('7a72ac'),far*.8) for c in RF]
def wall(o,x0,y0,x1,y1,P,seed,bw=14,bh=8):
    r=rnd(seed); C=P.C; rect(o,x0,y0,x1,y1,C[2]); y=y0; k=0
    while y<y1:
        x=x0-(k%2)*(bw//2)
        while x<x1:
            w=bw+r.randint(-3,4); a,b=max(x0,x),min(x1,x+w); e=min(y1,y+bh); t=r.rand()
            if b>a:
                if t<.14: rect(o,a,y,b,e,mixc(C[1],C[2],.4))
                elif t>.86: rect(o,a,y,b,e,mixc(C[2],C[3],.45))
                rect(o,a,y,b,y+1,mixc(C[2],C[3],.5)); rect(o,b-1,y,b,e,C[1])
            x+=w
        rect(o,x0,min(y1,y+bh)-1,x1,min(y1,y+bh),C[1]); y+=bh; k+=1
def edge(o,x0,y0,x1,y1,P): rect(o,x0,y0,x0+3,y1,P.C[4]); rect(o,x0+3,y0,x0+5,y1,P.C[3]); rect(o,x1-5,y0,x1,y1,P.C[1]); rect(o,x1-2,y0,x1,y1,P.C[0])
def cap(o,x0,x1,y,P,s=11):
    """merlons and a ledge on top of a wall"""
    rect(o,x0-3,y-4,x1+3,y+3,P.C[3]); rect(o,x0-3,y-4,x1+3,y-3,P.C[5]); rect(o,x0-3,y+2,x1+3,y+3,P.C[0]); n=max(2,round((x1-x0+6)/s)); q=(x1-x0+6)/n
    for i in range(n): a=int(x0-3+i*q+1); b=int(a+q*.62); rect(o,a,y-12,b,y-4,P.C[3]); rect(o,a,y-12,b,y-10,P.C[5]); rect(o,a,y-12,a+1,y-4,P.C[5]); rect(o,b-1,y-10,b,y-4,P.C[1])
def pane(o,x,y,w=8,h=16,big=False):
    KK.hole(o,x-2,x+w+2,y-3,y+h+1,N4); KK.hole(o,x,x+w,y,y+h,LT[1]); Y,X=grid(o); m=(X>=x)&(X<x+w)&(Y>=y+h*.35)&(Y<y+h); o[m]=(*LT[2],255); m=(X>=x+w*.3)&(X<x+w*.7)&(Y>=y+h*.5)&(Y<y+h-1); o[m]=(*LT[3],255); [rect(o,x,q,x+w,q+1,LT[0]) for q in range(y+5,y+h,6)]; rect(o,x+w//2,y,x+w//2+1,y+h,LT[0]); rect(o,x-3,y+h,x+w+3,y+h+3,N3); rect(o,x-3,y+h,x+w+3,y+h+1,N5)
def cone(o,cx,y,w,h,P):
    """pointed roof"""
    m=F.pm(o.shape[1],o.shape[0],[(cx-w/2-4,y),(cx-w*.22,y-h*.52),(cx,y-h),(cx+w*.22,y-h*.52),(cx+w/2+4,y)],False); Y,X=grid(o); tone(o,m,.70-(X-cx)/(w*.95)+np.where((Y+X//5*3)%6<1,-.16,0),P.R,5,.14); rect(o,cx-w//2-5,y-1,cx+w//2+5,y+2,P.C[4]); rect(o,cx-1,y-h-9,cx+1,y-h+2,GG[1]); rect(o,cx-2,y-h-10,cx+2,y-h-7,GG[2])
def keeptower(o,cx,y1,w,h,P,seed,roof=True,wins=2,tus=False):
    x0,x1=cx-w//2,cx+w//2; y0=y1-h; wall(o,x0,y0,x1,y1,P,seed); edge(o,x0,y0,x1,y1,P)
    if roof: cap(o,x0,x1,y0,P,9); cone(o,cx,y0-9,w,int(w*1.15),P)
    else: cap(o,x0,x1,y0,P); tus and [tusk(o,cx+s_*(w//2-3),y0-10,s_,30,11) for s_ in(-1,1)]
    for i in range(wins): pane(o,cx-4,y0+14+i*34)
def ban(o,x,y,w=22,h=62):
    c=hornbanner(w,h); m=c[...,3]>0; paste(o,c,x-c.shape[1]//2,y)
def waterarch(o,cx,y,w=62,h=44): KK.hole(o,cx-w//2-6,cx+w//2+6,y-h-6,y,N4); KK.hole(o,cx-w//2-3,cx+w//2+3,y-h-3,y,N3); KK.hole(o,cx-w//2,cx+w//2,y-h,y,H('1d1a3c')); [rect(o,x,y-h+8,x+3,y-6,N0) or rect(o,x,y-h+8,x+1,y-6,N1) for x in range(cx-w//2+5,cx+w//2-3,10)]; z=o[y-13:y,cx-w//2:cx+w//2]; z[...,:3]=H('2a5f8a'); z[::4,:,:3]=H('3885a8'); z[0:1,:,:3]=H('a4dfdc')
def front(open_=False,wd=1000,arches=(110,890)):
    """the whole front. foot of the wall = lower edge; the door is in the middle"""
    h=310; o=cv(wd,h); y=h-1; c=wd//2; A,B,D=Pal(.52),Pal(.26),Pal(0)
    # far: the keep with the throne hall, its great window looks over everything
    for x,w,t in((c-250,40,206),(c+250,40,206),(c-176,46,236),(c+176,46,236)): keeptower(o,x,y,w,t,A,int(x),True,3)
    wall(o,c-112,y-246,c+112,y,A,5); edge(o,c-112,y-246,c+112,y,A); cap(o,c-112,c+112,y-246,A); wall(o,c-70,y-268,c+70,y-248,A,8); cap(o,c-70,c+70,y-268,A)
    for s_ in(-1,1): tusk(o,c+s_*96,y-256,s_,50,17)
    KK.hole(o,c-30,c+30,y-236,y-168,A.C[4]); KK.hole(o,c-26,c+26,y-232,y-170,LT[1]); Y,X=grid(o); m=(((X-c)/24.)**2+((Y-y+192)/30.)**2<1); o[m]=(*LT[2],255); m=(((X-c)/14.)**2+((Y-y+190)/20.)**2<1); o[m]=(*LT[3],255); [rect(o,x,y-232,x+2,y-170,LT[0]) for x in(c-13,c-1,c+11)]; [rect(o,c-26,q,c+26,q+1,LT[0]) for q in(y-214,y-196,y-180)]; ogresign(o,c-.5,y-198,2.0,LT[0])
    for s_ in(-1,1): [pane(o,c+s_*72-4,y-222+k*32) for k in(0,1)]
    # middle: a second wall with round towers
    wall(o,c-330,y-138,c+330,y,B,11); cap(o,c-330,c+330,y-138,B)
    for s_ in(-1,1): keeptower(o,c+s_*318,y,54,186,B,30+s_,True,2); keeptower(o,c+s_*214,y,44,170,B,40+s_,True,2); [pane(o,c+s_*x-4,y-122) for x in(262,156)]
    # near: the outer wall
    wall(o,8,y-92,wd-8,y,D,21); cap(o,8,wd-8,y-92,D); rect(o,8,y-10,wd-8,y,N1); rect(o,8,y-12,wd-8,y-9,N3); rect(o,8,y-3,wd-8,y,N0)
    for x in range(40,wd-30,64):
        if abs(x-c)>120 and all(abs(x-a)>50 for a in arches): rect(o,x,y-86,x+9,y,N3); rect(o,x,y-86,x+2,y,N4); rect(o,x+7,y-86,x+9,y,N1)
    for a in arches: waterarch(o,a,y)
    for x in(26,wd-26,a_:=arches[0]+82,wd-a_): keeptower(o,x,y,50,132,D,int(x),False,1,True)
    for s_ in(-1,1): [pane(o,c+s_*x-4,y-66,8,18) for x in(154,286)]; ban(o,c+s_*220,y-78)
    # gatehouse
    wall(o,c-98,y-150,c+98,y,D,31,15,9); edge(o,c-98,y-150,c+98,y,D); cap(o,c-98,c+98,y-150,D)
    for s_ in(-1,1): x=c+s_*92; wall(o,x-20,y-168,x+20,y,D,50+s_); edge(o,x-20,y-168,x+20,y,D); cap(o,x-20,x+20,y-168,D,9); tusk(o,x,y-178,s_,46,16); pane(o,x-4,y-146,8,20); ban(o,x,y-112,22,64)
    KK.hole(o,c-52,c+52,y-98,y,N5); KK.hole(o,c-48,c+48,y-94,y,N3); KK.hole(o,c-42,c+42,y-88,y,GG[1]); KK.hole(o,c-40,c+40,y-86,y,H('1b1530')); z=cv(wd,h); KK.hole(z,c-37,c+37,y-83,y,(1,1,1)); k=z[...,3]>0; d=cv(wd,h)
    if open_: tone(d,k,.15+np.clip(1-np.hypot((X-c)/60.,(Y-y+20)/80.),0,1)*.9,[H('2a1c3c'),H('5a2f48'),H('a85a48'),H('ffb060')],4,.12)
    else: planks(d,c-37,y-86,c+37,y,9,4,(1,2,2)); [(rect(d,c-37,q,c+37,q+7,IRN[1]),rect(d,c-37,q,c+37,q+1,IRN[3]),[rect(d,x,q+3,x+2,q+5,IRN[3]) for x in range(c-34,c+34,8)]) for q in(y-66,y-42,y-18)]; rect(d,c-1,y-86,c+1,y,WOOD[0])
    o[k]=d[k]; import palace_kit as PK; PK.bigskull(o,c,y-116,1.25); return outline(o)
def lampost():
    o=cv(26,64); y=63; box(o,5,y,14,5,9,3,3,0,0); rect(o,10,16,13,y-9,IRN[1]); rect(o,10,16,11,y-9,IRN[3]); rect(o,6,14,17,17,IRN[1]); rect(o,7,3,16,14,LT[2]); rect(o,9,5,14,13,LT[3]); rect(o,6,2,17,4,IRN[1]); rect(o,8,0,15,2,IRN[2]); [rect(o,x,4,x+1,14,IRN[1]) for x in(7,15)]; return outline(o)
def kingstatue(seed=3):
    """the King in stone, larger than he is"""
    d=f'{os.path.dirname(os.path.abspath(__file__))}/../../Game/assets/characters/enemies/king'; j=json.load(open(d+'/king.json')); w,h=j['frame']; im=np.array(Image.open(d+'/king.png').convert('RGBA'))[:h,:w]; ys,xs=np.where(im[...,3]>0); im=im[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=im[...,3]>0; l=(im[...,:3]*[.3,.59,.11]).sum(2); v=np.clip((l-30)/170,0,1); C=np.array([N0,N1,N2,N3,N4,N5],np.uint8); im[m,:3]=C[np.clip(np.round(v*5+.2),0,5).astype(int)][m]
    h,w=im.shape[:2]; o=cv(w+20,h+34); y=o.shape[0]-1; box(o,3,y,w+4,9,28,seed,6,0,9); paste(o,im,8,y-30-h+3); moss(o,seed,16); return outline(o)
FRONT=dict(palacefront_0=lambda:front(0),palacefront_1=lambda:front(1),lampost=lampost,kingstatue=kingstatue)
if __name__=='__main__': sheet(FRONT,'/tmp/wd/fk.png',1010,1,(58,70,100,255))
