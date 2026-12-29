"""Volcano, level 1, place 1: The Burnt Village. The plan comes from design_ash1.py, which the owner approved as a picture.
Running it overwrites scenes/world/ashen_1.tscn, scenes/props/ash and assets/environment/ash."""
import os; os.environ['PLACE']='112x56x1.9'
from ash_level import *; import design_ash1 as D1, ash_homes
POTS=[('LilyFont','lily_font',1250,456),('PotionVillage','pedestal_health',596,742),('PotionPier','pedestal_mana',330,770),('PotionRuin','pedestal_health',1016,454),('PotionShrine','pedestal_health',420,142),('PotionEast','pedestal_health',1822,612),('PotionTop','pedestal_mana',1390,300)]
HELMTREE=(1580,800)      # the dead tree with the helmet of the old wanderer
FOLK=[('Cinder',536,664,'npc_cinder'),('Ilse',392,560,'npc_ilse')]; HEARTH=(500,668); BURN=[('FireYard',870,806,(690,740,1010,850)),('FireRuin',1190,480,(1010,440,1330,560)),('FireStones',250,276,(214,254,420,340))]
def more(s):
    for n,_,x,y in POTS: reserve(s,x,y,28,34,n)
    for n,x,y,_ in FOLK: reserve(s,x,y,26,56,n)
    reserve(s,*HEARTH,34,24,'hearth'); reserve(s,*HELMTREE,70,60,'HelmTree')
