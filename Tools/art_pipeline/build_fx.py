from paths import *
from px import *; import math
OUT=CUT+'/items'; rs=np.random.RandomState(5)
P=dict(fire=[(98,34,44),(176,62,46),(232,112,52),(250,180,84),(255,236,170)],soul=[(40,52,86),(62,98,132),(96,160,176),(150,214,214),(226,250,244)],light=[(120,86,52),(188,140,70),(232,188,104),(250,226,160),(255,250,226)],shade=[(48,34,72),(82,58,116),(126,94,162),(176,146,206),(228,212,242)])
def noise(h,w,s,o): 
    a=rs.rand(40,40).astype(np.float32) if o is None else o; return a
base=np.random.RandomState(9).rand(24,24).astype(np.float32); base=np.concatenate([base,base],1); base=np.concatenate([base,base],1)
def bolt(col,n=4,w=26,h=14):
    fr=[]
    for k in range(n):
        o=np.zeros((h,w,4),np.uint8)
        for y in range(h):
            for x in range(w):
                u=(x-(w-7))/1.0; v=y-(h-1)/2; tail=max(0,-u)
                nz=base[int((y/2.2)%24),int((x/3+k*1.5)%24)]
                r=math.hypot(max(0,u),v) if u>0 else abs(v)+0
                R=5.6-tail*.27+(nz-.5)*(1.2+tail*.32)
                q=(R-r)/5.6
                if q>0: c=min(4,int(q*4.2+(.9 if tail<5 else 0)-tail*.09+.2)); o[y,x]=(*P[col][max(0,c)],255)
        fr.append(o)
    return np.concatenate(fr,1)
for c in P: Image.fromarray(bolt(c)).save(f'{OUT}/fx_bolt_{c}.png')
# arrow of light
a=np.zeros((7,24,4),np.uint8); a[3,0:20]=(*P['light'][3],255); a[3,14:23]=(*P['light'][4],255); 
for i in range(4): a[3-i if i<4 else 0,20-i]=(*P['light'][3],255); a[3+i,20-i]=(*P['light'][3],255); 
a[2,1:4]=a[4,1:4]=(*P['light'][2],255); Image.fromarray(np.concatenate([a]*4,1)).save(f'{OUT}/fx_arrow.png')
# banded soft glow (additive)
g=np.zeros((96,96,4),np.uint8); Y,X=np.mgrid[0:96,0:96]; d=np.hypot(X-47.5,Y-47.5)/48; k=np.floor(np.clip(1-d,0,1)*6)/6; g[...,:3]=255; g[...,3]=(k**1.8*150).astype(np.uint8); Image.fromarray(g).save(f'{OUT}/fx_glow.png')
# brazier flame loop
fr=[]
for k in range(6):
    o=np.zeros((22,18,4),np.uint8)
    for y in range(22):
        for x in range(18):
            nz=base[int((y/3+k*2)%24),int((x/3)%24)]; t=(21-y)/21; R=(7.2*(1-t)**.8+1)*(.75+.5*nz)*(1 if t>.08 else .8); v=abs(x-8.5+math.sin(t*5+k*1.05)*1.6*t); q=(R-v)/7.5
            if q>0: o[y,x]=(*P['fire'][max(0,min(4,int(q*5.4+.5-t*1.4)))],255)
    fr.append(o)
Image.fromarray(np.concatenate(fr,1)).save(f'{OUT}/fx_flame.png')
# stone spikes (4 frames: crack, rising, full, crumbling), grey for ogres and green for the stone swords
def spike(cols,moss):
    fr=[]
    for k,hh in enumerate((5,16,26,20)):
        o=np.zeros((32,30,4),np.uint8); r=np.random.RandomState(4)
        for cx,w,h in ((9,5,.62),(21,5,.7),(15,7,1.)):
            H=max(2,int(hh*h))
            for y in range(H):
                t=y/H; ww=w*(1-t)**.75+.4; tilt=(cx-15)*.05*y
                for x_ in range(int(cx+tilt-ww),int(cx+tilt+ww)+1):
                    if 0<=x_<30:
                        side=(x_-cx-tilt)/ww; c=3 if side<-.35 else 2 if side<.25 else 1
                        if t>.82: c=min(4,c+1)
                        if (x_*7+y*3)%11==0: c=max(0,c-1)
                        o[30-y,x_]=(*cols[c],255)
                        if moss and y<H*.55 and (x_*5+y*7)%9<3: o[30-y,x_]=(*moss[(x_+y)%2],255)
        if k==3: m=r.rand(32,30)<.35; o[m]=0
        for x_ in range(3,28):
            if r.rand()<.8: o[30+(x_%2),x_]=(*cols[0],255)
        fr.append(o)
    return np.concatenate(fr,1)
G=[(40,36,50),(84,78,96),(120,112,130),(158,150,164),(204,198,204)]
Image.fromarray(spike(G,None)).save(f'{OUT}/fx_spike_stone.png'); Image.fromarray(spike(G,[(104,126,66),(74,96,58)])).save(f'{OUT}/fx_spike_green.png')
def rock(d):
    o=np.zeros((d,d,4),np.uint8); c=(d-1)/2; r=np.random.RandomState(d)
    for y in range(d):
        for x_ in range(d):
            a=math.atan2(y-c,x_-c); R=c*(.86+.14*math.sin(a*3+1)+.06*math.sin(a*7))
            if math.hypot(x_-c,y-c)<=R: q=(-(x_-c)*.5-(y-c)*.9)/c+r.uniform(-.18,.18); o[y,x_]=(*G[1 if q<-.45 else 2 if q<.25 else 3 if q<.85 else 4],255)
    return o
Image.fromarray(rock(9)).save(f'{OUT}/fx_rock_small.png'); Image.fromarray(rock(22)).save(f'{OUT}/fx_rock_big.png')
ims=[np.asarray(Image.open(f'{OUT}/{n}.png')) for n in('fx_spike_stone','fx_spike_green','fx_rock_small','fx_rock_big','fx_flame')]; print(sheet_view(ims,VIEW+'/fx.png',5,cols=3))
