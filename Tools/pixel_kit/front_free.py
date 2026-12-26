"""The palace front in small, for the films: the same picture as in the level, halved, as a silhouette with lit windows."""
from film_kit import *
def small(w=196):
    import front_kit as FK
    o=FK.front(1); h=o.shape[0]; q=cv2.resize(o,(w,int(h*w/o.shape[1])),interpolation=cv2.INTER_AREA); a=q[...,3]>110; r=q.astype(float); lit=(r[...,0]>190)&(r[...,2]<170); f=lerp(r[...,:3]*.62,H('4a3a70'),.35); q[...,:3]=np.clip(np.where(lit[...,None],r[...,:3],f),0,255).astype(np.uint8); q[...,3]=np.where(a,255,0); q[~a]=0; rim(q,H('ffb890'),-1,0,.5); return q
