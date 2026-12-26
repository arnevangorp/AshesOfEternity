"""Small pictures of the palace that the films need, without loading the level kits twice."""
from film_kit import *
def banner(w=40,h=92):
    o=cv(w,h); Y,X=np.mgrid[0:h,0:w]; C=[H(x) for x in('1e0c1c','3e1428','6a1f36','983448')]; e=h-10+np.abs((X%14)-7)*1.2; m=(Y<e)&(Y>3); o[m,:3]=ramp_at(C,.55+np.sin(X*.42)*.22-Y/h*.2,bayer(h,w),.7)[m]; o[m,3]=255; G=H('b87a34'); o[0:4,:]=(*H('5a3022').astype(int),255); o[m&((X==3)|(X==w-4))]=(*G.astype(int),255); cx=w/2-.5; cy=h*.42
    q=pm(w,h,[(cx-6,cy-6),(cx+6,cy-6),(cx+7,cy+2),(cx+3,cy+12),(cx-3,cy+12),(cx-7,cy+2)]); [q.__ior__(lm(w,h,[(cx+s*4,cy-4),(cx+s*12,cy-5),(cx+s*14,cy-16)],5,1.5)) for s in(-1,1)]; ink(o,q,H('e0a040')); [ink(o,em(w,h,cx+s*3,cy+1,1.6,1.8),C[1]) for s in(-1,1)]; return o
