"""The six houses of the burnt village from the inside. Same room and door as on the first island (rooms.py), in the colours of the volcano, with what the fire left.
build_ash1.py calls build(). Writes scenes/world/houses/ash_*.tscn, scenes/props/ash_home and assets/environment/ash_home."""
from ash_kit import *; import rooms as RM, town_kit as TK, camp_kit as CPK; from level_kit import *
RW,RH,WL=RM.RW,RM.RH,RM.WL; X0,Y0,Y1=56,54,164; AH='assets/environment/ash_home'; PH='scenes/props/ash_home'; ASHC=ramp('4a3a52','6c5a70','8f7c90','b4a2b2','d6c8d0')
def ashpile(w=30,h=13,seed=1,ember=1):
    o=cv(w+4,h+3); Y,X=grid(o); r=rnd(seed); e=np.interp(np.arange(w+4),[0,w*.2,w*.45,w*.7,w+3],[0,h*.5,h,h*.62,0])+(clump(1,w+4,seed,3)[0]-.5)*3; m=Y>=h+1-e[None]; tone(o,m,.86-(Y-(h+1-e[None]))/h*.5-(X-w/2)/w*.4,ASHC,seed,.16)
    for _ in range(3*ember): x=r.randint(w//4,w*3//4); y=h-r.randint(1,4); rect(o,x,y,x+2,y+1,EMB[2 if r.rand()<.6 else 3])
    return o
def coldhearth(fire):
    """the fireplace of the house: 0 cold, with ash in it; 1 burning"""
    o=RM.hearth().copy()
    if fire: return o
    Y,X=grid(o); h,w=o.shape[:2]; m=(np.abs(o[...,:3].astype(int)-np.array(FIRE)[:,None,None]).sum(-1)<8).any(0)&(X>8)&(X<w-8)&(Y>16); o[m]=(*FLOOR[0],255); a=ashpile(24,6,3); paste(o,a,w//2-14,h-13); return o
def beam(L=74,h=22,seed=1):
    """a roof beam that came down"""
    o=cv(L+4,h+10); line(o,(4,8),(L,h+3),WOOD[0],8); line(o,(4,6),(L,h+1),WOOD[1],6); line(o,(4,4),(L,h-1),WOOD[2],2); r=rnd(seed)
    for _ in range(4): x=r.randint(10,L-8); y=int(6+(h-5)*x/L); rect(o,x,y,x+r.randint(3,6),y+1,EMB[r.randint(1,3)])
    return outline(o)
def boots(n=4):
    o=cv(n*12+4,13)
    for i in range(n): c=WOOD if i%3 else STONE; x=3+i*12; [(rect(o,x+d,1,x+d+3,9,c[2]),rect(o,x+d,1,x+d+1,9,c[3]),rect(o,x+d,8,x+d+5,11,c[1]),rect(o,x+d,8,x+d+5,9,c[3])) for d in(0,5)]
    return outline(o)
def blanketchair():
    o=cv(24,30); rect(o,3,2,21,20,WOOD[2]); rect(o,3,2,21,4,WOOD[4]); rect(o,3,16,21,22,WOOD[3]); rect(o,4,21,7,30,WOOD[1]); rect(o,17,21,20,30,WOOD[1])
    for y in range(4,24): rect(o,5,y,19,y+1,(LEAF[3],LEAF[2],FIRE[3],LEAF[2])[(y//3)%4]); (y%3==0) and rect(o,5,y,6,y+1,FIRE[4])
    [dot(o,x,24,FIRE[3]) for x in range(6,19,3)]; return outline(o)
def kettle():
    o=cv(30,34); rect(o,3,18,27,22,WOOD[3]); rect(o,3,18,27,19,WOOD[4]); [rect(o,x,22,x+3,34,WOOD[1]) for x in(4,23)]; Y,X=grid(o); m=((X-15)/9.)**2+((Y-11)/7.6)**2<1; tone(o,m,.8-(X-15)/22.-(Y-11)/20.,LEAF,2,.1); [rect(o,x,8,x+1,17,FIRE[3]) for x in(9,13,17,21)]; rect(o,12,1,19,4,STONE[2]); rect(o,12,1,19,2,STONE[4]); line(o,(23,9),(28,5),STONE[2],2); return outline(o)
def lockdoor():
    """a small door in the back wall with a bolt on this side"""
    o=cv(26,36); rect(o,0,0,26,36,WOOD[0]); rect(o,3,3,23,36,WOOD[2]); [rect(o,x,3,x+1,36,WOOD[1]) for x in(8,13,18)]; rect(o,3,3,23,4,WOOD[3]); [rect(o,3,y,23,y+3,STONE[1]) for y in(9,26)]; rect(o,2,17,24,20,STONE[2]); rect(o,2,17,24,18,STONE[4]); rect(o,16,15,20,22,STONE[3]); return o
def table5():
    """set for five: four plates with ash, one clean"""
    o=RM.table().copy(); rect(o,3,5,49,21,WOOD[3]); [rect(o,3,y,49,y+1,WOOD[2]) for y in(10,16)]
    for i,(x,y) in enumerate(((11,9),(26,8),(41,9),(16,16),(36,16))): Y,X=grid(o); m=((X-x)/4.6)**2+((Y-y)/2.7)**2<1; o[m]=(*STONE[4],255); e=m&~(((X-x)/3.2)**2+((Y-y)/1.6)**2<1); o[e]=(*LINEN[3],255); q=((X-x)/2.6)**2+((Y-y+.6)/1.4)**2<1; (i!=4) and o.__setitem__(q,(*ASHC[2],255))
    rect(o,42,14,43,19,LINEN[2]); return o
def stars(t):
    """paper stars on strings under the beams"""
    r=rnd(6)
    for x in range(X0+8,X0+RW-6,11):
        if abs(x-(X0+RW//2))<26: continue
        L=r.randint(8,30); rect(t,x,Y0-WL,x+1,Y0-WL+L,WALL[0]); y=Y0-WL+L; c=(LINEN[3],THATCH[4],FIRE[4],LILAC[3])[r.randint(4)]; d=(FIRE[1] if r.rand()<.35 else c); [rect(t,x+a,y+b,x+a+w,y+b+1,c if b<2 else d) for b,a,w in((-3,0,1),(-2,-1,3),(-1,-3,7),(0,-2,5),(1,-2,2),(1,1,2))]
def burn_floor(t,holes,seed):
    """light through the roof, scorched boards, thin cracks that still glow"""
    r=rnd(seed); Y,X=np.mgrid[0:180,0:320]; ins=(X>=X0)&(X<X0+RW)&(Y>=Y0)&(Y<Y1); n=ndi.zoom(r.rand(9,14),24,order=3)[:180,:320]*.75+ndi.zoom(r.rand(26,42),8,order=1)[:180,:320]*.25; n=(n-n.min())/(n.max()-n.min()); n=n-np.clip(1-np.hypot((X-160)/34.,(Y-Y1)/26.),0,1); by=F.bayer(180,320)*.05
    for lim,al in((.56,.22),(.66,.26),(.78,.30)): m=ins&(n+by>lim); t[m,:3]=mix(t[m,:3].astype(float),WOOD[0],al)
    for x,y,a,b in holes:
        q=((X-X0-x)/a)**2+((Y-Y0-y)/b)**2+(n-.5)*.7
        for k,al in((1.,.15),(.62,.13)): z=ins&(q<k); t[z,:3]=mix(t[z,:3].astype(float),(226,206,232),al)
        for k in range(24):
            xx=int(X0+x-a*.4+k*.5); z=slice(max(0,xx),int(xx+a*.8)); y_=Y0-WL+6+k; t[y_,z,:3]=mix(t[y_,z,:3].astype(float),(226,206,232),.10)
    for _ in range(5):
        x,y=X0+r.randint(14,RW-24),Y0+r.randint(16,RH-14)
        for k in range(r.randint(7,15)): x+=r.randint(0,3); y+=r.randint(-1,2); 
        for k in range(10): xx,yy=min(X0+RW-2,x-12+k),int(y+math.sin(k*1.3+_)*1.4); t[min(Y1-1,yy),xx,:3]=EMB[1 if k%4 else 2]
FIRE_=('hearth',104,6); TAB=[('table',104,70),('stool',66,66),('stool',142,66)]
# (colours 0-3, title, holes in the roof, things, what you can look at: (prompt, text, gift))
HOMES=dict(
 ash_table=(3,'House of Five Plates',[(150,44,34,20)],[FIRE_,('table5',104,70),*TAB[1:],('beam',150,50),('ashpile',46,30),('ashpile_b',186,84),('shelf',26,14),('crate',194,104),('barrel',12,104)],dict(table5=('Look at the table','Five plates. Four are full of ash. Somebody dusted the fifth one, and put a spoon next to it.',''),shelf=('A shelf with books','A cookbook, open at "Soup for five". Somebody crossed out the five and wrote four. Then crossed that out too.',''),crate=('Look in the crate','A healing potion, wrapped in a towel. The towel says "For guests".','health'))),
 ash_lock=(1,'House with the Bolt',[],[FIRE_,('bed',20,54),('bchair',64,40),('table',138,74),('stool',176,70),('drawers',20,92),('ashpile',186,30),('pot',196,104)],dict(bed=('Look at the bed','Neatly made. On the pillow lies a note: "Keep the bolt shut, whatever it says. It is only the wind. It is only the wind."',''),door=('Look at the small door','A heavy bolt, on this side. You listen. Something behind it breathes out, very slowly. Then it says, politely: "Is it safe yet?"',''),drawers=('Look in the drawers','A mana potion and a hammer. The hammer was for the bolt. The potion was for the nerves.','mana'))),
 ash_cinder=(0,"Mother Cinder's House",[],[FIRE_,*TAB,('bed',20,54),('bchair',58,30),('bchair',152,30),('kettle',188,68),('shelf_b',182,14),('yarn',156,98),('yarn',66,98),('drawers',22,96),('pot',196,104)],dict(bchair=('Look at the chair','A knitted blanket for the chair. The chair looks happier than most people here.',''),kettle=('Look at the kettle','It wears a small knitted coat. It is much too warm for that. Nobody had the heart to tell her.',''),yarn=('Look in the basket','Wool in every colour a fire can have.',''),shelf_b=('A shelf with jars','"First sparks." "Second sparks." "Sparks that bite." All the lids have holes in them, so they can breathe.',''),drawers=('Look in the drawers','Two things: a drawing of a boy with a basket, and a healing potion.','health'))),
 ash_stove=(2,'House of the Lost Stove',[(60,60,30,18)],[FIRE_,*TAB,('shelf_b',26,14),('drawers',188,26),('ashpile_b',40,70),('beam',160,98),('barrel',12,104),('barrel',194,58)],dict(hearth=('Look at the stove','Cold. There is a note on it: "Fire has left. If you see it, tell it dinner is at six."',''),shelf_b=('A shelf with books','"How to Talk to a Fire", volume one. The page about listening has a lot of notes in it.',''),drawers=('Look in the drawers','Matches. Four hundred boxes, all empty. And one mana potion.','mana'))),
 ash_stars=(0,'House of Paper Stars',[(150,60,30,18)],[FIRE_,('table',104,70),('stool',66,66),('bed_s',20,46),('bed_s',188,46),('ashpile',150,98),('crate',20,104),('pot',196,104)],dict(table=('Look at the table','Scissors, paper, and a star that is only half cut out. Next to it, in big letters: "WHEN THERE ARE A THOUSAND WE GET A WISH". On the back somebody counted. 998.',''),bed_s=('Look at the bed','Two small beds, pushed as close together as they would go.',''),crate=('Look in the crate','Old paper, some string, and a healing potion with a star on it.','health'))),
 ash_boots=(3,'House of the Boots',[(60,34,28,16)],[FIRE_,('boots',44,40),('boots',44,58),('boots',44,76),('boots',164,40),('boots',164,58),('boots',164,76),('boots',44,94),('bench',104,60),('shelf',26,14),('crate',194,104),('ashpile_b',150,98)],dict(boots=('Look at the boots','Thirty pairs, all neatly in a row. The factory gives you new ones. Every pair has a name in it, in the handwriting of a mother.',''),bench=('Look at the desk','A list of names and a stamp: "IN". The stamp for "OUT" is still in its wrapping.',''),crate=('Look in the crate','A single shoe, a healing potion, and a letter you decide not to read.','health'))))
def build(extra={},lit=True,paint={}):
    """extra = {name: (picture, solid part)}: furniture of another island; lit = the hearth of Mother Cinder's people; paint = {home: something that draws on the room}"""
    PICS=Pictures(AH,()); IM=dict(table=RM.table(),table5=table5(),stool=RM.stool(),bed=RM.bed(CLOTH),shelf=RM.shelf(1),shelf_b=RM.shelf(4),drawers=RM.drawers(),pot=RM.pot(),crate=crate(16),barrel=barrel(),yarn=TK.INSIDE['yarn'](),bench=TK.INSIDE['desk'](),beam=beam(),ashpile=ashpile(),ashpile_b=ashpile(44,16,5),boots=boots(),bchair=blanketchair(),kettle=kettle())
    b=IM['bed']; IM['bed_s']=np.concatenate([b[:20],b[30:]],0)
    SPEC=dict(table=(.96,18,2),table5=(.96,18,2),stool=(.9,6,1),bed=(.96,40,1),bed_s=(.96,30,1),shelf=(.98,12,0),shelf_b=(.98,12,0),drawers=(.98,14,0),pot=(.8,8,1),crate=(.9,8,1),barrel=(.9,8,1),yarn=(.9,8,1),bench=(.98,12,1),beam=(.8,8,2),boots=(.96,5,1),bchair=(.86,10,1),kettle=(.9,10,0))
    for n,(o,q) in extra.items(): IM[n]=o; SPEC[n]=q
    for n,o in IM.items():
        PICS.add(n,o); 
        if n.startswith('ashpile'): s=Scene(); h=PICS.get(n).shape[0]; s.n(n.title().replace('_',''),'Node2D',None); s.n('Sprite','Sprite2D',texture=s.e(TX,PICS.path(n)),position=Ve(0,-h),scale=X2); s.save(f'{PH}/{n}.tscn'); continue
        w=PICS.get(n).shape[1]; q=SPEC[n]; solid_prop(PICS,n,PH,[(0,-(q[2]+q[1]/2)*2,w*2*q[0],q[1]*2)],'soft')
    h0,h1=coldhearth(0),coldhearth(1); H_,W_=h0.shape[:2]; sh=np.concatenate([h0,h1],1); PICS.add('hearth',sh,False); s=Scene(); s.n('Hearth','StaticBody2D',None,script=s.e(SC,'res://scripts/world/ash/house_hearth.gd' if lit else 'res://scripts/world/prop.gd'),collision_layer=1,collision_mask=0); s.n('Sprite','Sprite2D',texture=s.e(TX,PICS.path('hearth')),hframes=2,position=Ve(0,-H_),scale=X2); s.n('Shape','CollisionShape2D',position=Ve(0,-14),shape=s.r('RectangleShape2D',size=Ve(W_*2*.98,28))); s.save(f'{PH}/hearth.tscn')
    for home,(k,title,holes,things,finds) in HOMES.items():
        t,_,_=RM.room(k,False); burn_floor(t,holes,len(home)*7+k) if home!='ash_cinder' else None
        if home=='ash_stars': stars(t)
        if home in paint: paint[home](t)
        if home=='ash_lock': paste(t,lockdoor(),X0+168,Y0-36)
        pic=f'room_{home}'; PICS.add(pic,np.dstack([t[...,:3],np.full(t.shape[:2],255,np.uint8)]),False); s=Scene(); s.n('House','Node2D',None,script=s.e(SC,'res://scripts/world/house_room.gd'),exit_point=Ve(320,Y1*2-26)); s.n('Room','Sprite2D',texture=s.e(TX,PICS.path(pic)),centered='false',scale=X2,z_index=-10)
        s.n('Walls','StaticBody2D',collision_layer=1,collision_mask=0); a,b=X0*2,(X0+RW)*2; c=Y0*2; d=Y1*2
        for i,(x0,y0_,x1,y1) in enumerate(((a-60,c-140,b+60,c+2),(a-60,c-100,a+4,d+60),(b-4,c-100,b+60,d+60),(a-60,d-2,320-28,d+60),(320+28,d-2,b+60,d+60),(280,d+22,360,d+60))): s.n(f'Wall{i+1}','CollisionShape2D',parent='Walls',position=Ve((x0+x1)/2,(y0_+y1)/2),shape=s.r('RectangleShape2D',size=Ve(x1-x0,y1-y0_)))
        seen={}; done=set()
        def note(k_,x,y,name): done.add(name); f=finds[name]; s.n(k_+'Look','Node2D',script=s.e(SC,'res://scripts/world/searchable.gd'),position=Ve(x,y),find_id=J(f'{home}_{name}'),label=J(f[0]),text=J(f[1]),gift=J(f[2]),reach=f'{52 if name.startswith("bed") else 38}.0')
        for name,x,y in things:
            seen[name]=seen.get(name,0)+1; k_=name.title().replace('_','')+(f'_{seen[name]}' if seen[name]>1 else ''); s.n(k_,parent='.',inst=s.e(PS,f'res://{PH}/{name}.tscn'),position=Ve((X0+x)*2,(Y0+y)*2))
            if name in finds and name not in done: note(k_,(X0+x)*2,(Y0+y)*2+(-20 if name.startswith('bed') else 4),name)
        if 'door' in finds: note('Door',(X0+181)*2,Y0*2+8,'door')
        assert done==set(finds),(home,set(finds)-done); s.nodes[0]=s.nodes[0].rstrip('\n')+'\ny_sort_enabled = true\n'; s.save(f'scenes/world/houses/{home}.tscn')
    print('homes',len(HOMES),'pictures',len(PICS.own))
if __name__=='__main__': build()
