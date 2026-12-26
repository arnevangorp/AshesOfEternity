"""weapons, potions, HUD plates, outfits -> sprites + meta"""
from paths import *
from px import *; import json
OUT=CUT+'/items'; os.makedirs(OUT,exist_ok=True); S=8; meta={}
def cutbox(key,box,h,thr=6,k=18,unit=470,close=9,cover=.42,hole=150,minarea=60,full=False):
    im=load(key); sc=max(im.shape[:2])/unit; m=comps(matte(im,thr,shadow=False,close=close,hole=hole),minarea)
    lb,n=ndi.label(m,np.ones((3,3))); com=ndi.center_of_mass(m,lb,range(1,n+1)); keep=np.zeros(n+1,bool)
    for i,(cy,cx) in enumerate(com): keep[i+1]=box[0]*sc<=cx<=box[2]*sc and box[1]*sc<=cy<=box[3]*sc
    m=keep[lb]
    if full: z=np.zeros_like(m); z[int(box[1]*sc):int(box[3]*sc),int(box[0]*sc):int(box[2]*sc)]=True; m&=z
    ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; y0,y1,a,b=ys[0],ys[-1]+1,xs[0],xs[-1]+1
    c=im[y0:y1,a:b]; mm=m[y0:y1,a:b]; f=h*S/(y1-y0); W=max(1,int(round((b-a)*f/S+.25)))*S
    c=cv2.resize(c,(W,h*S),interpolation=cv2.INTER_AREA if f<1 else 0); mm=cv2.resize(mm.astype(np.uint8),(W,h*S),interpolation=0)>0
    p=Pal(c,mm,min(k,max(4,mm.sum()//50))); return down(p.idx(c).astype(np.int32),mm,S,p,cover)
# name: key, box, game length px, grip (0=top..1=bottom), grip x fraction
W=[('sword_basic','934c',(46,12,98,200),36,.86),('war_hammer','934c',(14,220,118,452),46,.78),
('dagger_a','bda8',(12,136,46.5,266),22,.82),('dagger_b','bda8',(46.5,136,80,266),22,.82),('greatsword','bda8',(88,56,156,344),50,.84),('spear','bda8',(178,40,206,402),60,.62),('halberd','bda8',(222,40,304,402),60,.66),
('battle_axe','2f04',(20,22,120,212),44,.76),('hand_axe_a','2f04',(137,48,188,182),26,.78),('hand_axe_b','2f04',(192,48,242,182),26,.78),('mace','2f04',(262,22,324,208),40,.8),('stone_maul','2f04',(348,22,452,212),46,.78),
('chain_sickle','1a3f',(20,25,92,195),38,.86),('quarterstaff','1a3f',(144,12,164,210),56,.55),('knight_sword','1a3f',(205,25,253,195),38,.86),('shield','1a3f',(253,75,315,175),24,.5),('steel_gauntlets','1a3f',(345,72,442,167),16,.5),
('sword_fire','42c6',(16,12,88,264),42,.84),('sword_water','42c6',(104,12,182,264),42,.84),('sword_earth','42c6',(194,12,276,264),42,.84),('sword_wind','42c6',(284,12,368,264),42,.84),('sword_shadow','42c6',(380,10,456,264),42,.84),
('greatsword_earth','9926',(108,0,206,304),54,.84),('greatsword_molten','9926',(264,0,364,304),84,.84),('greatsword_molten_hand','9926',(264,0,364,304),54,.84),
('scythe','6f21',(186,30,312,412),64,.62),('sun_staff','7d2d',(78,3,174,304),64,.6),('bow_wood','6bbf',(212,4,262,216),42,.5),('bow_gold','6bbf',(212,222,262,448),46,.5),
('death_sword','c817',(66,2,154,296),52,.84),('holy_spear','c817',(192,2,260,296),64,.62),('death_scythe','c817',(282,2,442,296),62,.66),
('fire_gauntlet_icon','5b13',(22,44,104,250),26,.5),('fire_gauntlet_hand','5b13',(228,44,288,248),13,.45)]
ims=[]
for n,k,b,h,g in W:
    s=cutbox(k,b,h)
    if n.startswith('bow'):
        a=s[...,3]>0; x=min(np.where(a[1])[0][0],np.where(a[-2])[0][0]); q=s[2:-2,x]; q[q[:,3]==0]=(206,196,214,255)
    Image.fromarray(s).save(f'{OUT}/{n}.png'); a=s[...,3]>0; row=min(h-1,int(h*g)); xs=np.where(a[row])[0] if a[row].any() else np.array([s.shape[1]//2]); meta[n]=dict(size=[s.shape[1],s.shape[0]],grip=[float((xs[0]+xs[-1]+1)/2),float(h*g)],source=k); ims.append(s)
print(sheet_view(ims,VIEW+'/w1.png',3,cols=17))
# potions: native concept resolution for HUD, smaller for the world
pots=[]
for n,b in(('potion_health',(25,70,106,185)),('potion_mana',(32,240,98,395))):
    big=cutbox('5b0c',b,30 if 'health' in n else 40,thr=6,k=16,cover=.5); 
    Image.fromarray(big).save(f'{OUT}/{n}.png'); sm=cutbox('5b0c',b,17 if 'health' in n else 21,thr=6,k=12,cover=.5); Image.fromarray(sm).save(f'{OUT}/{n}_small.png'); pots+=[big,sm]
print(sheet_view(pots,VIEW+'/w2.png',8))
# flame from the gauntlet concept (used as the projectile reference)
fl=cutbox('5b13',(364,84,462,160),20,k=10,full=True); Image.fromarray(fl).save(f'{OUT}/flame_ref.png')
# HUD plates
im=load('b312'); C=1/5.8
tiers=[dict(b=(112,108,914,362),h=(236,153,846,199),m=(220,278,834,322),e=790),dict(b=(98,424,926,712),h=(254,474,850,520),m=(254,611,840,656),e=780),
       dict(b=(98,744,924,1054),h=(238,822,858,867),m=(240,959,860,1001),e=760),dict(b=(74,1086,944,1454),h=(270,1185,860,1230),m=(256,1322,862,1368),e=740)]
hud=[]; hv=[]
for t,q in enumerate(tiers,1):
    x0,y0,x1,y1=q['b']; w,h=round((x1-x0)*C),round((y1-y0)*C); c=im[y0:y1,x0:x1].copy(); m=comps(matte(im,5.0,shadow=False,close=9,hole=400),80)[y0:y1,x0:x1]
    L=lab(c); info={}; fulls={}
    for kk in('h','m'):
        a,b,cc,d=q[kk]; a-=x0;cc-=x0;b-=y0;d-=y0; reg=np.zeros(m.shape,bool); reg[b:d,a:cc]=True
        ex=q['e']-x0; emp=np.median(c[b:d,ex-8:ex+8],axis=1)      # colour of the empty track, per row
        eL=lab(emp[:,None].astype(np.uint8))[:,0]; fx=a+90; fc=np.median(c[b:d,fx:fx+60],axis=1); fL=lab(fc[:,None].astype(np.uint8))[:,0]
        LL=L[b:d,a:cc]; de=np.sqrt(((LL-eL[:,None])**2).sum(2)); 
        fill=(LL[...,1]>14)&(LL[...,0]<60) if kk=='h' else (LL[...,2]<-7)&(LL[...,1]<2)
        # drop rows that are really frame
        rowok=(np.sqrt(((fL-eL)**2).sum(1))>10); inner=((de<7)|fill)&rowok[:,None]; inner=ndi.binary_opening(inner,np.ones((5,5)))
        lb,n=ndi.label(inner); 
        if n: s=ndi.sum(inner,lb,range(1,n+1)); inner=lb==(1+int(np.argmax(s)))
        inner=ndi.binary_closing(inner,np.ones((7,7)))
        sub=c[b:d,a:cc]; ee=np.repeat(emp[:,None],cc-a,1); sub[inner]=ee[inner]; m[b:d,a:cc]|=inner
        full=np.zeros(m.shape+(3,),np.uint8); fm=np.zeros(m.shape,bool); fcol=np.repeat(fc[:,None],cc-a,1); full[b:d,a:cc][inner]=fcol[inner]; fm[b:d,a:cc]=inner; fulls[kk]=(full,fm)
    c8=cv2.resize(c,(w*S,h*S),interpolation=1 if C*S>1 else 3); m8=cv2.resize(m.astype(np.uint8),(w*S,h*S),interpolation=0)>0; p=Pal(c8,m8,30); plate=down(p.idx(c8).astype(np.int32),m8,S,p,.5)
    Image.fromarray(plate).save(f'{OUT}/hud_t{t}.png'); show=plate.copy()
    for kk,nm in(('h','health'),('m','mana')):
        f8=cv2.resize(fulls[kk][0],(w*S,h*S),interpolation=0); g8=cv2.resize(fulls[kk][1].astype(np.uint8),(w*S,h*S),interpolation=0)>0; pp=Pal(f8,g8,4); ff=down(pp.idx(f8).astype(np.int32),g8,S,pp,.6)
        Image.fromarray(ff).save(f'{OUT}/hud_t{t}_{nm}.png'); a=ff[...,3]>0; xs=np.where(a.any(0))[0]; ys=np.where(a.any(1))[0]; info[nm]=[int(xs[0]),int(ys[0]),int(xs[-1]+1),int(ys[-1]+1)]
        cut=int(xs[0]+(xs[-1]-xs[0])*.6); z=a.copy(); z[:,cut:]=False; show[z]=ff[z]
    hud.append(dict(size=[w,h],**info)); hv+=[plate,show]
meta['hud']=hud; print(hud); print(sheet_view(hv,VIEW+'/w3.png',4,cols=2))
json.dump(meta,open(f'{OUT}/items.json','w'),indent=1)
# outfits: front stills for all six story outfits
xs=[(75,310),(385,610),(690,920),(980,1235),(1290,1598),(1620,1928)]; nm=['1_traveler','2_ironfang','3_ashen','4_hollow','5_gilded','6_death']; oo=[]
for n,(a,b) in zip(nm,xs):
    u=1983/470; s=cutbox('7320',(a/u,0,b/u,190),58 if n[0]=='6' else 56,thr=5,k=30,close=17,hole=500); g=s[-5:]; g[(lab(g[...,:3])[...,0]<19)]=0; Image.fromarray(s).save(f'{OUT}/outfit_{n}.png'); oo.append(s)
sheet_view(oo,VIEW+'/w4.png',6)
