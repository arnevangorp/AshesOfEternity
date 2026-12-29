"""The pages with the new Azrael for the owner. Run azrael_kit's versions first; they are kept in /tmp/az."""
import sys,os,pickle; H_=os.path.dirname(os.path.abspath(__file__)); sys.argv=sys.argv[:1]; sys.path[:0]=['/tmp/hold',H_]
import design_secret_pages as DP, azrael_kit as K
from design_secret_pages import *
O='/mnt/user-data/outputs/azrael/'; os.makedirs(O,exist_ok=True); COL=[tuple(min(255,v+26) for v in a) for a in sh.ISL['hollow']]
V={}
for n in K.ALL:
    f=f'/tmp/az/{n}.pkl'
    if not os.path.exists(f): pickle.dump(K.ALL[n](),open(f,'wb'))
    V[n]=pickle.load(open(f,'rb'))
T=dict(mourner=('1  The Weeping One','Your wings, now with real feathers. No hood: silver hair, and tears of light. His halo is cracked. He leans on the sword with both hands and waits for you.'),
 broken=('2  The Broken Wing','One wing is whole, the other one is torn to the bone. Black hair, cracks of light in his face, half a halo. He drags the sword over the ground.'),
 seraph=('3  The Blind One','Four pale wings with burnt ends. He tied a cloth over his eyes, because he cannot look at the wanderers any more. His golden halo fell apart.'),
 mix4=('4  My mix','The torn wing of 2, the silver hair and colors of 1, the cloth and the golden halo of 3. The light still runs out from under it: he cries anyway.'))
FOOT=(K.OX+446)//K.S; GY=(K.OY+K.GROUND)//K.S
def place(c,o,z,cx,base):
    q=up(o,z); shadow(c,cx,base-z,int(95*z*1.0),z); c.paste(q,(int(cx-FOOT*z),int(base-GY*z)),q)
def page(i,n):
    W,H=1840,1420; c,d=frame(W,H,'Azrael','The right hand of Death. Island 3, Hollow Crossing.'); gh=1050; c.paste(ground(W-56,gh,COL,3+i),(28,150)); base=150+gh-60; place(c,V[n],5,800 if n in('broken','mix4') else 850,base)
    h=HERO; q=up(h,5); X=1700 if n in('broken','mix4') else 1735; shadow(c,X,base-5,120,5); c.paste(q,(X-q.width//2,base-q.height),q); d.text((X,base+12),'you',font=JS(28),fill=INK,anchor='mt')
    y=150+gh+18; d.text((44,y),T[n][0],font=HD(52),fill=GOLD); text(d,44,y+70,T[n][1],JS(32),W-90,INK,38); f=O+T[n][0].replace('  ',' ')+'.png'; c.save(f); print(f,c.size)
def allpage():
    W,H=2520,1090; c,d=frame(W,H,'Azrael as a fallen angel','All four in the same size, with you beside them and the old one to compare.'); z=2; gh=450; c.paste(ground(W-56,gh,COL,3),(28,150)); base=150+gh-56; cw=(W-56)/4
    for i,n in enumerate(V): cx=28+cw*(i+.5); place(c,V[n],z,cx+(24 if n in('broken','mix4') else 0),base); d.text((cx,base+14),T[n][0],font=HD(36),fill=INK,anchor='mt')
    y=150+gh+20; h2=H-y-30; c.paste(ground(W-56,h2,COL,9),(28,y)); b2=y+h2-60; old=Image.open(f'{GA}/assets/characters/enemies/azrael/azrael.png').convert('RGBA').crop((0,0,168,192)); old=old.resize((336,384),0); shadow(c,250,b2-2,190,2); c.paste(old,(82,b2-376),old); d.text((250,b2+12),'before',font=JS(28),fill=INK,anchor='mt')
    q=up(HERO,2); shadow(c,520,b2-2,50,2); c.paste(q,(520-q.width//2,b2-q.height),q); d.text((520,b2+12),'you',font=JS(28),fill=INK,anchor='mt')
    Z=5; m=K.GS[...,3]>0; big=SWP.small(K.GS[...,:3].copy(),m,124,k=26,cover=.42); q=up(SWP.DEATH(52),Z).rotate(90,0,expand=True); q2=up(big,Z).rotate(90,0,expand=True); my=y+h2//2+10
    c.paste(q,(690,my-q.height//2),q); d.text((690,y+24),'Your Sword of Death',font=HD(36),fill=INK); x2=1080; c.paste(q2,(x2,my-q2.height//2),q2); d.text((x2,y+24),'His greatsword',font=HD(36),fill=INK)
    text(d,1760,y+130,'The same sword, made for him: more than twice as long, a broad blade with the same purple flames, a bigger skull and a handle for two hands.',JS(32),680,INK,38); c.save(O+'0 All four.png'); print(c.size)
allpage(); [page(i,n) for i,n in enumerate(V)]
