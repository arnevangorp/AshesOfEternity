"""The Garden That Stayed (quest The House of the Old Death): design_stay.py turned into a level. Overwrites scenes/world/garden.tscn, scenes/props/stay and assets/environment/stay.
What happens there: scripts/world/quests/house_quest.gd and shadow_fight.gd."""
from place_scene import *; import place_scene as PSC; from design_stay import *; import design_stay as DS
PSC.ORDER=(*PSC.ORDER,)
p=plan(); K=Kit(p,'stay',greystone2(atlas_of('path')))
big=np.repeat(np.repeat(atlas_of('land'),2,0),2,1); Image.fromarray(big).save(f'{GAME}/{K.pic.dir}/terrain_land.png'); f=f'{GAME}/{K.pic.dir}/stay_tiles.tres'; t=open(f).read().replace('res://'+RUINS+'/terrain_land.png',K.R+'terrain_land.png'); open(f,'w').write(t)
wd=K.wd; prop=K.prop
prop('house',[(-10,-30,400,56)],'',False); prop('rosearch',[(-52,-10,34,18),(52,-10,34,18)],'round',True); prop('vinecave',[(-52,-22,64,40),(52,-22,64,40),(0,-44,80,16)],''); prop('bench2',[(0,-10,84,14)],'soft'); prop('well',[(0,-14,70,30)],'round')
for n in('blossom_a','blossom_b','wist'): prop(n,[(0,-8,26,16)],'round',True)
S_=LevelScene(K,'Garden',fixed_weather=J('none'),level_id=J('garden'),level_name=J('The Garden That Stayed'),music=J('music_garden'),objective=J(''))
S_.ground(); S_.fill(skip={'swing'}); inst,look,node,mark=S_.inst,S_.look,S_.node,S_.mark
K.pic.add('swing',p.get('swing'),False); X,Y=G(398,470); S_.s.n('Swing','Sprite2D',parent='World',texture=S_.s.e(TX,K.pic.path('swing')),position=Ve(X,Y),offset=Ve(0,-K.pic.get('swing').shape[0]/2),scale=X2)
S_.s.n('Lights','Node2D',z_index=2); M=S_.s.r('CanvasItemMaterial',blend_mode=1)
for i,(x,y,r,c,a) in enumerate(((626,520,260,(255,232,180),.16),(1010,470,120,(255,255,240),.26),(960,340,130,(170,220,255),.20),(300,140,300,(255,220,150),.12),(120,300,260,(255,220,150),.10))): X,Y=G(x,y); q=r*2.4/96; S_.s.n(f'Light{i+1}','Sprite2D',parent='Lights',material=M,texture=S_.s.e(TX,'res://assets/effects/fx_glow.png'),position=Ve(X,Y),scale=Ve(round(q,2),round(q,2)),modulate=f'Color({c[0]/255:.3f}, {c[1]/255:.3f}, {c[2]/255:.3f}, {a:.3f})')
S_.s.n('Night','CanvasModulate',color='Color(1, 1, 1, 1)')
mark('CaveSpot',152,892); mark('DoorSpot',621,424); mark('BossStart',560,640); mark('BenchSpot',500,456); mark('WandererSpot',478,462); mark('OrlaSpot',704,476); mark('WellSpot',430,572)
look('SwingText',398,486,'gs_swing','Look at the swing','The ropes are new. The board is worn thin in the middle. Somebody kept hanging it up again, long after there was nobody left to sit on it.',42)
look('WellText',430,580,'gs_well','Look into the well','The water is clear all the way down. Somebody drops a stone in it, in your head, and you never hear it land.',46)
look('TombText',1010,512,'gs_tomb','Read the stone','"Here lies nobody yet." He made it himself, and he left room for a name.',46)
look('BedText',720,540,'gs_bed','Look at the flowers','A thousand years, and not one of them has lost a leaf. They look a little tired of it.',44)
S_.end('scenes/world/garden.tscn',152,892,90,'0.98, 0.78, 0.86, 1, 1, 0.94, 0.9, 1, 0.80, 0.72, 0.96, 1',False)
