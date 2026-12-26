"""Level 1, place 3, The Warden's Keep: ogre fortress with a courtyard, cells, a torture chamber and the arena of the first boss.
Layout after ConceptArt/level_3_keep.png (positions are pixels of that picture, S turns them into game pixels); all art is drawn by the kit.
Running this overwrites scenes/world/level_3.tscn, scenes/props/keep and assets/environment/keep. Run build_village.py and build_ruins.py first if their pictures are missing."""
import warnings; warnings.filterwarnings('ignore')
from level_kit import *; import terrain as TR; import keep_kit as KK; from keep_kit import BL
S=1.9; TW,TH=99,56; PX,PY=TW*T,TH*T; q=rnd(41); SN=S/2; G=lambda x,y:(int(round(x*S/2))*2,int(round(y*S/2))*2)
RUINS='assets/environment/ruins'; PIC=Pictures('assets/environment/keep',(RUINS,)); PRO='scenes/props/keep'
def smooth(p,n=10):
    r=[p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(r)-2):
        a,b,c,d=[np.array(v,float) for v in r[i-1:i+3]]
        for k in range(n): t=k/n; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(np.array(p[-1],float)); return np.array(o)
new=lambda:np.zeros((960,1700),np.uint8)
def stroke(m,p,w): cv2.polylines(m,[smooth(p).round().astype(np.int32)],False,1,int(w))
def poly(m,p,v=1): cv2.fillPoly(m,[np.array(p,np.int32)],v)
def ell(m,x,y,a,b): cv2.ellipse(m,(x,y),(a,b),0,0,360,1,-1)
# ------------------------------------------------------------------ the plan, in reference pixels
AX,AY,AR,AQ=985,292,330,172
START=[(60,925),(140,900),(215,850),(290,806),(312,756),(318,700),(345,646),(400,606),(470,606)]
CHEST=[(345,646),(300,590),(262,520),(282,454),(360,420),(450,394),(486,362),(430,318),(384,286),(366,236),(330,190),(338,140),(326,104)]
OUT=[(1290,232),(1340,216),(1390,208),(1470,208),(1522,196),(1554,172),(1560,128)]
YARD2=[(820,610),(900,590),(960,574),(1030,592),(1080,630)]
path=new(); stroke(path,START,46); stroke(path,CHEST,36); stroke(path,OUT[1:],42); stroke(path,YARD2,46); ell(path,326,106,54,26); ell(path,430,770,54,22); ell(path,170,880,66,28); ell(path,940,566,52,18)
op=new(); stroke(op,START,104); stroke(op,CHEST,92); stroke(op,YARD2,96); stroke(op,OUT[:3],52); poly(op,[(1334,178),(1394,178),(1394,238),(1334,238)]); poly(op,[(1466,150),(1644,150),(1650,196),(1610,226),(1540,238),(1466,240)]); poly(op,[(1532,108),(1592,108),(1592,160),(1532,160)]); poly(op,[(30,870),(130,800),(230,740),(300,690),(380,690),(470,730),(470,800),(380,830),(300,860),(200,930),(30,945)]); ell(op,326,120,96,48); ell(op,280,470,96,66); ell(op,440,372,84,46); poly(op,[(850,548),(1060,548),(1060,640),(850,640)])
# raised stone floors: name, outline, height of the wall below them in tiles, can you walk there
ring=new(); cv2.ellipse(ring,(AX,AY),(AR+14,AQ+10),0,0,360,1,-1); yard=new(); poly(yard,[(470,544),(850,544),(850,742),(470,742)])
chamber=new(); poly(chamber,[(950,604),(1046,604),(1046,596),(1500,596),(1500,700),(1410,700),(1410,668),(950,668)]); steps=new(); poly(steps,[(1410,690),(1500,690),(1500,822),(1410,822)]); walk_=new(); poly(walk_,[(930,768),(1500,768),(1500,826),(930,826)])
back=new(); poly(back,[(1046,478),(1510,478),(1510,500),(1046,500)])
FL=[('ring',ring,4),('yard',yard,4),('chamber',chamber,6),('walk',walk_|steps,3),('back',back,6)]
sea=new(); poly(sea,[(-20,70),(52,96),(110,140),(146,200),(132,262),(96,330),(70,400),(36,470),(-20,492)])
river=new(); stroke(river,[(1432,160),(1432,240),(1440,300),(1462,356),(1500,410),(1530,470),(1500,520),(1560,560),(1700,580)],74); poly(river,[(1392,164),(1472,164),(1472,262),(1500,300),(1490,350),(1410,340),(1392,262)])
at=lambda m:np.array([[m[min(959,int(j*T/S)),min(1699,int(i*T/S))] for i in range(TW+1)] for j in range(TH+1)],bool)
floors=[(n,at(m),k) for n,m,k in FL]; Vs=np.zeros((TH+1,TW+1),bool); K=6; depth=np.zeros((TH+1,TW+1),int)
for n,m,k in floors: Vs|=m
for n,m,h in floors:
    for k in range(1,h+1):
        z=np.zeros_like(m); z[k:]=m[:-k]; f=z&~Vs; depth[f&((depth==0)|(depth>k))]=k
