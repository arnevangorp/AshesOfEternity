"""Cuts the main character before and after his change (fifth and sixth figure) out of the owner's character sheet: hero_figures.npz.
before, after = the size of the last film; small = the size of the game."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","art_pipeline"))
from px import *
a=load("73203f24"); m=comps(matte(a,6.0,True,9,200),400); lb,n=ndi.label(m,np.ones((3,3))); B=sorted((o[1].start,o[1].stop,o[0].start,o[0].stop) for o in ndi.find_objects(lb) if o[0].stop-o[0].start>300)
def cut(b,S,px_,py_,k): r=a[b[2]-py_:b[3]+(8 if S==6 else 10),b[0]-px_:b[1]+10]; mm=m[b[2]-py_:b[3]+(8 if S==6 else 10),b[0]-px_:b[1]+10]; P=Pal(r,mm,k); return down(P.idx(r),mm,S,P)
np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)),"hero_figures.npz"),before=cut(B[-2],6,10,6,30),after=cut(B[-1],6,10,6,30),small=cut(B[-1],11,2,2,24))
