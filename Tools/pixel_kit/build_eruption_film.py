"""The film after the Magma Knight (eruption_shots.py): the pictures of design_eruption.py taken apart into layers that move. python3 build_eruption_film.py [show]
The black bars cut the picture: 138 of the 180 lines are seen. 1 pixel = 2 game pixels, only Azrael on the cliff is in fine pixels (size 1)."""
import sys; SHOW=sys.argv[1:]
from design_eruption import *; import design_eruption as DE
from eruption_shots import ERUPTION
OUT=os.path.join(H_,'../../Game/assets/films/'); LAY={}
def save(n,o,fr=1): LAY[n]=(o,fr)
def only(f):
    o=cv(W,HT); f(o); return o
cx=166
save('e1_sky',sky(W,HT,R('0f0a1c','17102a','241634','3a1c3c','5a2a40'))); save('e1_red',sky(W,HT,R('0f0a1c','1c1230','35183a','6a2438','b0402f')))
save('e1_cloud',only(lambda o:cloud(o,cx,60,(cx,62),2,130,170,0)))
save('e1_hill',only(lambda o:mountain(o,cx,60,141,15,126))); save('e1_shore',only(lambda o:ink(o,pm(W,HT,[(0,139),(26,133),(60,137),(84,140),(0,141)],False),H('1a1226')))); save('e1_rivers',only(lambda o:rivers(o,cx,60,140,5,5,120)))
save('e1_fire',np.concatenate([only(lambda o:fountain(o,cx,62,4+k))[0:74,86:246] for k in range(4)],1),4)
def seas(red):
    L=[]
    for k in range(4):
        o=cv(W,HT); sea(o,139,cx+(0,1,0,-1)[k],**({} if red else {'wide':-400})); a=o[139:].copy(); L.append(np.stack([np.roll(a[y],((k+y)%4-1.5>0)*(1+y//14)*(1 if y%2 else -1),0) for y in range(a.shape[0])]))
    return np.concatenate(L,1)
save('e1_dark',seas(False),4); save('e1_sea',seas(True),4)
save('e2_back',shore(False)[::2,::2]); F_=[]
for k in range(4):
    q=cv(20,44); s=(0,1.2,-.6,-1.4)[k]; g=(1,.92,1.06,.96)[k]
    for c,w,h in(('d9421f',7,1),('ff9a34',4.5,.8),('fff0b8',2,.6)): ink(q,pm(20,44,[(10-w*.5,42),(10-w,42-26*h*g),(10+s,42-38*h*g),(10+w,42-24*h*g),(10+w*.5,42)]),H(c))
    F_.append(q)
save('e2_fire',np.concatenate(F_,1),4)
a=azback().copy(); al=a[...,3]>0; rim=al&~np.roll(al,2,1); a[rim,:3]=(a[rim,:3]*.4+np.array((255,140,80))*.6).astype(np.uint8); save('e2_him',a)
c=close()[::2,::2].copy(); save('e3_back',c); g=c.copy(); m=(np.abs(g[...,:3].astype(int)-np.array(H('e6cf9c')[:3])).sum(2)<70)&(np.mgrid[0:HT,0:W][0]<100); g[~m]=0; g[m,:3]=(120,96,50); save('e3_halo',g)
t=cv(9,14); ink(t,pm(9,14,[(4,0),(7,8),(4,13),(1,8)],False),H('7fe0e6')); ink(t,pm(9,14,[(4,3),(5,8),(4,11),(3,8)],False),H('eaffff')); save('e3_tear',t)
if SHOW:
    import build_films as B; B.LAY.update(LAY); T=[(0,1.),(0,2.9),(0,4.2),(0,7.5),(1,2.),(1,8.),(2,1.),(2,4.6)]; q=np.zeros((4*280,1284,3),np.uint8)
    for i,(n,t_) in enumerate(T):
        s=ERUPTION['shots'][n]; big=np.repeat(np.repeat(B.still({**s,'layers':[l for l in s['layers'] if l[0]!='e2_him']},t_),2,0),2,1)
        if n==1: r=cv(640,276); r[...,:3]=big; r[...,3]=255; k=t_/10.9; over(r,a,148*2,round((-20+8*k)*2)); big=r[...,:3]
        q[i//2*280:i//2*280+276,i%2*644:i%2*644+640]=big
    Image.fromarray(q).save('/tmp/v2/ef.png')
for n,(o,_) in LAY.items(): Image.fromarray(o).save(f'{OUT}{n}.png')
print(len(LAY),'pictures')
