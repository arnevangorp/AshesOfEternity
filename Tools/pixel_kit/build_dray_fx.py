"""Pictures for the attacks of Dray and for the lost souls of the traveler (Game/assets/effects)."""
from ender_kit import *
OUT=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','effects'))
def save(n,L): o=np.concatenate(L,1) if isinstance(L,list) else L; Image.fromarray(o).save(f'{OUT}/{n}.png'); print(n,o.shape[1],o.shape[0])
def wave_(k):
    o=cv(46,84); Y,X=grid(o); d=np.hypot((X+30)/1.,(Y-42)/1.); an=np.degrees(np.arctan2(Y-42,X+30)); w=np.cos(np.radians(an*2.05)); q=np.abs(an)<43
    for u,c in((17,AUR[0]),(13,AUR[1]),(8.5,AUR[2]),(5,AUR[3]),(2.4,AUR[4])): ink(o,q&(d<66+2*math.sin(k*1.57))&(d>66-u*np.clip(w,0,1)-(1.5*np.sin(Y*.7+k*2) if u>8 else 0)),c)
    r=rnd(k); [box(o,x,y,x+2,y+2,AUR[r.randint(1,4)]) for x,y in zip(r.randint(0,24,7),r.randint(8,76,7))]; return o
def flame_(k):
    o=cv(30,52); h=(12,34,48,40,18)[k]; s=math.sin(k*2.)*3; 
    for u,c in((11,AUR[0]),(8,AUR[1]),(5,AUR[2]),(2.6,AUR[3]),(1.2,AUR[4])): ink(o,pm(30,52,[(15-u,50),(15-u*.7+s*.3,50-h*.45),(15+s,50-h*(.55+u*.045)),(15+u*.8+s*.4,50-h*.4),(15+u,50)]),c)
    if k<4: r=rnd(k+3); [box(o,x,y,x+2,y+2,AUR[r.randint(2,5)]) for x,y in zip(r.randint(3,26,5),r.randint(4,40,5))]
    return o
def hole_(k):
    o=cv(110,110); a=k/8*2*math.pi/1.; Y,X=grid(o); X=X-55; Y=(Y-55); d=np.hypot(X,Y*1.25); an=np.arctan2(Y,X); 
    for lim,c,t in((52,AUR[0],.1),(44,AUR[1],.35),(34,AUR[2],.55),(27,AUR[3],.8)): q=(np.sin(an*3+np.log(d+1)*6.5-a*3)>t)&(d<lim)&(d>13)&(bayer(110,110)<1.25-d/lim); ink(o,q,c)
    ink(o,d<17,AUR[4]); ink(o,d<15.4,AUR[2]); ink(o,d<14.4,C('05030d')[0]); ink(o,(np.hypot(X/34.,Y/8.)<1)&(np.hypot(X/30.,Y/5.2)>1)&~((d<14.4)&(Y<0)),AUR[4]); return o
def star_(k):
    o=cv(24,72); Y,X=grid(o)
    for u,c in((9,AUR[0]),(6.6,AUR[1]),(4.4,AUR[2]),(2.4,AUR[4])): m=pm(24,72,[(12-u*.2,2+k),(12-u,54),(12-u*.6,64),(12+u*.6,64),(12+u,54),(12+u*.2,2+k)],True); q=m&(bayer(72,24)<(Y/46.)); ink(o,q,c)
    r_=rock(13,12,k%2+3); rim(r_,AUR[4],0,-1,1.); rim(r_,AUR[3],1,0,.8); over(o,r_,6,54); return o
if __name__=='__main__':
    save('fx_lostsoul',[soul(.32,k)[:36,:23] for k in range(4)]); i=cv(26,30); s=soul(.30,0); over(i,s[:30],2,-1); save('soul_icon',i); save('fx_nightwave',[wave_(k) for k in range(4)]); save('fx_graveflame',[flame_(k) for k in range(5)]); save('fx_hole',[hole_(k) for k in range(8)]); save('fx_star',[star_(k) for k in range(4)])
    save('fx_crownsword',[turn(sword(.24,True,k,True),-90)[18:58,:][:,:] for k in range(4)])
