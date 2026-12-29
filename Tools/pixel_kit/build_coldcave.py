"""The cold cave behind the rock in the castle of the King (scenes/world/cold_cave.tscn). The picture comes from design_coldcave.py. Things you can walk behind are sprites of their own."""
import os; os.environ['PLACE']='52x36x1.9'
import design_coldcave as D; from design_coldcave import *; from level_kit import *; from place_scene import WS
DIR='assets/environment/coldcave'; os.makedirs(f'{GAME}/{DIR}',exist_ok=True)
bare=D.make('/tmp/cc_a.png',False,False); D.make('/tmp/cc_b.png',True,False); A,B=[np.array(Image.open(f'/tmp/cc_{k}.png').convert('RGB'))[::2,::2] for k in 'ab']; full=B
Image.fromarray(np.repeat(np.repeat(A,2,0),2,1)[::2,::2]).save(f'{GAME}/{DIR}/cave.png'); G2=lambda v:int(v)*2
q=Scene(); q.n('ColdCave','Node2D',None,script=q.e(SC,WS+'house_room.gd'),exit_point=Ve(1592,784),area=Ve(W*2,Hh*2),look=Ve(-1,0),y_sort_enabled='true'); q.n('Room','Sprite2D',texture=q.e(TX,f'res://{DIR}/cave.png'),centered='false',scale=X2,z_index=-10)
# the ground you can walk on: the floor without the water; two pixels air at the walls
fl=bare.floor.copy(); wet=np.zeros((Hh,W),bool); V=bare.water
for j in range(TH):
    for i in range(TW): wet[j*16:j*16+16,i*16:i*16+16]=V[j:j+2,i:i+2].any()
fl&=~wet; fl[:, :6]=False; step=4; g=fl[:Hh//step*step,:W//step*step].reshape(Hh//step,step,W//step,step).mean((1,3))<.5; near=ndi.binary_dilation(~g,np.ones((3,3)),iterations=6); g&=near; g=g.copy(); n=0; q.n('Walls','StaticBody2D',collision_layer=1,collision_mask=0)
for y in range(g.shape[0]):
    x=0
    while x<g.shape[1]:
        if g[y,x]:
            x1=x
            while x1<g.shape[1] and g[y,x1]: x1+=1
            y1=y+1
            while y1<g.shape[0] and g[y1,x:x1].all(): y1+=1
            g[y:y1,x:x1]=False; n+=1; q.n(f'W{n}','CollisionShape2D',parent='Walls',position=Ve((x+x1)*step,(y+y1)*step),shape=q.r('RectangleShape2D',size=Ve((x1-x)*step*2,(y1-y)*step*2))); x=x1
        else: x+=1
q.n('Stop','CollisionShape2D',parent='Walls',position=Ve(W*2+4,784),shape=q.r('RectangleShape2D',size=Ve(24,400)))
def thing(name,p,x,y,box):
    h,w=p.shape[:2]; X,Y=int(x-w/2),int(y-h); m=p[...,3]>0; o=np.zeros_like(p); o[...,:3]=full[Y:Y+h,X:X+w]; o[...,3]=m*255; o[~m]=0; Image.fromarray(o).save(f'{GAME}/{DIR}/{name}.png'); q.n(name.title().replace('_',''),'StaticBody2D',collision_layer=1,collision_mask=0,position=Ve(G2(x),G2(y))); N=name.title().replace('_',''); q.n('Sprite','Sprite2D',parent=N,texture=q.e(TX,f'res://{DIR}/{name}.png'),centered='false',position=Ve(G2(X)-G2(x),-h*2),scale=X2); q.n('Shape','CollisionShape2D',parent=N,position=Ve(0,-box[1]/2),shape=q.r('RectangleShape2D',size=Ve(*box)))
for i,(x,y,h,k) in enumerate(CRYSTALS): c=crystal(h,k); thing(f'crystal_{i+1}',c,x,y,(int(c.shape[1]*1.1),16))
thing('pedestal',bare.pedpic,372,316,(150,44))
ax=bare.axepic; Image.fromarray(ax).save(f'{GAME}/{DIR}/axe_in_ice.png'); q.n('Axe','Node2D',script=q.e(SC,WS+'ash/relic_axe.gd'),position=Ve(744,633)); q.n('Sprite','Sprite2D',parent='Axe',texture=q.e(TX,f'res://{DIR}/axe_in_ice.png'),centered='false',position=Ve(-52,612-633-ax.shape[0]*2),scale=X2)
q.n('Snow','Node2D',script=q.e(SC,'res://scripts/ui/petals.gd'),count=90,area=Ve(W*2,Hh*2),z_index=30,colors='PackedColorArray(0.93, 0.98, 1, 1, 0.7, 0.85, 0.95, 1, 0.55, 0.75, 0.9, 1)')
for i,(x,y,id_,l,t,r) in enumerate(((300,460,'cold_water','Look at the water','It is ice cold, and it is salt. The sea of the ogres is on the other side of the world. How did you get in here?',90),(600,430,'cold_wall','Look at the ice','Somebody wrote in the frost with a hot finger: "I come here when it gets too much. K." The letters have run.',70))): q.n(f'Look{i+1}','Node2D',script=q.e(SC,WS+'searchable.gd'),position=Ve(G2(x),G2(y)),find_id=J(id_),label=J(l),text=J(t),reach=f'{r:.1f}')
q.save('scenes/world/cold_cave.tscn'); print('walls',n)
