"""Level 2, The Old Ruins: stone ruins on a high ledge above the forest.
Layout after ConceptArt/level_2_ruins.png (positions are pixels of that picture, S turns them into game pixels); all art is drawn by the kit.
Running this overwrites scenes/world/level_2.tscn, scenes/props/ruins and assets/environment/ruins. Run build_village.py first if its pictures are missing."""
import warnings; warnings.filterwarnings('ignore')
from level_kit import *; import terrain as TR; from ruins_kit import ALL,armor_stand
S=1.9; TW,TH=99,56; PX,PY=TW*T,TH*T; q=rnd(23); SN=S/2; G=lambda x,y:(int(round(x*S/2))*2,int(round(y*S/2))*2)
PIC=Pictures('assets/environment/ruins'); PRO='scenes/props/ruins'
# ------------------------------------------------------------------ the plan, in reference pixels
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
START=[(-20,924),(70,912),(150,872),(225,826),(330,806),(410,780),(448,720),(500,668),(570,636),(622,590),(680,548)]
TO_GATE=[(1180,440),(1250,410),(1340,392),(1410,350),(1432,300),(1418,236),(1470,196),(1508,160),(1510,60)]
TOP=[(300,328),(352,366),(440,382),(530,362),(598,318),(626,250),(676,196),(780,158),(910,142),(1040,140),(1140,160),(1250,164),(1330,196),(1418,236)]
LOOP=[(300,328),(222,292),(180,246),(212,208),(290,204),(350,216)]; DOWN=[(1190,450),(1222,510),(1250,566),(1238,618),(1290,650),(1342,690),(1354,734)]
path=new()
for p,w in((START,46),(TO_GATE,48),(TOP,38),(LOOP,32),(DOWN,40)): stroke(path,p,w)
ell(path,338,256,74,34); ell(path,1460,662,70,36); ell(path,1508,150,58,36); ell(path,848,604,60,46)
poly(path,[(620,470),(700,410),(780,388),(880,396),(1040,398),(1130,410),(1200,430),(1200,500),(1110,560),(1080,600),(960,612),(880,640),(800,620),(700,600),(600,600),(560,560)])
void=new()
poly(void,[(130,960),(170,926),(225,900),(300,892),(370,866),(480,858),(560,842),(640,822),(700,796),(735,754),(790,738),(870,750),(930,698),(1050,692),(1140,682),(1212,642),(1240,698),(1320,750),(1420,764),(1500,744),(1580,704),(1650,650),(1700,640),(1700,960)])
poly(void,[(1700,196),(1600,228),(1505,246),(1482,285),(1528,330),(1520,392),(1455,432),(1375,436),(1330,462),(1288,540),(1300,574),(1370,588),(1450,560),(1540,556),(1600,590),(1700,600)])
poly(void,[(655,262),(690,214),(800,186),(900,180),(1000,178),(1070,176),(1160,186),(1196,218),(1150,256),(1080,276),(1040,292),(900,312),(760,318),(690,312)])
poly(void,[(-10,330),(120,318),(200,338),(270,372),(350,404),(424,428),(438,470),(400,540),(392,600),(300,592),(210,640),(100,680),(-10,700)])
poly(void,[(366,306),(440,276),(486,284),(484,318),(440,336),(384,338)])
op=new()
poly(op,[(-10,862),(60,780),(82,700),(170,664),(240,640),(330,620),(420,600),(470,570),(640,560),(720,640),(760,740),(690,800),(560,850),(370,870),(225,905),(150,960),(-10,960)])
poly(op,[(430,640),(412,560),(440,470),(480,400),(560,370),(660,336),(860,312),(1050,290),(1160,250),(1210,214),(1330,216),(1390,262),(1390,300),(1480,280),(1530,330),(1522,394),(1456,436),(1375,440),(1330,466),(1286,540),(1300,600),(1240,700),(1140,690),(1050,700),(930,710),(870,760),(740,750),(560,660)])
for p,w in((TOP,96),(LOOP,70)): stroke(op,p,w)
ell(op,300,240,160,96); poly(op,[(1290,132),(1668,132),(1668,205),(1600,230),(1505,250),(1482,290),(1380,266),(1330,222),(1280,215)]); poly(op,[(1215,630),(1300,574),(1370,586),(1450,558),(1540,554),(1600,590),(1650,640),(1650,655),(1580,710),(1500,748),(1420,768),(1320,752),(1240,705)])
stroke(op,TO_GATE[3:],92)
nl,lb,st,_=cv2.connectedComponentsWithStats(((op|void)==0).astype(np.uint8),connectivity=4)
for i in range(1,nl):
    if st[i,4]<9000: op[lb==i]=1            # splinters between the hand drawn shapes
