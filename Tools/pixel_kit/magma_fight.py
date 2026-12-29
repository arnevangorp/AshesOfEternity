"""The fight of the Magma Knight as a moving picture for the owner: 20 pictures a second over the drawn arena."""
import sys,os,math,pickle; H_=os.path.dirname(os.path.abspath(__file__)); sys.argv=sys.argv[:1]; sys.path[:0]=['/tmp/hold',H_]
from magma_boss import *; from multiprocessing import Pool
DEF=dict(x=0,sink=0,lean=0,g=(-150,250),ang=118,two=False,off=(150,268),step=(0,0),wide=0,cape=0.,ph=0.,rage=0,nod=0,L=470,sq=1.,lift=0,wing=None)
def full(k,**z): d=dict(DEF); d.update(P_[k]); d.update(z); return d
def mixp(a,b,t):
    o={}
    for k in DEF:
        u,v=a[k],b[k]; o[k]=(v if t>=.5 else u) if isinstance(u,bool) or u is None or v is None else tuple(p+(q-p)*t for p,q in zip(u,v)) if isinstance(u,tuple) else u+(v-u)*t
    return o
def seq():
    """name -> pose"""
    D={}; st=full('stand'); 
    for i in range(4): D[f'st{i}']=full('stand',ph=i*1.57,sink=1.5*math.sin(i*1.57)); D[f'rg{i}']=full('rage',ph=i*1.57,wing=(.72,.82,.90,.82)[i]); D[f'ro{i}']=full('roar',ph=i*1.57,nod=(-6,6,-6,6)[i],wing=(1.,.94,1.,.94)[i]); D[f'pl{i}']=full('plant',ph=i*1.57); D[f'wk{i}']=full(('walk1','stand','walk2','stand')[i],ph=i*1.57,cape=.3)
    a,b,c=full('lift1'),full('high'),full('slam'); D['l0']=mixp(st,a,.5); D['l1']=a; D['l2']=mixp(a,b,.6); D['h0']=b; D['h1']=full('high',ph=2.6,sink=6); D['s0']=full('slam',ang=-40,g=(60,40),sink=30,L=470,sq=1.); D['s1']=c; D['s2']=full('slam',ph=3.4,cape=.35); D['u0']=mixp(c,full('plant'),.6)
    q,w=full('side'),full('sweep'); D['sd0']=mixp(st,q,.6); D['sd1']=q; D['sw0']=full('sweep',g=(-150,220),ang=150,lean=0,cape=.4); D['sw1']=full('sweep',g=(-40,250),ang=84,lean=14,sq=.6); D['sw2']=w; D['sw3']=full('sweep',ph=3.2,cape=.4)
    for i in range(4): D[f'fl{i}']=full('leap',wing=(1.,.78,.52,.80)[i],ph=i*1.4,step=(30+6*i,56-6*i))
    D['lp']=full('leap'); D['rs0']=full('rslam',ang=-40,g=(60,40),sink=30,L=470,sq=1.); D['rs1']=full('rslam'); D['rs2']=full('rslam',ph=3.6,cape=.4)
    D['kn0']=mixp(full('rslam',rage=0),full('kneel'),.6); [D.__setitem__(f'kn{i+1}',full('kneel',ph=i*1.6,sink=104+(0,3)[i%2])) for i in range(2)]
    # the film of the change: on his knees, the fire comes up in him, the cape burns, the wings
    for i in range(4): D[f'k{i}']=full('kneel',ph=i*1.5,nod=26,sink=104+(0,2,3,1)[i])
    for i in range(6): D[f'r{i}']=full('kneel',ph=2+i*.9,nod=26-6*i,sink=104-3*i,rage=1 if i>1 else 0,cape=.05*i)
    for i in range(3): D[f'w{i}']=full('plant',ph=i*1.3,rage=1,sink=70-24*i,wide=38,wing=(0.,.10,.22)[i])
    for i in range(3): D[f'o{i}']=mixp(full('plant',rage=1,sink=22,wide=38,wing=.3,ph=i),full('roar',ph=i),(.35,.7,1.)[i]); D[f'o{i}']['wing']=(.5,.85,1.12)[i]; D[f'o{i}']['two']=i==0
    return D
def one(a):
    BF.S=S3; o=shrink(a[1],PAL); BF.S=8; return a[0],o
if __name__=='__main__':
    D=seq(); C={k:boss(**v) for k,v in D.items()}; import azrael_kit as K; [K.clear(c) for c in C.values()]; PAL=pal_of([C['st0'],C['h0'],C['s1'],C['ro0'],C['rs1']],44,6,1.20,1.16)
    with Pool(2) as p: R=dict(p.map(one,list(C.items()),chunksize=3))
    pickle.dump(R,open('/home/claude/v/bossfight.pkl','wb')); print(len(R))
