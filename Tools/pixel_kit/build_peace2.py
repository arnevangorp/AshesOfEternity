"""Volcano, level 3 "Peace", place 2: the straight road and the cave of Azrael. The plan comes from design_peace2.py. Writes scenes/world/ashen_7.tscn."""
import design_peace2 as D2; from ash_level import *; from design_peace2 import *; from build_peace1 import own_ground
def more(s): reserve(s,860,960,28,34,'LilyFont')
def slab_gate(lit):
    """the last gate: a door of pale stone with the cold line in it; open there is evening behind it"""
    o=trim(AK.lavagate())
    if lit: return o
    r=o[...,:3].astype(int); m=(o[...,3]>0)&(r[...,0]-r[...,2]>70)&(r[...,0]>120); lb,n=ndi.label(m); m=lb==1+int(np.argmax(ndi.sum(m,lb,range(1,n+1)))); m=ndi.binary_fill_holes(ndi.binary_closing(m,np.ones((3,3)))); Y,X=grid(o); xs=np.where(m.any(0))[0]; cx=(xs[0]+xs[-1])/2; C5=[H(c) for c in('4d4a78','7c7eac','a6a9ce','cdd0ea')]
    o[m,:3]=C5[1]; o[m&(X<cx-6),:3]=C5[2]; o[m&~np.roll(m,1,1),:3]=C5[3]; o[m&~np.roll(m,1,0),:3]=C5[3]; o[m&~np.roll(m,-2,1),:3]=C5[0]; o[m&(np.abs(X-cx)<3.2)&(Y%60>14)&(Y>o.shape[0]*.35),:3]=H('2f8a90'); o[m&(np.abs(X-cx)<1.6)&(Y>o.shape[0]*.38),:3]=H('8ff0e4'); return o
BK=[H(c) for c in('050509','0c0c13','14141e','1e1f2d','2e3044','474b64','6d7490')]
def cloak_heap():
    """the cloak on the floor: the hood on top, the rest in folds around it"""
    o=cv(60,46); P=lambda q,c,sm=True:o.__setitem__(F.pm(60,46,q,sm),(*c,255)); P([(3,41),(10,34),(18,30),(24,24),(32,21),(40,25),(46,31),(55,36),(57,41),(50,42),(47,45),(39,42),(33,45),(26,42),(19,45),(13,42),(7,44)],BK[1]); P([(11,38),(20,32),(26,30),(25,38),(18,42)],BK[2]); P([(36,29),(44,33),(51,38),(42,40),(37,37)],BK[2]); P([(22,30),(28,23),(36,23),(41,30),(38,36),(26,36)],BK[2]); P([(26,31),(30,27),(35,27),(38,32),(35,35),(28,35)],BK[0]); m=o[...,3]>0; e=m&~np.roll(m,1,0); o[e]=(*BK[5],255); e=m&~np.roll(m,1,1); o[e]=(*BK[5],255)
    for p,q,c in(((16,34),(10,42),4),((21,33),(20,42),3),((42,32),(46,41),3),((47,35),(53,40),4),((31,37),(30,43),3)): line(o,p,q,BK[c],1)
    return o
def cloak_air():
    """and on its way down, as if somebody were still in it"""
    o=cv(60,46); P=lambda q,c,sm=True:o.__setitem__(F.pm(60,46,q,sm),(*c,255)); P([(33,12),(40,17),(43,27),(47,38),(42,37),(40,45),(35,38),(31,44),(27,37),(20,43),(19,36),(9,40),(13,33),(3,33),(14,26),(22,18),(26,12)],BK[1]); P([(24,17),(27,16),(22,35),(16,36)],BK[2]); P([(35,17),(39,20),(42,34),(37,34)],BK[2]); P([(29,17),(31,17),(32,38),(28,34)],BK[3]); P([(24,10),(26,4),(31,1),(36,4),(38,10),(36,16),(31,18),(26,16)],BK[2]); P([(28,9),(31,5),(35,9),(34,14),(31,16),(28,14)],BK[0]); m=o[...,3]>0; e=m&~np.roll(m,1,1); o[e]=(*BK[5],255); e=m&~np.roll(m,1,0); o[e]=(*BK[6],255)
    for p,q,c in(((21,22),(9,37),4),((25,20),(20,40),3),((37,20),(41,40),4)): line(o,p,q,BK[c],1)
    return o