Ash.more=more
def hearth(n):
    """round of stones with ash in it, n = how many little fires sit in it"""
    o=cv(38,34); Y,X=grid(o); m=((X-18.5)/18.)**2+((Y-26)/7.4)**2<1; tone(o,m,.55-(Y-26)/20.,[ROCK[0],ROCK[1],ROCK[1]],3,.2); r=rnd(4)
    for k in range(13): a=k/13*2*math.pi; x,y=18.5+math.cos(a)*15,26+math.sin(a)*5.4; q=((X-x)/3.6)**2+((Y-y)/2.7)**2<1; tone(o,q,.9-(Y-y+2)/6.-(X-x)/12.,STONE,k,.1)
    line(o,(12,27),(24,24),[H('1c1424'),H('6a2a30'),FIRE[1],FIRE[2]][n],2); line(o,(13,24),(25,27),[H('2a1c30'),H('8a3430'),FIRE[1],FIRE[2]][n],2)
    for k in range(n): f=small(KK.flame(k),.62 if n==3 and k==1 else .5); x=(18,11,25)[k] if n<3 else (18,10,26)[k]; paste(o,f,x-f.shape[1]//2,26-f.shape[0]+(k==0))
    return outline(o)
def small(f,s): f=np.ascontiguousarray(f); return np.array(Image.fromarray(f).resize((max(1,int(f.shape[1]*s)),max(1,int(f.shape[0]*s))),0))
def littlefire(k):
    """a small flame with eyes and feet. 0-3 runs, 4-5 stands and breathes"""
    o=cv(18,22); Y,X=grid(o); run=k<4; sq=(0,1)[k==5]; cx=9; b=18+(0 if run else sq); top=(3,1,4,2,3,5)[k]; sway=np.sin(Y*.55+k*1.6)*(1.1 if run else .5)*(b-Y)/14.; r=np.clip((Y-top)/(b-top),0,1); w=np.where(r<.62,(r/.62)**.8*6.2,np.sqrt(np.clip(1-((r-.62)/.40)**2,0,1))*6.2); lean=(b-Y)*(-.22 if run else 0)
    d=np.abs(X-cx-sway-lean); m=(Y>=top)&(Y<b)&(d<w); v=d/np.maximum(w,1); tone(o,m,1.02-v*.72-(1-r)*.34,[FIRE[0],FIRE[1],FIRE[2],FIRE[3],FIRE[4]],3,.06)
    for x,y in((cx-4,top-1+k%3),(cx+4,top+3-k%2)): dot(o,int(x),int(max(0,y)),FIRE[2])
    for x in(cx+(1 if run else -1)-1,cx+(1 if run else -1)+3): e=b-6; rect(o,x,e,x+1+(k==4),e+(2 if k!=5 else 1),H('3a1626'))
    a=((0,3),(1,1),(3,0),(1,1),(1,1),(1,1))[k]; rect(o,cx-4,b-1,cx-2,b+3-a[0],FIRE[0]); rect(o,cx+2,b-1,cx+4,b+3-a[1],FIRE[0]); return o
def helmtree(K):
    """a dead tree with a helmet on a branch (helm_tree.gd). The helmet is as fine as the traveler, one pixel is one pixel"""
    import build_ashhelm as AH; j=json.load(open(f'{AH.G}/player_ashbound/player.json')); a=AH.frame_(np.array(Image.open(f'{AH.G}/player_ashbound/player.png').convert('RGBA')),j,'idle_right',0); f=AH.F_(a,'right',False); z=AH.helm(a,'right'); o=np.zeros_like(z); m=(f.Y<f.ny-.5)&(z[...,3]>0)&(np.abs(f.X-f.hx)<15); o[m]=z[m]; red=(o[...,0].astype(int)-o[...,1]>45)&(o[...,0]<205); o[red&(f.Y>f.ny-5)]=0
    o=trim(o); Image.fromarray(o).save(f'{GAME}/assets/environment/ash/ash_helm.png'); t=trim(AK.baretree(78,2)); K.pic.add('helmtree',t,False); h=t.shape[0]; q=Scene(); q.n('HelmTree','StaticBody2D',None,script=q.e(SC,WS+'ash/helm_tree.gd'),collision_layer=1,collision_mask=0); q.n('Sprite','Sprite2D',texture=q.e(TX,K.R+'helmtree.png'),scale=X2,position=Ve(0,-h+4)); q.n('Helm','Sprite2D',texture=q.e(TX,'res://assets/environment/ash/ash_helm.png'),position=Ve(38,-h-4)); q.n('Shape','CollisionShape2D',position=Ve(0,-6),shape=q.r('RectangleShape2D',size=Ve(26,14))); q.save(f'{K.dir}/helmtree.tscn')
if __name__=='__main__':
    ash_homes.build(); p=D1.plan(); D1.furnish(p); [print('  !',t) for t in p.trouble]; K=AshKit(p,'ash'); R=K.R; PP=lambda n:f'res://{K.dir}/{n}.tscn'
    STONES=[(236,274),(270,288),(304,302),(338,314),(374,326)]; ex=np.zeros_like(p.Vw)
    for (a,b),(c,d) in zip(STONES,STONES[1:]+[(424,344)]):
        for t in np.linspace(0,1,8):
            x,y=a+(c-a)*t,b+(d-b)*t
            for j in range(TH+1):
                for i in range(TW+1): ex[j,i]|=(i*T/S-x)**2+(j*T/S-y)**2<21**2
    S_=AshScene(K,'Ashen1',level_id=J('ashen_1'),level_name=J('The Burnt Village'),music=J('music_ash'),objective=J('Talk to the old woman at the cold hearth.'),fixed_weather=J('none'))
    S_.lava(extra_open=ex|doorway(1796,140),shut=p.seam,skip={'lavagate','chest'})
    S_.boxes({'shrine2':[(0,-14,150,28),(-110,-9,40,16),(120,-9,40,16)],'gate_a':[(-60,-10,40,18),(60,-10,40,18)],'gate_b':[(-46,-10,32,18),(46,-10,32,18)],'colonnade':[(0,-10,int(p.get('colonnade').shape[1]*1.85),18)],'redbanner':[(-22,-5,12,8)],'cart':[(0,-9,64,16)],'firebowl':[(0,-9,34,16)]})
    K.prop('firebowl',[(0,-9,34,16)],'round',False,lambda q,h:q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(-2,-56)))
    g0,g1=trim(AK.lavagate()),trim(AK.tunnel()); K.thing('ashgate','AshGate',[g0,g1],WS+'village_gate.gd',(('PostWest',-88,-12,60,24),('PostEast',88,-12,60,24),('Back',0,-78,120,20),('Door',0,-12,118,24)))
    K.thing('hearth','Hearth',[hearth(k) for k in range(4)],WS+'ash/hearth.gd',(('Shape',0,-12,60,20),))
    w,h=K.sheet('littlefire',[littlefire(k) for k in range(6)]); q=Scene(); q.n('RunawayFire','CharacterBody2D',None,script=q.e(SC,WS+'ash/runaway_fire.gd'),collision_layer=0,collision_mask=1,motion_mode=1); q.n('Sprite','Sprite2D',texture=q.e(TX,R+'littlefire.png'),hframes=6,scale=X2,position=Ve(0,-h)); q.n('Shape','CollisionShape2D',position=Ve(0,-3),shape=q.r('CircleShape2D',radius='6.0')); q.save(f'{K.dir}/runaway_fire.tscn')
    S_.things(); inst,look,foe,node=S_.inst,S_.look,S_.foe,S_.node
    a=np.array(STONES+[(424,344)],float)*S; d=np.gradient(a,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]; nrm=np.stack([-d[:,1],d[:,0]],1); LW=dict(parent='LavaWalls'); S_.wall([tuple(v) for v in (a+nrm*30)[:-1]],**LW); S_.wall([tuple(v) for v in (a-nrm*30)[:-1]],**LW); S_.wall([tuple((a+nrm*30)[0]),tuple((a-nrm*30)[0]-d[0]*0)],**LW)
    helmtree(K); inst('HelmTree',PP('helmtree'),*HELMTREE); S_.mark('LavaSpot',884,516)
    inst('Gate',PP('ashgate'),1796,140); inst('Chest',W_+'chest.tscn',150,150,weapon_id=J('chain_sickle')); inst('Hearth',PP('hearth'),*HEARTH)
    for n,f,x,y in POTS: inst(n,W_+f+'.tscn',x,y)
    for n,x,y,who in FOLK: inst(n,'res://scenes/actors/npc.tscn',x,y,npc_id=J(who))
    for n,x,y,r in BURN: inst(n,PP('runaway_fire'),x,y,**S_.room(r))
    S_.s.n('Quest','Node',script=S_.s.e(SC,WS+'quest.gd'),quest_id=J('hearth'),giver='NodePath("../World/Cinder")')
    look('BoatText',160,802,'ash_boat','Look at the boat','It held. You are almost surprised. The way home is on your map.',46); look('WellText',738,762,'ash_well','Look into the well','It is not water that glows down there. Somebody still hung a clean bucket next to it, just in case.',50)
    look('ShrineText',250,112,'ash_shrine','Look at the statue','A woman of stone, hands together. Everything around her melted, broke or burned. She only got a little warmer.',58); look('ColonnadeText',1160,424,'ash_ruin','Look at the wall','Names, scratched in with a nail. All the people who went up to the factory for one day of work. The last one wrote: "Back for dinner."',60)
    dr=D1.DOORS; Hs=D1.HOUSES
    AR=ash_homes; ROOMS=('ash_table','ash_lock','ash_cinder','ash_stove','ash_stars','ash_boots')
    for i,(n,x,y) in enumerate(Hs): node(f'House{i+1}Door','house_door.gd',x+dr[n][0],y,room=S_.s.e(PS,f'res://scenes/world/houses/{ROOMS[i]}.tscn'),title=J(AR.HOMES[ROOMS[i]][1]))
    low=(590,690,910,860); mid=(660,450,870,570); road=(860,770,1330,860); ruin=(1010,430,1470,560); upw=(440,230,860,410); upe=(1390,240,1840,350); se=(1500,680,1880,800); east=(1660,530,1880,670); gate=(1700,230,1880,410)
    foe('Ball1','magma_ball',640,770,low); foe('Spear1','ember_spearman',700,796,low,230,[(700,796),(800,816),(640,770)],(-1,0)); foe('Ball2','magma_ball',800,800,low); foe('Ball3','magma_ball',860,820,low)
    foe('Spear2','ember_spearman',760,530,mid,230,[(760,530),(840,516)],(-1,0)); foe('Ball4','magma_ball',690,560,mid)
    foe('Lizard1','fire_lizard',930,826,road,260,[(930,826),(1120,830)]); foe('Lizard2','fire_lizard',1190,810,road,260,[(1190,810),(1000,826)])
    foe('Spear3','ember_spearman',1120,514,ruin,250,[(1120,514),(1240,510)],(-1,0)); foe('Ball5','magma_ball',1270,500,ruin); foe('Ash1','ashbound_warrior',1410,490,ruin,260,(),(-1,0)); foe('Ball6','magma_ball',1350,520,ruin)
    foe('Ball7','magma_ball',660,420,upw); foe('Spear4','ember_spearman',740,290,upw,240,[(740,290),(640,320)],(-1,.3)); foe('Ball8','magma_ball',482,276,upw)
    foe('Ball9','magma_ball',1540,300,upe); foe('Ball10','magma_ball',1480,300,upe); foe('Spear5','ember_spearman',1590,300,upe,250,(),(-1,0))
    foe('Lizard3','fire_lizard',1680,770,se,260,[(1680,770),(1540,776)]); foe('Ball11','magma_ball',1600,760,se)
    foe('Spear6','ember_spearman',1720,600,east,250,[(1720,600),(1760,550)],(0,1)); foe('Ball12','magma_ball',1800,630,east)
    foe('Ash2','ashbound_warrior',1770,300,gate,260,(),(0,1)); foe('Ball13','magma_ball',1760,380,gate)
    S_.end('scenes/world/ashen_1.tscn',214,816,110,HOT,False)
