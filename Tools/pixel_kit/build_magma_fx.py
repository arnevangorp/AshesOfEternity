"""Fire of the stone rings, the burning feathers, the stones of the roof, the fire gauntlet as a weapon."""
import sys,os,json; H_=os.path.dirname(os.path.abspath(__file__)); sys.argv=sys.argv[:1]; sys.path[:0]=[H_]
from damage_kit import *; E_='../../Game/assets/effects/'; FL=[H(c) for c in('7a2430','c8401e','ff7a26','ffb84a','fff0a8')]; os.chdir(H_)
o=cv(12*6,24)
for f in range(6):
    for k,c,w in((1.,1,4.6),(.78,2,3.4),(.52,3,2.1),(.28,4,1.1)):
        L=22*k*(.86+.14*math.sin(f*2.1))
        for j in range(int(L)): u=j/L; s=math.sin(f/6*6.283+u*4)*2.4*u; ww=w*(1-u)**.7*(1.2-.4*abs(u-.3)); x0,x1=int(round(12*f+6+s-ww)),int(round(12*f+6+s+ww)); rect(o,max(12*f,x0),23-j,min(12*f+12,max(x1,x0+1)),24-j,FL[c])
Image.fromarray(o).save(E_+'fx_ringflame.png')
o=cv(14*4,28)
for f in range(4):
    c=cv(14,28); a=math.sin(f/4*6.283)*.32; P=lambda q:[(7+x*math.cos(a)-(y-16)*math.sin(a),16+x*math.sin(a)+(y-16)*math.cos(a)) for x,y in q]
    for q,col in(([(0,27),(4,20),(4,12),(1,4),(-3,11),(-4,20)],0),([(0,26),(3,20),(3,12),(1,6),(-2,12),(-3,20)],1),([(0,25),(2,20),(2,13),(0,9),(-2,14),(-2,20)],2),([(0,24),(1,19),(1,15),(-1,15),(-1,20)],4)): c[F.pm(14,28,P(q),False)]=(*FL[col],255)
    for j in range(7): x=7+int(round(math.sin(f*1.7+j)*1.5)); rect(c,x-1+(j>3),7-j,x+1,8-j,FL[(3,2,2,1,1,0,0)[j]])
    o[:,14*f:14*f+14]=c
Image.fromarray(o).save(E_+'fx_fire_feather.png'); r=trim(boulder(30,24,16,1.)); Image.fromarray(r).save(E_+'fx_roof_rock.png')
WP='../../Game/assets/weapons/'; J_=json.load(open(WP+'weapon_sprites.json')); raw=open(WP+'weapon_sprites.json').read()
for a,b in(('steel_fist','fire_fist'),('steel_gauntlets','fire_gauntlet')):
    i=np.array(Image.open(WP+a+'.png').convert('RGBA')); m=i[...,3]>0; l=i[...,:3].astype(float).mean(2)/255; R_=np.array([H(c) for c in('2a1820','5a2c34','8c4a3e','c47a4c','f0b070')],float); i[m,:3]=R_[np.clip((l*5.6-.6).astype(int),0,4)][m]; h=i.shape[0]; hot=m&(np.mgrid[0:h,0:i.shape[1]][0]>h*.80)&(l>.42); i[hot,:3]=H('ffb04a'); Image.fromarray(i).save(WP+b+'.png')
print(J_.get('steel_gauntlets'),J_.get('steel_fist')); s=dict(J_['steel_gauntlets']); s['in_hand']='fire_fist'; J_['fire_gauntlet']=s
if 'steel_fist' in J_: J_['fire_fist']=dict(J_['steel_fist'])
open(WP+'weapon_sprites.json','w').write(json.dumps(J_,indent=1 if '\n ' in raw else None))
