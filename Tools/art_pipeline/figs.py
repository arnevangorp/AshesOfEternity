from paths import *
from px import *
# name: (image key, x-range in 1200-wide units, target px height, palette size, matte thr)
F={}
def add(n,k,x0,x1,h,c=30,thr=5.0,close=17): F[n]=(k,x0,x1,h,c,thr,close)
add('player_down','8a00',120,280,56); add('player_right','8a00',390,535,56); add('player_up','8a00',645,805,56); add('player_left','8a00',930,1075,56)
for n,k,xs,h in [('ogre_raider','6f90',[(50,300),(375,525),(610,870)],66),('ogre_brute','6bf3',[(0,337),(337,545),(565,905)],82),
                 ('ogre_palace','4b2b',[(0,355),(355,562),(565,925)],96),('gorath','2633',[(0,355),(355,560),(565,925)],128)]:
    for v,x in zip(('down','right','up'),xs): add(f'{n}_{v}',k,x[0],x[1],h,34)
add('magma_ball','699a',30,225,50); add('ashbound_warrior','699a',240,520,62); add('magma_golem','699a',585,1185,108,34)
add('magma_knight','8e30',50,560,134,36); add('living_furnace','8e30',640,1140,112,34)
add('lost_wisp','35ab',65,245,44); add('hollow_wanderer','35ab',330,612,56); add('spectral_guardian','35ab',720,1148,90,34)
add('soul_caller','23ff',10,260,80); add('underworld_sentinel','23ff',290,668,116,34,3.4,33); add('azrael','23ff',672,1192,140,36)
add('halo_sentinel','6360',80,292,52,26,17,7); add('paladin_recruit','6360',405,592,58); add('radiant_knight','6360',700,1150,84,34)
add('lightkeeper','3be2',10,262,76,32); add('eternal_sentinel','3be2',320,672,120,34); add('immortal_king_alt','3be2',705,1190,122,40)
add('paladin_archer','e777',0,270,76,32); add('winged_guardian','e777',271,781,104,34); add('immortal_king','e777',700,1200,132,38)
add('npc_elder_woman','60da',85,268,49); add('npc_wounded_man','60da',355,552,56); add('npc_young_woman','60da',630,805,53); add('npc_old_man','60da',880,1112,51)
# final boss, added to ConceptArt/final during the first session. Very dark art, so a low matte threshold.
for v,x0,x1,h in (('down',5,322,146),('right',326,484,143),('up',515,803,146),('pose',806,1196,143)): add(f'final_boss_{v}','a76bb326',x0,x1,h,38,2.6,25)
S=8
def cut(n):
    k,x0,x1,h,c,thr,close=F[n]; im=load(k); sc=im.shape[1]/1200
    m=comps(matte(im,thr,close=close),110)
    lb,cn=ndi.label(m,np.ones((3,3))); com=ndi.center_of_mass(m,lb,range(1,cn+1)); keep=np.zeros(cn+1,bool)
    for i,(cy,cx) in enumerate(com): keep[i+1]= x0*sc<=cx<=x1*sc
    if n=='immortal_king':  # overlaps the wing range
        for i,(cy,cx) in enumerate(com): keep[i+1]=cx>800*sc
    m=keep[lb]
    if n=='immortal_king': m[int(.80*m.shape[0]):, int(935*sc):int(988*sc)]=False
    ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; y0,y1,a,b=ys[0],ys[-1]+1,xs[0],xs[-1]+1
    cim=im[y0:y1,a:b]; mm=m[y0:y1,a:b]; f=h*S/(y1-y0); W=max(1,int(round((b-a)*f/S)))*S
    cim=cv2.resize(cim,(W,h*S),interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_NEAREST); mm=cv2.resize(mm.astype(np.uint8),(W,h*S),interpolation=0)>0
    p=Pal(cim,mm,c); return p.idx(cim).astype(np.int32),mm,p
if __name__=='__main__':
    import pickle
    from PIL import ImageDraw
    D={}
    for n in F:
        i,m,p=cut(n); D[n]=(i,m,p.rgb,p.L); s=down(i,m,S,p); D[n+'#']=s; print(n,s.shape[1],s.shape[0],end=' | ')
    pickle.dump(D,open(CUT+'/D.pkl','wb'))
