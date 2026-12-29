"""Everything around The Unclaimed except himself: arms that come up out of the black, small hands, his boats, the black figures (also of the staff), the sleepers he is made of, Orla and the Knot-Keeper,
the Staff of Shadows and its picture on the screen. python3 build_unclaimed_fx.py"""
import json,math,numpy as np; from PIL import Image; import unclaimed_rig as R, unclaimed_cut as U, unclaimed_folk as UF, unclaimed_scene as S, build_hollow_folk as BF
G='../../Game/assets/'; E=G+'effects/'; TAU=2*math.pi; save=lambda o,p:(Image.fromarray(o).save(p),print(p.split('assets/')[1],o.shape[1],o.shape[0]))
def sheet(rows): h=max(o.shape[0] for r in rows for o in r); w=max(o.shape[1] for r in rows for o in r); b=np.zeros((h*len(rows),w*max(map(len,rows)),4),np.uint8); [b.__setitem__((slice(j*h+h-o.shape[0],j*h+h),slice(i*w+(w-o.shape[1])//2,i*w+(w-o.shape[1])//2+o.shape[1])),o) for j,r in enumerate(rows) for i,o in enumerate(r)]; return b
def pool_arm(k,t):
    """k = which of three arms, t 0..1 = how far it is out; the foot in the middle of the lower edge"""
    o=np.zeros((R.H,R.W,4),np.uint8); up=max(0.,min(1.3,t)); fx,fy=80,110; L=(56,48,62)[k]; a=(-1.45,-1.75,-1.57)[k]; d=(1-up)*(L+14); w=math.sin(t*9+k)*3; b=(fx+w*.2,fy+8+d); h=(fx+math.cos(a)*L*.5+w,fy-L+d); l=k%2==0; R.limb(o,U.FORE_L if l else U.FORE_R,(505,350) if l else (915,385),262 if l else 228,b,h,(U.ROBE,U.DARK,U.ROBE)[k],.74 if l else .82); [R.bandage(o,b,h,q,19 if l else 16,U.LINEN if l else U.LINEN[:5],k*3+i,w*.4) for i,q in enumerate((.30,.46))]
    o[fy+R.TY_+1:]=0; return o[fy+R.TY_-79:fy+R.TY_+1,fx+R.TX_-32:fx+R.TX_+32]
def small_hand(k,i):
    o=np.zeros((R.H,R.W,4),np.uint8); a=math.sin(TAU*i/6+k)*9; poly,at,r=((U.HAND2,(1300,375),180-40),(U.HAND2,(1300,375),180-40),(U.HAND2,(1300,375),180-54),(U.HAND2,(1300,375),180-54))[k]; R.piece(o,'b',poly,at,(80,106+(k%2)*3+math.sin(TAU*i/6+k*2)*2),4.4+k*.2,r+a,ramp=U.BONE); y=108+R.TY_; o[y+1:]=0; o=o if k%2 else np.roll(o[:,::-1],2*(80+R.TX_)-R.W,1); return o[y-27:y+1,80+R.TX_-13:80+R.TX_+13]
def figures():
    rows=[]
    for k in range(6):
        f=S.figure(k); r=S.figure(k,1.,1.); h=f.shape[0]; P=(3,2); W_=lambda o,**q:BF.warp(o,P,**q); L=[]
        for t in(.18,.38,.62,.84): n=int(h*t); L.append(np.concatenate([np.zeros((h-n+4,f.shape[1]+6,4),np.uint8),W_(f)[2:2+n]],0)[-h-4:])
        L+=[W_(f,shear=2.*1,wave=1.1,ph=TAU*i/6,lift=(0,1,0,0,1,0)[i]) for i in range(6)]+[W_(r,shear=1.5*math.sin(TAU*i/4),wave=.8,ph=TAU*i/4) for i in range(4)]; rows.append(L)
    return sheet(rows)
def sleepers():
    L=[]
    for k in range(6): s=np.rot90(S.SHAPES[k],1).copy(); m=s[...,3]>0; l=S.HF.lum(s); s[m,:3]=np.clip(np.array(U.LINEN)[np.clip((l[m]/44+1).astype(int),1,5)],0,255); L.append(s)
    return sheet([L])
def icon():
    o=np.zeros((28,28,4),np.uint8); Y,X=np.mgrid[0:28,0:28]; d=np.hypot((X-13.5)/13,(Y-21)/6); o[d<1.]=(106,54,196,255); o[d<.86]=(12,7,24,255); f=S.figure(0); f=np.array(Image.fromarray(f).resize((f.shape[1]//2,f.shape[0]//2),0)); f=UF.crop(f)
    for x,h in((3,.8),(17,.8),(9,1.)): q=f[:int(f.shape[0]*h)][:22]; y=22-q.shape[0]; q=q[:, :10]; m=q[...,3]>0; z=o[max(0,y):22,x:x+q.shape[1]]; q=q[-z.shape[0]:]; m=q[...,3]>0; z[m]=q[m]
    return o
if __name__=='__main__':
    T=[0,.22,.55,.85,1.05,1.12,1.06,1.,1.,1.02,1.,.92,.7,.4,.12]; save(sheet([[pool_arm(k,t) for t in T] for k in range(3)]),E+'fx_pool_arm.png'); save(sheet([[small_hand(k,i) for i in range(6)] for k in range(4)]),E+'fx_small_hand.png'); save(figures(),E+'fx_shadow_folk.png'); save(sheet([UF.boats()]),E+'fx_dead_boats.png'); save(sleepers(),E+'fx_sleepers.png'); save(icon(),E+'shadow_icon.png'); save(UF.orla_lies(),G+'environment/landing/orla_lies.png')
    BF.person('npc_orla',UF.orla()); BF.person('npc_knots',UF.knots()); s=UF.staff(); save(s,G+'weapons/staff_shadows.png'); f=G+'weapons/weapon_sprites.json'; d=json.load(open(f)); d['staff_shadows']=dict(size=[s.shape[1],s.shape[0]],grip=[4.5,31.8],source='quarterstaff'); open(f,'w').write(json.dumps(d,indent=1)+'\n')
    L=[E+n+'.png' for n in('fx_pool_arm','fx_small_hand','fx_shadow_folk','fx_dead_boats','fx_sleepers','shadow_icon')]+[G+'characters/npcs/npc_orla/npc_orla.png',G+'characters/npcs/npc_knots/npc_knots.png']; I=[Image.open(p).convert('RGBA') for p in L]; c=Image.new('RGB',(2000,sum(i.height*2+8 for i in I)),(90,84,130)); y=0
    for i in I: q=i.resize((i.width*2,i.height*2),0); c.paste(q,(0,y),q); y+=q.height+8
    c.save('/tmp/k5/fx.png')