op&=1-cv2.erode(void,np.ones((3,3),np.uint8)); op[:134,1476:1542]=1; op[:,1655:]=0; void[:134]=0
at=lambda m:np.array([[m[min(959,int(j*T/S)),min(1699,int(i*T/S))] for i in range(TW+1)] for j in range(TH+1)],bool)
Vo,Vp,Vv=at(op),at(path),at(void); Vv&=~Vo; k8=np.array([[1,1,1],[1,0,1],[1,1,1]]); Vo[:,0]=False; Vp&=Vo|(np.arange(TW+1)<3)[None]
Vw=~Vo&~Vv; land=~Vv
# the rock face: hangs from every edge of the land above the forest below
K=6; depth=np.zeros_like(Vo,int)
for k in range(K,0,-1): z=np.zeros_like(land); z[k:]=land[:-k]; depth[Vv&z]=k
for k in range(1,K+1): z=np.zeros_like(land); z[k:]=land[:-k]; depth[(depth>k)&z&Vv]=k
face=depth>0; row=np.zeros((TH,TW),int)
for j in range(TH):
    for i in range(TW):
        d=[depth[b,a] for a in(i,i+1) for b in(j,j+1) if face[b,a]]; row[j,i]=min(max(min(d)-1,0),K-1) if d else 0