if __name__=='__main__':
    p=D2.plan(); R=D2.caveroof(p); ring=R[...,3]>0; g=np.array([[ring[min(Hh-1,j*16),min(W-1,i*16)] for i in range(TW+1)] for j in range(TH+1)]); print('  ring',g.sum(),'of',g.size,'path left',(p.Vp&~g).sum(),p.Vp.sum()); p.Vk&=~g; p.Vp&=~g
    Ash.more=more; D1_air=D2.air; D2.air=lambda o:None; D2.furnish(p); [print('  !',t) for t in p.trouble]; K=AshKit(p,'ashstill'); PP=lambda n:f'res://{K.dir}/{n}.tscn'; own_ground(K,'ashstill')
    S_=AshScene(K,'Ashen7',level_id=J('ashen_7'),level_name=J('The Still Water'),music=J('music_ash'),objective=J(''),fixed_weather=J('none')); arch=lambda w:[(-w,-10,34,18),(w,-10,34,18)]; foot=lambda i:[(0,-10-i%5,int(DK.SIZES[i][0]*1.5),22-3*i)]
    S_.lava(extra_open=doorway(780,120),shut=g,skip={'lavagate'}); S_.boxes({**{f'boulder_{i}_{k}':foot(i) for i in range(5) for k in range(3)},'gate_a':arch(58),'gate_b':arch(46),**{f'lily_{i}':[] for i in range(4)}},no_shadow=tuple(f'lily_{i}' for i in range(4)))
    K.thing('stillgate','StillGate',[slab_gate(False),slab_gate(True)],WS+'village_gate.gd',(('PostWest',-88,-12,60,24),('PostEast',88,-12,60,24),('Back',0,-78,120,20),('Door',0,-12,118,24)))
    c=cloak_heap(); K.thing('blackcloak','BlackCloak',[c,cv(c.shape[1],c.shape[0]),cloak_air()],WS+'ash/cloak_drop.gd',(),glow=(0,-16,1.1,'Color(0.7, 0.8, 1, 0.3)'),find_id=J('black_cloak'),label=J('Pick up what he left'))
    S_.things(); inst,look,N=S_.inst,S_.look,S_.s.n; cx,cy=CAVEC; inst('Gate',PP('stillgate'),780,96); inst('LilyFont',W_+'lily_font.tscn',860,960); inst('BlackCloak',PP('blackcloak'),cx+30,cy+72); X_,Y_=G(cx,cy+44); N('Azrael','StaticBody2D',parent='World',script=S_.s.e(SC,WS+'ash/azrael_guest.gd'),collision_layer=1,collision_mask=0,position=Ve(X_,Y_)); N('Quest','Node',script=S_.s.e(SC,WS+'quest.gd'),quest_id=J('still_water'))
    for n,x,y,id_,l,t,r in (('WaterText',900,1180,'still_water','Look at the water','It is so still that there are two of you. Neither of you says anything.',56),('CaveText',620,770,'still_cave','Look at the rock','Warm outside, cold inside. And somebody has swept the entrance.',44),('StoneText',716,944,'still_mono','Look at the stone','Five of them, all along the road. All five hum the same note, very softly. As if they wait for somebody to join in.',40)): look(n,x,y,id_,l,t,r)
    K.pic.add('caveroof',R,False); N('CaveRoof','Sprite2D',texture=S_.s.e(TX,K.pic.path('caveroof')),centered='false',scale=X2,z_index=24); K.pic.add('dark',D2.light_map(p),False); N('Dark','Sprite2D',texture=S_.s.e(TX,K.pic.path('dark')),centered='false',scale=X2,z_index=25,material=S_.s.r('CanvasItemMaterial',blend_mode=3)); N('Beam','Node2D',script=S_.s.e(SC,WS+'ash/light_beam.gd'),z_index=26,position=Ve(X_,Y_),material=S_.s.r('CanvasItemMaterial',blend_mode=1))
    S_.end('scenes/world/ashen_7.tscn',780,1500,90,HOT,False)
