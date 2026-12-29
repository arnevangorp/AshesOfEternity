"""In a blow the traveler bends his back. Clothes are painted on a straight back: straight() puts the rows above the hips upright,
bend() lets the painted picture lean again. Only the side pictures of the blows, whole pixels per row, nothing else changes."""
import os,sys,math,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art_pipeline')); from rigs import SIDE
def _each(j):
    w,h=j['frame']
    for r,n in enumerate(j['anchors']):
        mv,v=n.rsplit('_',1)
        if mv in SIDE and v in('right','left'):
            for f,q in enumerate(SIDE[mv]): yield r*h,f*w,w,h,math.tan(math.radians(q[4]))*(1 if v=='right' else -1),45+q[0]
def _go(a,j,way):
    o=a.copy()
    for y,x,w,h,k,hip in _each(j):
        for i in range(h):
            d=round(k*max(0,hip-i))*way
            if d: c=a[y+i,x:x+w]; z=np.zeros_like(c); (z.__setitem__(slice(d,None),c[:-d]) if d>0 else z.__setitem__(slice(None,d),c[-d:])); o[y+i,x:x+w]=z
    return o
def straight(a,j): return _go(a,j,-1)
def bend(a,j): return _go(a,j,1)
def rows(a,j):
    """row of every pixel in its own picture, in a blow counted from the top of the head"""
    w,h=j['frame']; row=np.repeat((np.arange(a.shape[0])%h)[:,None],a.shape[1],1).astype(float)
    for r,n in enumerate(j['anchors']):
        if n.rsplit('_',1)[0] in SIDE:
            for f in range(6):
                on=np.where(a[r*h:r*h+h,f*w:f*w+w,3].any(1))[0]; row[r*h:r*h+h,f*w:f*w+w]-=on[0]-6
    return row