W,Hh=PX//2,PY//2; full=lambda v:cv2.resize(cv2.copyMakeBorder(v.astype(np.float32),0,0,0,0,cv2.BORDER_REPLICATE),None,fx=16,fy=16,interpolation=cv2.INTER_LINEAR)[8:8+Hh,8:8+W]>.5
walk,pathf,landf,facef=full(Vo),full(Vp),full(land),full(face); grassy=walk&~pathf
# ------------------------------------------------------------------ pictures
def rockface():
    """basalt columns, 128 x 96: tall ones behind, shorter ones with a light head in front, sinking into blue below"""
    w,h=TR.SZ,K*16; o=np.zeros((h,w,3),np.uint8); o[:]=ROCK[0]; r=rnd(31)
    def col(x,k,y0,dim):
        tone=[ROCK[max(0,i-dim)] for i in range(5)]; l=max(2,int(k*.30)); m=int(k*.68)
        for y in range(y0,h):
            for i in range(k): o[y,(x+i)%w]=tone[3 if i<l else 2 if i<m else 1]
            o[y,(x+k-1)%w]=tone[0]; r.rand()<.10 and o.__setitem__((y,(x+l)%w),tone[3])
        if y0:                      # rounded head that catches the light
            for i in range(1,k-1): o[y0:y0+2+(i<m),(x+i)%w]=tone[4]
            o[y0,x%w]=ROCK[0]; o[y0,(x+k-1)%w]=ROCK[0]
        for _ in range((h-y0)//26):  # short cracks and chips
            y=r.randint(y0+7,h-4); i0=r.randint(0,k-3); e=r.randint(2,max(3,k//2))
            for i in range(i0,min(k-1,i0+e)): o[y+(i-i0)//3,(x+i)%w]=tone[max(0,1 if i<m else 0)]; o[y+(i-i0)//3+1,(x+i)%w]=tone[min(4,4 if i<l else 3 if i<m else 2)]
    x=0
    while x<w: k=min(r.randint(11,20),w-x); k=w-x if w-x-k<9 else k; col(x,k,0,int(r.rand()<.35)); x+=k
    for x,y0 in sorted(((i*128//8+r.randint(-5,6),r.randint(14,70)) for i in range(8)),key=lambda v:v[1]): col(x,r.randint(11,19),y0,0)
    j=np.repeat(r.randint(-6,7,w//4+1),4)[:w]; yy=np.mgrid[0:h,0:w][0]
    for lim,f in((34,.12),(48,.16),(62,.22),(76,.30)): m=yy+j>lim; o[m]=mix(ROCKCOL(o,m),(28,44,84),f).astype(np.uint8)
    return o
ROCKCOL=lambda o,m:o[m].astype(float)
def atlas_rows(tex,rows,rough,seed):
    """like terrain.atlas, but the pattern is only `rows` tiles high and does not repeat downward"""
    n=(TR.pn(8,seed)-.5)*rough+(TR.pn(4,seed+1)-.5)*rough; A_=np.zeros((rows*16*4,TR.SZ*4,4),np.uint8)
    for c in range(1,16):
        f,fy=TR.case(c)
        for v in range(rows):
            for u in range(8):
                s=np.s_[v*16:v*16+16,u*16:u*16+16]; e=f+(n[s] if c<15 else 0); A_[c//4*rows*16+v*16:c//4*rows*16+v*16+16,c%4*TR.SZ+u*16:c%4*TR.SZ+u*16+16]=np.dstack([tex[s],np.where(e>.5,255,0).astype(np.uint8)])
    return np.repeat(np.repeat(A_,2,0),2,1)
put_=TR.put
def s_land(t,e,fy,n):
    lo=fy<-.15; put_(t,(e>.5)&(e<.57),GRASS[3]); put_(t,(e>.5)&(e<.60)&lo,GRASS[4]); put_(t,(e>.60)&(e<.70)&lo&(n>.45),GRASS[3]); put_(t,(e>.5)&(e<.535)&lo&(n>.5),H('d9da92')); put_(t,(e>.42)&(e<=.5)&lo&(n>.52),GRASS[2]); put_(t,(e>.36)&(e<=.42)&lo&(n>.66),GRASS[1])
D=f'{GAME}/{PIC.dir}'; Image.fromarray(TR.atlas(TR.grass(),.30,61,s_land)).save(f'{D}/terrain_land.png'); Image.fromarray(atlas_rows(rockface(),K,.5,71)).save(f'{D}/terrain_cliff.png')
R='res://'+PIC.dir+'/'; VA='res://'+VILLAGE+'/'
tileset(f'{PIC.dir}/ruins_tiles.tres',[('land',R+'terrain_land.png',8,8,False),('path',VA+'terrain_path.png',8,8,False),('woods',VA+'terrain_woods.png',8,8,True),('cliff',R+'terrain_cliff.png',8,K,False)])
for n,f in ALL.items(): PIC.add(n,f())
def mist(w,h,seed):
    o=cv(w,h); r=rnd(seed); Y,X=np.ogrid[:h,:w]
    for lv,(k,c) in enumerate(((1,H('7f86b8')),(.62,H('a4a8d2')))):
        r=rnd(seed)
        for i in range(9): x=w*(.12+.76*i/8)+r.uniform(-5,5); y=h*.5+r.uniform(-.12,.12)*h+math.sin(i*.9+seed)*h*.12; a=w*.13*k*r.uniform(.8,1.3); b=h*.24*k*r.uniform(.7,1.2)*(1.2-abs(i-4)/5); o[((X-x)/a)**2+((Y-y)/max(1,b))**2<1]=(*c,255)
    return o
for i,(w,h) in enumerate(((120,26),(90,20),(150,30))): PIC.add(f'mist_{i+1}',mist(w,h,i+3))
bx=lambda n,f=.92,d=16,l=1:[(0,-(l+d/2)*2,PIC.get(n).shape[1]*2*f,d*2)]
def glow(s,h): s.n('Glow','Node2D',script=s.e(SC,'res://scripts/world/rune_glow.gd'),position=Ve(0,-h))
for n,b,sh,fa in(('great_pillar',bx('great_pillar',.94,36,1),'house',1),('pillar_a',bx('pillar_a',.94,16),'round',1),('pillar_b',bx('pillar_b',.94,15),'round',1),('pillar_c',bx('pillar_c',.94,14),'round',1),('pillar_d',bx('pillar_d',.94,12),'round',1),('column_a',bx('column_a',.9,9),'round',0),('column_b',bx('column_b',.9,9),'round',0),('column_c',bx('column_c',.9,9),'round',0),('column_d',bx('column_d',.9,9),'round',0),
 ('blocks_a',bx('blocks_a',.9,9),'round',0),('blocks_b',bx('blocks_b',.9,10),'round',0),('blocks_c',bx('blocks_c',.9,8),'round',0),('blocks_d',bx('blocks_d',.9,8),'round',0),('blocks_e',bx('blocks_e',.9,7),'round',0),('wall_a',bx('wall_a',.94,9),'round',0),('wall_b',bx('wall_b',.94,9),'round',0),('wall_c',bx('wall_c',.94,9),'round',0),('wall_d',bx('wall_d',.92,9),'round',0),('wall_e',bx('wall_e',.92,9),'round',0),('colonnade',bx('colonnade',.97,9),'round',1),('runestone',bx('runestone',.8,8),'round',0)): solid_prop(PIC,n,PRO,b,sh,bool(fa),glow if n=='runestone' else None)
for n,gap,pw in(('arch_big',50,20),('arch_small',36,15)):
    w=PIC.get(n).shape[1]; a=2; solid_prop(PIC,n,PRO,[((a+pw/2+4-w/2)*2,-12,(pw+9)*2,20),((a+pw+gap+pw/2+4-w/2)*2,-12,(pw+9)*2,20)],'',True)
# ------------------------------------------------------------------ the level
s=Scene(); N=s.n; N('Level2','Node2D',None,script=s.e(SC,'res://scripts/world/level.gd'),level_id=J('level_2'),level_name=J('The Old Ruins'),level_size=f'Vector2i({PX}, {PY})',music=J('music_ruins'),objective=J('Talk to the woman by the road.'),gatekeepers='Array[NodePath]([NodePath("World/GateGuard")])')
TSR=s.e('TileSet',R+'ruins_tiles.tres'); N('Ground','Node2D',z_index=-20)
def layer(name,data,**k): N(name,'TileMapLayer',parent='Ground',tile_set=TSR,tile_map_data=data,**k)
allv=np.ones_like(Vo); layer('Below',terrain_cells(allv,2),collision_enabled='false'); layer('Cliff',terrain_cells(face|(land&(ndi.binary_dilation(face,k8.astype(bool)))),3,8,K,row),collision_enabled='false'); layer('Land',terrain_cells(land,0),collision_enabled='false'); layer('Path',terrain_cells(Vp,1),collision_enabled='false'); layer('Woods',terrain_cells(Vw,2),collision_enabled='false')
layer('Edge',terrain_cells(~Vo,2),self_modulate='Color(1, 1, 1, 0)')
N('Decals','Node2D',z_index=-10); N('Walls','StaticBody2D',collision_layer=1,collision_mask=0); N('World','Node2D',y_sort_enabled='true'); cnt={}; occ=[]
def nm(n): b=n.title().replace('_',''); cnt[b]=cnt.get(b,0)+1; return b+(f'_{cnt[b]}' if cnt[b]>1 else '')
def put(n,x,y,flip=0,name=None):
    X,Y=G(x,y); h,w=PIC.get(n).shape[:2]; occ.append((X/2,Y/2,w,h)); N(name or nm(n),parent='World',inst=s.e(PS,f'res://{PRO if n in ALL else "scenes/props/village"}/{n}.tscn'),position=Ve(X,Y),**(dict(flip='true') if flip else {})); return X,Y
def flat(n,x,y,flip=0): X,Y=G(x,y); N(nm(n),'Sprite2D',parent='Decals',texture=s.e(TX,PIC.path(n)),position=Ve(X,Y),scale=X2,**(dict(flip_h='true') if flip else {}))
for i,(x,y,w,h) in enumerate(((-8,PY/2,16,PY),(PX+8,PY/2,16,PY),(PX/2,-8,PX,16),(PX/2,PY+8,PX,16))): N(f'Edge{i+1}','CollisionShape2D',parent='Walls',position=Ve(x,y),shape=s.r('RectangleShape2D',size=Ve(w,h)))
flat('stairs',1206,350)
for n,x,y,f in(('great_pillar',956,506,0),('pillar_a',334,766,0),('pillar_a',554,570,0),('pillar_b',670,436,0),('pillar_b',1122,516,0),('pillar_d',204,782,0),('pillar_d',122,836,0),('runestone',286,790,0),
 ('column_a',484,520,0),('column_d',694,608,0),('column_d',644,682,0),('column_b',852,380,0),('column_a',1312,366,0),('column_a',1353,302,0),('column_a',1486,376,0),('column_a',1300,512,0),('column_b',152,228,0),('column_d',152,226,0),('column_b',396,240,0),('column_a',424,288,0),('column_b',412,866,0),('column_c',1098,612,0),('column_a',1404,646,0),('column_a',1562,662,0),
 ('arch_small',302,236,0),('arch_big',1226,352,0),('arch_small',1510,646,0),('colonnade',1020,692,0),
 ('wall_c',474,622,1),('wall_d',470,586,0),('wall_a',540,630,0),('wall_a',730,684,0),('wall_d',686,680,0),('wall_a',1096,336,0),('wall_e',1066,346,0),('wall_b',1142,614,0),('wall_d',1190,592,1),('wall_d',1204,566,1),('blocks_c',1200,540,0),('wall_d',1290,506,1),
 ('blocks_a',742,612,0),('blocks_a',862,526,0),('blocks_a',950,546,0),('column_c',812,514,0),('blocks_a',846,486,0),('blocks_b',976,638,0),('blocks_a',250,274,0),('blocks_d',360,320,0),('blocks_c',410,304,0),('blocks_a',684,160,0),('blocks_a',866,136,0),('blocks_a',758,356,0),('blocks_d',820,372,0),('blocks_c',614,368,0),('blocks_c',616,482,0),('blocks_c',708,404,0),('blocks_c',818,700,0),('blocks_a',1410,162,0),('blocks_c',1410,184,0),('blocks_c',1532,228,0),('blocks_a',1144,530,0),
 ('blocks_a',1330,626,0),('blocks_c',1442,604,0),('blocks_d',1382,668,0),('blocks_c',1568,684,0),('blocks_a',1544,700,0),('blocks_d',1486,724,0),('blocks_c',1436,748,0),
 ('blocks_a',56,868,0),('blocks_c',172,798,0),('blocks_c',248,754,0),('column_c',384,756,0),('blocks_d',336,860,0),('blocks_c',372,850,0),('blocks_c',444,866,0),('blocks_c',182,914,0),('blocks_c',472,632,0)): put(n,x,y,f)
for n,x,y,f in(('rock_big',968,108,0),('rock_small',1006,114,0),('rock_d',1344,178,0),('rock_big',492,212,0),('rock_b',92,290,0),('rock_a',1596,194,0),('rock_b',556,806,0),('rock_big',1508,414,1),('rock_small',240,488,0)): put(n,x,y,f)
put('palisade_a',1330,118); put('palisade_b',1650,118)
gx=1508-(114.5-232/2+1)*2/S; X,Y=G(gx,118); N('Gate',parent='World',inst=s.e(PS,'res://scenes/world/village_gate.tscn'),position=Ve(X,Y)); occ.append((X/2,Y/2,232,94))
# ---- growth: trees sink into blue the deeper they stand, those below the cliffs most of all
ys=np.zeros((Hh,W),int)
for y in range(1,Hh): ys[y]=np.where(landf[y],0,np.where(ys[y-1]>0,ys[y-1]+1,np.where(landf[y-1],1,0)))
high=facef&(ys<58)&(ys>0); free=walk|high; deep=ndi.distance_transform_edt(~walk); deep=np.where(landf,deep,np.minimum(150,40+ys*.35)); Gs='World/Forest'; N('Forest','Node2D',parent='World',y_sort_enabled='true'); nt=0; pts=[]
def tinted(n,d):
    k=round(min(.62,max(0,d-14)/170)*6)
    if k<=0: return n
    v=f'{n}_deep{k}'
    if v not in PIC.own and not os.path.exists(f'{GAME}/{VILLAGE}/{v}.png'): o=PIC.get(n).copy(); o[...,:3]=mix(o[...,:3].astype(float),(30,48,88),k/6).astype(np.uint8); PIC.add(v,o,False)
    return v
def grow(n,X,Y,d=0):
    global nt; nt+=1; n=tinted(n,d); h=PIC.get(n).shape[0]; N(f'T{nt}','Sprite2D',parent=Gs,texture=s.e(TX,PIC.path(n)),scale=X2,position=Ve(int(X)*2,int(Y)*2),offset=Ve(0,-h/2+2),**(dict(flip_h='true') if q.rand()<.5 else {}))
def clear(X,Y,h,w,lim=.08): a,b,c,d=int(max(0,Y-h)),int(min(Hh-1,Y-8)),int(max(0,X-w)),int(min(W-1,X+w)); return b<=a or free[a:b,c:d].mean()<lim
for n,x,y in(('lilac_1',738,150),('lilac_2',1050,116),('lilac_3',134,258),('lilac_1',574,304),('lilac_2',460,352),('lilac_3',404,702),('lilac_1',566,716),('lilac_2',474,804),('lilac_3',1258,384),('lilac_1',1436,436),('lilac_2',1408,730),('lilac_3',1478,306),('lilac_2',1612,164),('lilac_1',1410,158),('bush_1',510,846),('bush_2',600,836),('bush_3',640,820),('bush_1',446,330),('bush_2',880,350),('bush_3',1050,190)): grow(n,x*SN,y*SN)
allowed=~walk&~(facef&(ys>0)&(ys<74))
for y in np.arange(4,Hh+100,15):
    for x in np.arange(-10,W+20,25):
        X,Y=x+q.randint(-7,8)+(12 if int(y/15)%2 else 0),y+q.randint(-5,6); xi=int(np.clip(X,0,W-1)); yi=int(min(Y,Hh-1))
        if yi<0 or not allowed[yi,xi] or not allowed[yi,max(0,xi-6)] or not allowed[yi,min(W-1,xi+6)] or any(abs(X-a)<19 and abs(Y-b)<12 for a,b in pts[-160:]): continue
        if 1270*SN<X and 100*SN<Y<136*SN: continue
        n=None; big=['leaf_1','leaf_2','leaf_3','leaf_4'] if q.rand()<.36 else ['pine_1','pine_2','pine_3','pine_4','pine_5']; t=big[q.randint(len(big))]; h,w=PIC.get(t).shape[:2]; d=deep[yi,xi]
        if clear(X,Y,h*.92,w*.3): n=t
        else:
            t=['pine_s1','pine_s2','pine_s3'][q.randint(3)]
            if clear(X,Y,PIC.get(t).shape[0]*.8,12): n=t
            elif landf[yi,xi] and q.rand()<.55: n=['lilac_1','lilac_2','lilac_3','bush_1','bush_2','bush_3','bush_1','bush_2','bush_3','rock_small'][q.randint(10)]
            elif not landf[yi,xi] and q.rand()<.8: n=['bush_1','bush_2','bush_3'][q.randint(3)]
        if n: pts.append((X,Y)); grow(n,X,Y,d)
# single trees that stand on the open ledge, as in the picture
for n,x,y in(('leaf_2',596,800),('pine_s3',664,806),('pine_s3',528,744),('leaf_4',330,168),('pine_s3',1272,330),('pine_s1',1330,336)): X,Y=G(x,y); n in('leaf_2','leaf_4') and None; put(n,x,y,q.rand()<.5)
def open_(x,y,a,b): return grassy[y-b:y+b,x-a:x+a].all() and not any(abs(x-X)<w_/2+a-2 and -h_*.4<y-Y<b+2 for X,Y,w_,h_ in occ)
nf=0
for _ in range(9000):
    x,y=q.randint(12,W-12),q.randint(12,Hh-12)
    if nf<190 and open_(x,y,12,8): flat(f'flowers_{q.randint(1,7)}',x/SN,y/SN); nf+=1
    elif 190<=nf<360 and open_(x,y,5,4): flat(f'pebble_{q.randint(1,7)}',x/SN,y/SN); nf+=1
for i,(n,x,y,sp) in enumerate(((1,150,610,5),(3,960,890,7),(2,1640,440,6),(3,1600,800,-6),(2,1300,830,5),(1,560,905,-5),(2,60,480,4),(1,1590,270,6))): X,Y=G(x,y); N(f'Mist{i+1}','Sprite2D',texture=s.e(TX,PIC.path(f'mist_{n}')),scale=X2,position=Ve(X,Y),z_index=20,modulate='Color(1, 1, 1, 0.42)',script=s.e(SC,'res://scripts/world/mist_drift.gd'),speed=f'{sp}.0')
# ---- things to find, ogres, player
def inst(name,p,x,y,**k): X,Y=G(x,y); N(name,parent='World',inst=s.e(PS,p),position=Ve(X,Y),**k)
W_='res://scenes/world/'; inst('Chest',W_+'chest.tscn',1510,640,weapon_id=J('hand_axe_b')); inst('LilyFont',W_+'lily_font.tscn',1222,304); inst('PotionStart',W_+'pedestal_health.tscn',116,770); inst('PotionLoop',W_+'pedestal_health.tscn',300,196); inst('PotionPillar',W_+'pedestal_mana.tscn',1040,396); inst('PotionDeadEnd',W_+'pedestal_health.tscn',1340,722)
X,Y=G(286,794); N('RuneText','Node2D',parent='World',script=s.e(SC,'res://scripts/world/searchable.gd'),position=Ve(X,Y+4),find_id=J('rune_stone'),label=J('Read the stone'),text=J('"Here stood the city of the long nights. When Death fell, we stopped carving names. There was nobody left to remember."'),reach='40.0')
X,Y=G(956,512); N('PillarText','Node2D',parent='World',script=s.e(SC,'res://scripts/world/searchable.gd'),position=Ve(X-80,Y+4),find_id=J('great_pillar'),label=J('Look at the great pillar'),text=J('Names, from top to bottom, thousands of them. The lowest line is empty. Somebody left room.'),reach='44.0')
# ---- the quest: three villagers tied to posts, one who got away; and the armor behind the great pillar, for those who look
s2=Scene(); s2.n('Prisoner','StaticBody2D',None,script=s2.e(SC,'res://scripts/actors/prisoner.gd'),collision_layer=1,collision_mask=0); s2.n('Shape','CollisionShape2D',position=Ve(0,-4),shape=s2.r('CircleShape2D',radius='9.0')); s2.n('Visual','AnimatedSprite2D',script=s2.e(SC,'res://scripts/actors/actor_visual.gd')); s2.save('scenes/actors/prisoner.tscn')
fr=[armor_stand(True),armor_stand(False)]; Image.fromarray(np.concatenate(fr,1)).save(f'{GAME}/{PIC.dir}/armor_stand.png'); s2=Scene(); s2.n('ArmorStand','StaticBody2D',None,script=s2.e(SC,'res://scripts/world/armor_stand.gd'),collision_layer=1,collision_mask=0); s2.n('Shape','CollisionShape2D',position=Ve(0,-7),shape=s2.r('RectangleShape2D',size=Ve(32,12))); s2.n('Glow','Sprite2D',texture=s2.e(TX,'res://assets/effects/fx_glow.png'),position=Ve(0,-40),modulate='Color(0.8, 0.85, 0.5, 0.3)'); s2.n('Sprite','Sprite2D',texture=s2.e(TX,'res://'+PIC.dir+'/armor_stand.png'),position=Ve(0,-40),scale=X2,hframes='2'); s2.save('scenes/world/armor_stand.tscn')
inst('Runaway','res://scenes/actors/npc.tscn',566,676,npc_id=J('npc_runaway')); PRI='res://scenes/actors/prisoner.tscn'; inst('Carpenter',PRI,372,268,npc_id=J('npc_carpenter')); inst('Grandmother',PRI,1040,520,npc_id=J('npc_grandmother')); inst('Miller',PRI,1420,700,npc_id=J('npc_miller')); inst('ArmorStand',W_+'armor_stand.tscn',936,436)
N('Quest','Node',script=s.e(SC,'res://scripts/world/quest.gd'),quest_id=J('ruins'),giver='NodePath("../World/Runaway")')
def ogre(name,x,y,room,sight,patrol=(),kind='raider'): a,b=G(room[0],room[1]); c,d=G(room[2],room[3]); inst(name,f'res://scenes/actors/ogres/ogre_{kind}.tscn',x,y,sight=f'{sight:.1f}',**{'metadata/room':f'Rect2({a}, {b}, {c-a}, {d-b})'},**(dict(patrol='PackedVector2Array('+', '.join(f'{v*S:g}' for p in patrol for v in(p[0]-x,p[1]-y))+')') if patrol else {}))
pl=(560,390,1230,680); ogre('Watcher1',760,470,pl,175,[(760,470),(690,520)]); ogre('Watcher2',846,620,pl,170,[(846,620),(930,600)]); ogre('Watcher3',1046,574,pl,170)
ogre('LoopOgre',330,276,(170,190,480,380),140); ogre('PathOgre',798,166,(640,130,1100,230),130,[(798,166),(900,148)]); ogre('RoadOgre',1400,372,(1200,250,1520,440),140,[(1400,372),(1300,408)]); ogre('RingOgre',1456,676,(1300,580,1600,750),140)
ogre('LoopOgre2',262,300,(170,190,480,380),130); ogre('ArchOgre1',1180,296,(1080,240,1340,370),130,[(1180,296),(1280,290)]); ogre('RingOgre2',1376,716,(1300,580,1600,750),130); ogre('RingOgre3',1530,712,(1300,580,1600,750),130); ogre('HighOgre',1100,150,(960,125,1290,215),130,[(1100,150),(1010,146)])
ogre('GateGuard',1508,176,(1320,136,1640,280),190,(),'brute')
inst('Player','res://scenes/actors/player.tscn',150,880); N('Petals','Node2D',script=s.e(SC,'res://scripts/ui/petals.gd'),count=80,area=Ve(PX,PY),z_index=30,colors='PackedColorArray(0.81, 0.84, 0.52, 1, 0.76, 0.72, 0.9, 1, 0.93, 0.75, 0.93, 1)')
N('Hud',inst=s.e(PS,'res://scenes/ui/hud.tscn')); N('Menus','CanvasLayer',layer=5); N('PauseMenu',parent='Menus',inst=s.e(PS,'res://scenes/ui/pause_menu.tscn')); s.save('scenes/world/level_2.tscn')
print('trees',nt,'props',len(occ),'pictures',len(PIC.own))