face=depth>0; row=np.zeros((TH,TW),int)
for j in range(TH):
    for i in range(TW): d=[depth[b,a] for a in(i,i+1) for b in(j,j+1) if face[b,a]]; row[j,i]=min(max(min(d)-1,0),K-1) if d else 0
bridge=new(); poly(bridge,[(1376,188),(1490,188),(1490,228),(1376,228)]); Vb=at(bridge)
Vw=(at(sea)|at(river))&~Vs&~face; walls_only=at(back); stairs_at=(940,502); Vst=at((lambda m:(poly(m,[(898,430),(982,430),(982,560),(898,560)]),m)[1])(new()))
Vo=(at(op)&~face&~Vw)|(Vs&~walls_only)|Vst|Vb; 
# the edges of the raised floors are parapets, not floor: one tile in, except where a way leads on
inner=ndi.binary_erosion(floors[0][1],np.ones((3,3)))|Vst|at(op)&~face&~Vs; Vo&=~floors[0][1]|inner|at((lambda m:(poly(m,[(1270,196),(1370,196),(1370,250),(1270,250)]),m)[1])(new()))
Vo[:,0]=False; Vo[0]=False; Vp=at(path)&Vo&~Vs|(at(path)&(np.arange(TW+1)<3)[None]); k8=np.array([[1,1,1],[1,0,1],[1,1,1]])
nl,lb=cv2.connectedComponents(Vo.astype(np.uint8),connectivity=4); main=lb[int(880*S/T),int(150*S/T)]; print('islands of open ground',nl-1,[int((lb==i).sum()) for i in range(1,nl)],'main',main)
# the grass at the way out lies high above the water: rock below its edge
lawn=new(); poly(lawn,[(1334,150),(1394,150),(1394,240),(1334,240)]); poly(lawn,[(1466,120),(1690,120),(1690,205),(1650,214),(1610,232),(1540,244),(1466,244)]); Vl=at(lawn)&~Vs&~face&~Vw; d2=np.zeros((TH+1,TW+1),int)
for k in(1,2,3): z=np.zeros_like(Vl); z[k:]=Vl[:-k]; d2[z&~Vl&~Vs&~face&~Vw&(d2==0)]=k
rockf=d2>0; row2=np.zeros((TH,TW),int)
for j in range(TH):
    for i in range(TW): d=[d2[b,a] for a in(i,i+1) for b in(j,j+1) if rockf[b,a]]; row2[j,i]=max(min(d)-1,0) if d else 0
Vfor=~Vo&~Vs&~face&~Vw&~rockf&~Vl
W,Hh=PX//2,PY//2; full=lambda v:cv2.resize(v.astype(np.float32),None,fx=16,fy=16,interpolation=cv2.INTER_LINEAR)[8:8+Hh,8:8+W]>.5
walk,pathf,stone,facef,wet=full(Vo),full(Vp),full(Vs),full(face),full(Vw); rocky=full(rockf); grassy=walk&~pathf&~stone&~facef&~wet&~rocky
# ------------------------------------------------------------------ pictures
D=f'{GAME}/{PIC.dir}'; put_=TR.put
def s_floor(t,e,fy,n): lo=fy<-.15; put_(t,(e>.5)&(e<.60),BL[4]); put_(t,(e>.5)&(e<.56),BL[5]); put_(t,(e>.60)&(e<.66),BL[2]); put_(t,(e>.5)&(e<.60)&(fy>.15),BL[2]); put_(t,(e>.42)&(e<=.5)&(fy>.15),BL[1])
def rows_atlas(tex,rows,rough,seed):
    n=(TR.pn(8,seed)-.5)*rough; A_=np.zeros((rows*16*4,TR.SZ*4,4),np.uint8)
    for c in range(1,16):
        f,fy=TR.case(c)
        for v in range(rows):
            for u in range(8): s=np.s_[v*16:v*16+16,u*16:u*16+16]; e=f+(n[s] if c<15 else 0); A_[c//4*rows*16+v*16:c//4*rows*16+v*16+16,c%4*TR.SZ+u*16:c%4*TR.SZ+u*16+16]=np.dstack([tex[s],np.where(e>.5,255,0).astype(np.uint8)])
    return np.repeat(np.repeat(A_,2,0),2,1)
Image.fromarray(TR.atlas(KK.paving(),.05,61,s_floor)).save(f'{D}/terrain_floor.png'); Image.fromarray(rows_atlas(KK.wallface(K),K,.03,71)).save(f'{D}/terrain_wall.png')
R='res://'+PIC.dir+'/'; VA='res://'+VILLAGE+'/'
tileset(f'{PIC.dir}/keep_tiles.tres',[('floor',R+'terrain_floor.png',8,8,False),('path',VA+'terrain_path.png',8,8,False),('woods',VA+'terrain_woods.png',8,8,True),('wall',R+'terrain_wall.png',8,K,False),('water',VA+'terrain_water.png',8,8,False),('grass','res://'+RUINS+'/terrain_land.png',8,8,False),('rock','res://'+RUINS+'/terrain_cliff.png',8,6,False)])
for n,f in KK.ALL.items(): PIC.add(n,f())
def sheet(n,fr): h=max(x.shape[0] for x in fr); w=max(x.shape[1] for x in fr); w+=w%2; o=np.zeros((h,w*len(fr),4),np.uint8); [paste(o,x,i*w+(w-x.shape[1])//2,h-x.shape[0]) for i,x in enumerate(fr)]; PIC.add(n,o,False); return w,h
SZ_={n:sheet(n,f()) for n,f in KK.SHEETS.items()}; PIC.add('cell_back',KK.cell_back()); PIC.add('stairs_keep',KK.stairs(),False); PIC.add('bridge_deck_k',KK.bridge_deck(),False); PIC.add('bridge_back',KK.bridge_side(112,False),False); PIC.add('bridge_front',KK.bridge_side(),False); PIC.add('arena_floor',KK.arena(int(AR*2*SN),int(AQ*2*SN)),False)
fx=f'{GAME}/assets/effects'; Image.fromarray(np.concatenate([KK.vines(k) for k in range(5)],1)).save(f'{fx}/fx_vine.png'); Image.fromarray(KK.crack()).save(f'{fx}/fx_vine_crack.png'); Image.fromarray(KK.vineicon()).save(f'{fx}/vine_icon.png')
def grille(k):
    """bars that rise out of the ground, k = 0 up .. 4 gone"""
    o=cv(64,44); h=[40,30,19,8,0][k]; [ (rect(o,x,44-h,x+3,44,KK.IRN[2]),rect(o,x,44-h,x+1,44,KK.IRN[3]),h and (rect(o,x+1,42-h,x+2,44-h,KK.IRN[3]))) for x in range(2,62,7)]
    for y in(10,26): 44-h+y<42 and h and (rect(o,1,44-h+y,63,46-h+y,KK.IRN[1]),rect(o,1,44-h+y,63,45-h+y,KK.IRN[2]))
    [rect(o,x,43,x+3,44,H('2b2347')) for x in range(2,62,7)]; return o
Image.fromarray(np.concatenate([grille(k) for k in range(5)],1)).save(f'{D}/grille.png')
def grille_side(k):
    """the same bars seen from the side: one behind the other"""
    o=cv(10,98); h=[40,30,19,8,0][k]
    for y in range(44,99,9): h and (rect(o,3,y-h,7,y,KK.IRN[1]),rect(o,3,y-h,5,y,KK.IRN[3]),rect(o,4,y-h-2,6,y-h,KK.IRN[3])); rect(o,2,y-1,8,y,H('2b2347'))
    return o
Image.fromarray(np.concatenate([grille_side(k) for k in range(5)],1)).save(f'{D}/grille_side.png')
bx=lambda n,f=.92,d=16,l=1:[(0,-(l+d/2)*2,PIC.get(n).shape[1]*2*f,d*2)]
for n,d,f,sh,fa in(('stub_a',9,.9,'',0),('stub_b',9,.9,'',0),('stub_c',9,.9,'',0),('battlement',8,.96,'',0),('battlement_b',8,.96,'',0),('battlement_s',8,.96,'',0),('tower_a',22,.9,'house',1),('tower_b',20,.9,'house',1),('tower_c',24,.9,'house',1),('flag',4,.2,'',0),('chained_a',13,.6,'round',1),('chained_b',9,.5,'round',0),('crane',7,.4,'round',0),('gallows',4,.95,'',0),('rack',9,.94,'round',0),('hall',16,.96,'',0),('hall_b',16,.96,'',0),('curtain',10,1,'',0),('bridge_rail_k',3,1,'',0)): solid_prop(PIC,n,PRO,bx(n,f,d),sh,bool(fa))
# ------------------------------------------------------------------ small scenes of this place
def small(name,script,layer=1): s=Scene(); s.n(name,'StaticBody2D',None,script=s.e(SC,script),collision_layer=layer,collision_mask=0); return s
def burning(name,sheet_,dy,solid):
    w,h=SZ_[sheet_]; s=Scene(); s.n(name,'StaticBody2D' if solid else 'Node2D',None,**(dict(script=s.e(SC,'res://scripts/world/prop.gd'),collision_layer=1,collision_mask=0,shadow=J('round')) if solid else {})); s.n('Sprite','Sprite2D',texture=s.e(TX,f'{R}{sheet_}.png'),hframes=4,scale=X2,position=Ve(0,-h),script=s.e(SC,'res://scripts/world/mill_sails.gd'),speed='7.0')
    if solid: s.n('Shape','CollisionShape2D',position=Ve(0,-12),shape=s.r('RectangleShape2D',size=Ve(34,20)))
    s.n('Fire','Node2D',script=s.e(SC,'res://scripts/world/fire_glow.gd'),position=Ve(0,dy)); s.save(f'{PRO}/{sheet_}.tscn')
burning('Torch','torch',-78,True); burning('WallTorch','walltorch',-48,False)
w,h=SZ_['exitgate']; s=small('ExitGate','res://scripts/world/village_gate.gd'); s.n('Sprite','Sprite2D',texture=s.e(TX,R+'exitgate.png'),hframes=2,scale=X2,position=Ve(0,-h)); [s.n(n,'CollisionShape2D',position=Ve(x,-12),shape=s.r('RectangleShape2D',size=Ve(60,24))) for n,x in(('PostWest',-82),('PostEast',82))]; s.n('Door','CollisionShape2D',position=Ve(0,-12),shape=s.r('RectangleShape2D',size=Ve(104,24))); s.save(f'{PRO}/exitgate.tscn')
s=small('Grille','res://scripts/world/grille.gd'); s.n('Sprite','Sprite2D',texture=s.e(TX,R+'grille.png'),hframes=5,scale=X2,position=Ve(0,-44)); s.n('Shape','CollisionShape2D',position=Ve(0,-10),shape=s.r('RectangleShape2D',size=Ve(136,24))); s.save(f'{PRO}/grille.tscn')
s=small('Cell','res://scripts/actors/cell_prisoner.gd'); s.n('Back','Sprite2D',texture=s.e(TX,R+'cell_back.png'),scale=X2,position=Ve(0,-PIC.get('cell_back').shape[0])); s.n('Shape','CollisionShape2D',position=Ve(0,-6),shape=s.r('RectangleShape2D',size=Ve(100,10))); s.n('Visual','AnimatedSprite2D',script=s.e(SC,'res://scripts/actors/actor_visual.gd'),position=Ve(-4,-10)); s.n('Bars','Sprite2D',texture=s.e(TX,R+'cell_bars.png'),hframes=2,scale=X2,position=Ve(0,-SZ_['cell_bars'][1])); s.save(f'{PRO}/cell.tscn')
s=small('GrilleSide','res://scripts/world/grille.gd'); s.n('Sprite','Sprite2D',texture=s.e(TX,R+'grille_side.png'),hframes=5,scale=X2,position=Ve(0,-98)); s.n('Shape','CollisionShape2D',position=Ve(0,-62),shape=s.r('RectangleShape2D',size=Ve(20,150))); s.save(f'{PRO}/grille_side.tscn')
# ------------------------------------------------------------------ the level
s=Scene(); N=s.n; N('Level3','Node2D',None,script=s.e(SC,'res://scripts/world/level.gd'),level_id=J('level_3'),level_name=J("The Warden's Keep"),level_size=f'Vector2i({PX}, {PY})',music=J('music_keep'),objective=J('Find a way in.'))
TSR=s.e('TileSet',R+'keep_tiles.tres'); N('Ground','Node2D',z_index=-20)
def layer(name,data,**k): N(name,'TileMapLayer',parent='Ground',tile_set=TSR,tile_map_data=data,collision_enabled='false',**k)
allv=np.ones_like(Vo); layer('Grass',terrain_cells(allv,5)); layer('Woods',terrain_cells(Vfor,2)); layer('Water',terrain_cells(Vw,4),material=s.r('ShaderMaterial',shader=s.e('Shader','res://shaders/river.gdshader'))); layer('Rock',terrain_cells(rockf|(Vl&ndi.binary_dilation(rockf,k8.astype(bool))),6,8,6,row2)); layer('Lawn',terrain_cells(Vl,5)); layer('Path',terrain_cells(Vp&~Vw,1)); layer('Wall',terrain_cells(face|(Vs&ndi.binary_dilation(face,k8.astype(bool))),3,8,K,row)); layer('Floor',terrain_cells(Vs,0))
N('Edge','TileMapLayer',parent='Ground',tile_set=TSR,tile_map_data=terrain_cells(~Vo,2),self_modulate='Color(1, 1, 1, 0)')
N('Decals','Node2D',z_index=-10); N('Walls','StaticBody2D',collision_layer=1,collision_mask=0); N('World','Node2D',y_sort_enabled='true'); cnt={}; occ=[]
def nm(n): b=n.title().replace('_',''); cnt[b]=cnt.get(b,0)+1; return b+(f'_{cnt[b]}' if cnt[b]>1 else '')
def folder(n):
    if n in KK.ALL or n in('torch','walltorch','exitgate','grille','cell'): return PRO
    return 'scenes/props/ruins' if os.path.exists(f'{GAME}/scenes/props/ruins/{n}.tscn') else 'scenes/props/village'
def put(n,x,y,flip=0,name=None,**k):
    X,Y=G(x,y); h,w=(PIC.get(n).shape[:2] if n not in SZ_ else SZ_[n][::-1]) if n not in('grille','cell') else (66,56); occ.append((X/2,Y/2,w,h)); N(name or nm(n),parent='World',inst=s.e(PS,f'res://{folder(n)}/{n}.tscn'),position=Ve(X,Y),**(dict(flip='true') if flip else {}),**k); return X,Y
def flat(n,x,y,flip=0,parent='Decals',**k): X,Y=G(x,y); N(nm(n),'Sprite2D',parent=parent,texture=s.e(TX,PIC.path(n)),position=Ve(X,Y),scale=X2,**(dict(flip_h='true') if flip else {}),**k)
def hang(n,x,y,**k):
    """on a wall: foot at y, sorted with the wall itself"""
    X,Y=G(x,y); h=PIC.get(n).shape[0]; N(nm(n),'Sprite2D',parent='World',texture=s.e(TX,PIC.path(n)),position=Ve(X,Y),offset=Ve(0,-h/2),scale=X2,**k)
def wtorch(x,y): X,Y=G(x,y); N(nm('walltorch'),parent='World',inst=s.e(PS,f'res://{PRO}/walltorch.tscn'),position=Ve(X,Y))
for i,(x,y,w,h) in enumerate(((-8,PY/2,16,PY),(PX+8,PY/2,16,PY),(PX/2,-8,PX,16),(PX/2,PY+8,PX,16))): N(f'Edge{i+1}','CollisionShape2D',parent='Walls',position=Ve(x,y),shape=s.r('RectangleShape2D',size=Ve(w,h)))
flat('arena_floor',AX,AY); X,Y=G(940,502); N('GreatStairs','Sprite2D',parent='Decals',texture=s.e(TX,R+'stairs_keep.png'),position=Ve(X,Y-6),scale=X2); flat('stairs_keep',1455,744); flat('bridge_deck_k',1432,214)
# the back of the arena: dark castle, towers, arches
for n,x,y in(('hall',808,140),('hall',966,130),('hall',1124,130),('hall',1280,140),('tower_c',690,158),('tower_a',622,206),('tower_b',566,256),('tower_a',1346,154),('tower_b',1652,150),('curtain',1492,138)): put(n,x,y)
for n,x,y,f in(('arch_small',862,164,0),('pillar_a',1030,146,0),('arch_big',1158,158,0),('chained_a',774,196,0),('chained_a',668,276,0),('chained_b',706,358,0),('chained_b',806,424,0),('pillar_c',1290,196,0),('chained_a',1296,376,1),('chained_b',1178,420,1),('chained_b',1240,398,1),('blocks_a',1100,432,0)): put(n,x,y,f)
for x,y in((728,214),(926,150),(1196,152),(1262,268),(752,404),(866,446),(1036,446),(1232,410)): put('torch',x,y)
# parapet around the ring, open at the stairs and at the bridge
for k,a in enumerate(np.arange(-6,187,5.6)):
    x=AX+(AR+6)*math.cos(math.radians(a)); y=AY+(AQ+10)*math.sin(math.radians(a))
    if 884<x<996 and y>AY: continue
    put(('stub_a','stub_b','stub_c')[k%3],x,y)
for x in(886,994): put('torch',x,470)
put('grille',940,470,0,'StairGrille'); X,Y=G(1330,252); N('BridgeGrille',parent='World',inst=s.e(PS,f'res://{PRO}/grille_side.tscn'),position=Ve(X,Y))
for x,y in((560,468),(838,520),(1066,520)): hang('flag',x,y+30)
# courtyard
X,Y=G(740,556); w,h=SZ_['portcullis']; N('Portcullis','Sprite2D',parent='World',texture=s.e(TX,R+'portcullis.png'),hframes=2,scale=X2,position=Ve(X,Y),offset=Ve(0,-h/2))
for x,y in((664,572),(816,572)): put('torch',x,y)
for x in(500,567,634,701,768,835): put('battlement' if x%2 else 'battlement_b',x,746)
for y in(588,): put('stub_b',846,y)
for y in(652,676,700,722): put('stub_a',846,y); put('stub_b',474,y)
hang('flag',612,798); hang('flag',760,798)
for n,x,y in(('crane',520,612),('tent',588,604),('crate',478,634),('barrel',498,640),('crate',640,602),('crate',512,722),('barrel',540,726),('crate',824,646),('log',700,716)): put(n,x,y)
put('campfire',756,700); put('tower_b',420,560); put('palisade_b',900,664) if 0 else None
# torture chamber, cells, walk in front of them
for x in(1072,1139,1206,1273,1340,1407,1474): put('battlement' if x%2 else 'battlement_b',x,486)
put('gallows',1280,606); put('rack',1290,640); put('rack',1130,626); put('barrel',1440,622); put('crate',1100,612); put('barrel',1406,612); put('crate',1386,616); put('chained_b',1062,618)
for x in(1140,1200,1352,1424): wtorch(x,586)
[hang('flag',x,596) for x in(1096,1470)]
for x in(968,1002,1060,1124,1188,1252,1316,1380): put('battlement_s',x,672) if x not in(0,) else None
CELLS=((1000,'Cell1','npc_smith_girl'),(1108,'Cell2','npc_boatman'),(1216,'Cell3','npc_weaver')); 
for x,n,npc in CELLS: put('cell',x,776,0,n,npc_id=J(npc))
X,Y=G(1324,776); N('EmptyCell','Sprite2D',parent='World',texture=s.e(TX,R+'cell_back.png'),scale=X2,position=Ve(X,Y-4),offset=Ve(0,-PIC.get('cell_back').shape[0]/2)); N('EmptyBars','Sprite2D',parent='World',texture=s.e(TX,R+'cell_bars.png'),hframes=2,frame=1,scale=X2,position=Ve(X,Y-2),offset=Ve(0,-33))
for x in(946,1054,1162,1270,1378): wtorch(x,752)
for x in(964,1031,1098,1165,1232,1299,1366,1433): put('battlement' if x%2 else 'battlement_b',x,832)
put('tower_b',918,790); put('stub_b',1500,830); put('crate',958,796); put('barrel',1394,790)
for y in(612,636,660,684,708,732,756,780,804): put('stub_a',1506,y)
# way out, falls, bridge
gx=1562; X,Y=G(gx,142); N('Gate',parent='World',inst=s.e(PS,f'res://{PRO}/exitgate.tscn'),position=Ve(X,Y)); occ.append((X/2,Y/2,112,104)); X,Y=G(1432,135); w,h=SZ_['sluice']; N('Sluice','Sprite2D',parent='World',texture=s.e(TX,R+'sluice.png'),hframes=6,scale=X2,position=Ve(X,Y),offset=Ve(0,-(80-h/2)),script=s.e(SC,'res://scripts/world/mill_sails.gd'),speed='9.0'); occ.append((X/2,Y/2,w,80))
hang('bridge_back',1432,196); X,Y=G(1432,233); N('BridgeFront','Sprite2D',parent='World',texture=s.e(TX,PIC.path('bridge_front')),scale=X2,position=Ve(X,Y),offset=Ve(0,-4)); 
for x,y in((1496,162),(1632,166)): put('torch',x,y)
# west side: old pillars, the watchtower, the arch with the chest
for n,x,y,f in(('arch_small',326,100,0),('pillar_d',106,100,0),('column_a',146,126,0),('column_a',408,120,0),('column_b',442,142,0),('column_a',384,252,0),('tower_c',176,470,0),('blocks_a',236,480,0),('blocks_c',214,506,0),('blocks_b',130,500,0),('wall_b',196,560,0),('column_c',300,546,0),('column_a',362,396,0),('blocks_c',396,388,0),('blocks_a',318,226,0),('pillar_d',372,660,0),('chained_b',398,700,0),('blocks_c',454,688,0),('fence',204,776,0),('fence_short',250,870,0),('fence_short',96,850,0),('crate',372,744,0),('barrel',396,748,0)): put(n,x,y,f)
for x in(286,368): put('torch',x,114)
for n,x,y,f in(('rock_big',190,190,0),('rock_a',222,214,0),('rock_big',24,680,0),('rock_tall',52,760,0),('rock_a',136,812,0),('rock_b',384,836,0),('rock_big',640,880,0),('rock_a',700,910,0),('rock_big',1190,910,0),('rock_big',1566,440,0),('rock_small',1398,262,0),('rock_a',1486,300,0),('rock_a',1420,430,0),('rock_big',1470,130,0) if 0 else ('rock_small',1470,290,0),('rock_big',1570,820,0),('rock_small',264,908,0)): put(n,x,y,f)
# ---- growth
deep=ndi.distance_transform_edt(~walk); solid=stone|facef|rocky; free=walk|solid|wet; Gs='World/Forest'; N('Forest','Node2D',parent='World',y_sort_enabled='true'); nt=0; pts=[]
def tinted(n,d):
    k=round(min(.62,max(0,d-14)/170)*6)
    if k<=0: return n
    v=f'{n}_deep{k}'
    if v not in PIC.own and not any(os.path.exists(f'{GAME}/{f}/{v}.png') for f in(VILLAGE,RUINS)): o=PIC.get(n).copy(); o[...,:3]=mix(o[...,:3].astype(float),(30,48,88),k/6).astype(np.uint8); PIC.add(v,o,False)
    return v
def grow(n,X,Y,d=0):
    global nt; nt+=1; n=tinted(n,d); h=PIC.get(n).shape[0]; N(f'T{nt}','Sprite2D',parent=Gs,texture=s.e(TX,PIC.path(n)),scale=X2,position=Ve(int(X)*2,int(Y)*2),offset=Ve(0,-h/2+2),**(dict(flip_h='true') if q.rand()<.5 else {}))
def clear(X,Y,h,w,lim=.06): a,b,c,d=int(max(0,Y-h)),int(min(Hh-1,Y-6)),int(max(0,X-w)),int(min(W-1,X+w)); return b<=a or free[a:b,c:d].mean()<lim
def near(X,Y): return any(abs(X-x)<w/2+8 and -h*.5<Y-y<14 for x,y,w,h in occ)
allowed=~(walk|solid|wet)
for y in np.arange(4,Hh+100,15):
    for x in np.arange(-10,W+20,25):
        X,Y=x+q.randint(-7,8)+(12 if int(y/15)%2 else 0),y+q.randint(-5,6); xi=int(np.clip(X,0,W-1)); yi=int(min(Y,Hh-1))
        if yi<0 or not allowed[yi,xi] or not allowed[yi,max(0,xi-8)] or not allowed[yi,min(W-1,xi+8)] or any(abs(X-a)<19 and abs(Y-b)<12 for a,b in pts[-160:]) or near(X,Y): continue
        if (640*SN<X<1376*SN and Y<150*SN) or (1376*SN<=X and 96*SN<Y<240*SN): continue
        if 640*SN<X<860*SN and 470*SN<Y<590*SN: continue        # in front of the old portcullis
        if 895*SN<X<1010*SN and 640*SN<Y<770*SN: continue
        n=None; big=['leaf_1','leaf_2','leaf_3','leaf_4'] if q.rand()<.36 else ['pine_1','pine_2','pine_3','pine_4','pine_5']; t=big[q.randint(len(big))]; h,w=PIC.get(t).shape[:2]; d=deep[yi,xi]*.8
        if clear(X,Y,h*.92,w*.3): n=t
        else:
            t=['pine_s1','pine_s2','pine_s3'][q.randint(3)]
            if clear(X,Y,PIC.get(t).shape[0]*.8,12): n=t
            elif q.rand()<.6: n=['bush_1','bush_2','bush_3','lilac_1','bush_1','bush_2','rock_small'][q.randint(7)]
        if n: pts.append((X,Y)); grow(n,X,Y,d)
def open_(x,y,a,b): return grassy[y-b:y+b,x-a:x+a].all() and not any(abs(x-X)<w_/2+a-2 and -h_*.4<y-Y<b+2 for X,Y,w_,h_ in occ)
nf=0
for _ in range(12000):
    x,y=q.randint(12,W-12),q.randint(12,Hh-12)
    if nf<130 and open_(x,y,12,8): flat(f'flowers_{q.randint(1,7)}',x/SN,y/SN); nf+=1
    elif 130<=nf<230 and open_(x,y,5,4): flat(f'pebble_{q.randint(1,7)}',x/SN,y/SN); nf+=1
for i,(n,x,y,sp) in enumerate(((1,120,330,5),(3,1520,360,6),(2,700,880,6),(3,1300,900,-6),(1,200,650,5),(2,1600,640,-5))): X,Y=G(x,y); N(f'Mist{i+1}','Sprite2D',texture=s.e(TX,PIC.path(f'mist_{n}')),scale=X2,position=Ve(X,Y),z_index=20,modulate='Color(1, 1, 1, 0.34)',script=s.e(SC,'res://scripts/world/mist_drift.gd'),speed=f'{sp}.0')
# ---- things to find, people, ogres, boss
def inst(name,p,x,y,**k): X,Y=G(x,y); N(name,parent='World',inst=s.e(PS,p),position=Ve(X,Y),**k)
W_='res://scenes/world/'; inst('Chest',W_+'chest.tscn',326,112,weapon_id=J('stone_maul')); inst('LilyFont',W_+'lily_font.tscn',1036,566); inst('PotionTower',W_+'pedestal_health.tscn',250,452); inst('PotionYard',W_+'pedestal_health.tscn',800,722); inst('PotionCells',W_+'pedestal_mana.tscn',1470,810); inst('PotionStairs',W_+'pedestal_health.tscn',880,576)
def look(name,x,y,id_,label,text,reach): X,Y=G(x,y); N(name,'Node2D',parent='World',script=s.e(SC,'res://scripts/world/searchable.gd'),position=Ve(X,Y),find_id=J(id_),label=J(label),text=J(text),reach=f'{reach:.1f}')
look('RackText',1290,648,'rack','Look at the bench','The wood is worn smooth. Next to every ring somebody scratched a line for each year. You stop counting.',46); look('GateText',740,562,'portcullis','Look through the bars','Stairs going up into the dark. Warm air comes down, and it smells of wet fur. The way in is somewhere else.',44); look('TowerText',190,486,'tower','Read the wall','"Watch the sea, they told me. Nothing ever comes from the sea. I still watch."',46)
inst('Smith','res://scenes/actors/npc.tscn',246,800,npc_id=J('npc_smith')); N('Quest','Node',script=s.e(SC,'res://scripts/world/quest.gd'),quest_id=J('keep'),giver='NodePath("../World/Smith")')
def ogre(name,x,y,room,sight,patrol=(),kind='raider'): a,b=G(room[0],room[1]); c,d=G(room[2],room[3]); inst(name,f'res://scenes/actors/ogres/ogre_{kind}.tscn',x,y,sight=f'{sight:.1f}',**{'metadata/room':f'Rect2({a}, {b}, {c-a}, {d-b})'},**(dict(patrol='PackedVector2Array('+', '.join(f'{v*S:g}' for p in patrol for v in(p[0]-x,p[1]-y))+')') if patrol else {}))
yd=(480,570,1050,735); ogre('RoadOgre',436,774,(290,690,470,810),130); ogre('YardOgre1',600,660,yd,150,[(600,660),(690,690)]); ogre('YardOgre2',716,634,yd,150,[(716,634),(800,664)]); ogre('TowerOgre',300,470,(190,400,470,560),130,[(300,470),(260,540)]); ogre('ChestOgre',340,170,(240,90,430,300),130)
ogre('ChamberOgre',1200,650,(1060,610,1490,690),150,[(1200,650),(1120,650)]); ogre('CellOgre',1080,804,(945,780,1490,822),140,[(1080,804),(1200,804)]); ogre('Jailer',1390,648,(1060,610,1490,690),170,(),'brute')
a,b=G(AX-AR+40,AY-AQ+46); c,d=G(AX+AR-46,AY+AQ-26); inst('Warden','res://scenes/actors/ogres/warden.tscn',985,268,passive='true',**{'metadata/room':f'Rect2({a}, {b}, {c-a}, {d-b})'})
X,Y=G(940,520); N('BossStart','Marker2D',parent='World',position=Ve(X,Y+70)); a,b=G(720,150); c,d=G(1250,418); N('BossFight','Node',script=s.e(SC,'res://scripts/world/boss_fight.gd'),boss='NodePath("../World/Warden")',entry='NodePath("../World/StairGrille")',exit='NodePath("../World/BridgeGrille")',ring=f'Rect2({a}, {b}, {c-a}, {d-b})',reward=J('greatsword_earth'),talk_id=J('warden'))
inst('Player','res://scenes/actors/player.tscn',150,888); N('Petals','Node2D',script=s.e(SC,'res://scripts/ui/petals.gd'),count=50,area=Ve(PX,PY),z_index=30,colors='PackedColorArray(0.95, 0.62, 0.36, 1, 0.76, 0.72, 0.9, 1, 0.72, 0.62, 0.8, 1)')
N('Hud',inst=s.e(PS,'res://scenes/ui/hud.tscn')); N('Menus','CanvasLayer',layer=5); N('PauseMenu',parent='Menus',inst=s.e(PS,'res://scenes/ui/pause_menu.tscn')); s.save('scenes/world/level_3.tscn')
print('trees',nt,'props',len(occ),'pictures',len(PIC.own))
