"""The three places indoors of the two long quests, each one a painted floor with things on it: the house of the old Death as it was (a hallway with four rooms), the Room of Lost Letters under the
Horned Fortress, and the cold floor under the factory. Overwrites scenes/world/old_house.tscn, lost_letters.tscn, cold_floor.tscn and assets/environment/quests. python3 build_quest_rooms.py [show]"""
import sys; SHOW='show' in sys.argv; sys.argv=sys.argv[:1]
from place_scene import *; import place_scene as PSC, quest_scenes as Q, rooms as RM, keep_kit as KK, reader as RD, hollow_homes as HH; from kit2 import *
A='assets/environment/quests'; os.makedirs(f'{GAME}/{A}',exist_ok=True)
class Room:
    """a picture of the floor; things on it get their own sprite and their own solid foot"""
    def __init__(s,name,id_,title,pic,music,colors='1, 0.9, 0.7, 1, 1, 1, 1, 1, 0.9, 0.8, 1, 1',petals=26,night=None):
        s.name=name; s.id=id_; h,w=pic.shape[:2]; s.w,s.h=w*2,h*2; Image.fromarray(pic[...,:3]).save(f'{GAME}/{A}/{id_}.png'); s.s=Scene(); N=s.s.n; s.n=0; s.view=pic.copy(); s.petals=petals; s.colors=colors; s.seen={}
        N(name,'Node2D',None,script=s.s.e(SC,WS+'level.gd'),level_size=f'Vector2i({s.w}, {s.h})',level_id=J(id_),level_name=J(title),music=J(music),objective=J(''),fixed_weather=J('none')); N('Ground','Sprite2D',texture=s.s.e(TX,f'res://{A}/{id_}.png'),centered='false',scale=X2,z_index=-20)
        N('Decals','Node2D',z_index=-10); N('Walls','StaticBody2D',collision_layer=1,collision_mask=0); N('World','Node2D',y_sort_enabled='true')
        if night: N('Night','CanvasModulate',color=f'Color({night})')
    def wall(s,x0,y0,x1,y1): s.n+=1; s.s.n(f'W{s.n}','CollisionShape2D',parent='Walls',position=Ve(x0+x1,y0+y1),shape=s.s.r('RectangleShape2D',size=Ve((x1-x0)*2,(y1-y0)*2)))
    def thing(s,n,o,x,y,solid=.8,deep=10,flat=False,flip=False):
        """x, y = the middle of its foot"""
        if n not in s.seen: s.seen[n]=0; o=np.pad(o,((0,0),(0,o.shape[1]%2),(0,0))); Image.fromarray(o).save(f'{GAME}/{A}/{n}.png')
        s.seen[n]+=1; h,w=o.shape[:2]; s.s.n(n.title().replace('_','')+(f'_{s.seen[n]}' if s.seen[n]>1 else ''),'Sprite2D',parent='Decals' if flat else 'World',texture=s.s.e(TX,f'res://{A}/{n}.png'),position=Ve(int(x)*2,int(y)*2),offset=Ve(0,-(h//2)),scale=X2,**(dict(flip_h='true') if flip else {})); paste(s.view,o[:,::-1] if flip else o,int(x-w//2),int(y-h))
        if solid and not flat: s.wall(x-w*solid/2,y-deep,x+w*solid/2,y)
    def mark(s,n,x,y): s.s.n(n,'Marker2D',parent='World',position=Ve(x*2,y*2))
    def look(s,name,x,y,id_,label,text,reach=42): s.s.n(name,'Node2D',parent='World',script=s.s.e(SC,WS+'searchable.gd'),position=Ve(x*2,y*2),find_id=J(id_),label=J(label),text=J(text),reach=f'{reach:.1f}')
    def inst(s,name,path,x,y,**k): s.s.n(name,parent='World',inst=s.s.e(PS,path),position=Ve(x*2,y*2),**k)
    def end(s,x,y):
        for a in((-8,0,0,s.h/2),(s.w/2,0,s.w/2+8,s.h/2),(0,-8,s.w/2,0),(0,s.h/2,s.w/2,s.h/2+8)): s.wall(*a)
        N=s.s.n; s.inst('Player','res://scenes/actors/player.tscn',x,y); s.petals and N('Petals','Node2D',script=s.s.e(SC,'res://scripts/ui/petals.gd'),count=s.petals,area=Ve(s.w,s.h),z_index=30,colors=f'PackedColorArray({s.colors})')
        N('Hud',inst=s.s.e(PS,'res://scenes/ui/hud.tscn')); N('Menus','CanvasLayer',layer=5); N('PauseMenu',parent='Menus',inst=s.s.e(PS,'res://scenes/ui/pause_menu.tscn')); s.s.save(f'scenes/world/{s.id}.tscn'); Image.fromarray(s.view[...,:3]).resize((s.w,s.h),0).save(f'/tmp/h/{s.id}.png'); print(s.id,s.w,s.h)
def tone(p,m,k): z=p[...,:3].astype(float); g=(z@np.array((.3,.59,.11)))[...,None]; p[...,:3]=np.clip((z*k+g*(1-k))*np.array(m),0,255).astype(np.uint8); return p
# ---------------------------------------------------------------- the house
def door_(open_=False):
    o=cv(30,42); rect(o,0,0,30,42,WOOD[1]); rect(o,0,0,30,2,WOOD[4]); rect(o,0,2,2,42,WOOD[3]); rect(o,3,3,27,42,WOOD[0])
    for x in range(4,26): rect(o,x,4,x+1,42,WOOD[0 if x in(9,15,20) else 3 if x in(10,16,21,4) else 2])
    for y in(10,32): rect(o,4,y,22,y+2,IRON[1]); rect(o,4,y,22,y+1,IRON[2])
    rect(o,22,22,24,25,THATCH[4]); return o
SIGN=dict(sun=('....y....','.y..y..y.','..yyyyy..','..yywyy..','yyywwwyyy','..yywyy..','..yyyyy..','.y..y..y.','....y....'),lamp=('...ggg...','..g...g..','..ggggg..','..yyyyy..','..ywwwy..','..ywwwy..','..yyyyy..','..ggggg..','.........'),wax=('....y....','....y....','....r....','...www...','...www...','...www...','...www...','..ggggg..','.........'),cup=('..w..w...','...w..w..','.........','wwwwwww..','wwwwwwwww','wwwwwww.w','wwwwwwww.','.wwwww...','ggggggg..'))
def sign_(k):
    o=cv(17,15); rect(o,0,0,17,15,WOOD[1]); rect(o,1,1,16,14,WOOD[0]); rect(o,0,0,17,1,WOOD[4])
    for j,r in enumerate(SIGN[k]): [dot(o,4+i,3+j,dict(y=FIRE[3],w=LINEN[3],r=FIRE[1],g=IRON[3])[c]) for i,c in enumerate(r) if c!='.']
    return o
def house():
    RX=[14+i*232 for i in range(4)]; WD,HG=952,300; pic=cv(WD,HG); pic[...,:3]=H('151126'); pic[...,3]=255; L=[]; q=rnd(4)
    b=lambda c:RM.bed(c); C=[(f'candle_{i%5}',Q.candle(i%5),int(x),int(y)) for i,(x,y) in enumerate(zip(q.randint(6,202,90),q.randint(16,106,90))) if not(52<x<156 and 30<y<112)]
    fl=lambda s:SK_(s)
    conf=((3,('table_3','crate','barrel','hay_small','stool'),[('table_cups',HH.cups(),104,70),('bed_linen',b(LINEN),188,54),('stool',RM.stool(),66,66),('stool',RM.stool(),142,66),('flowerpot',RM.pot(),12,104),('flowerpot',RM.pot(),196,104)],True,(1.08,1.0,.82),.85,1.),
          (1,('bed_1','hearth','table_plain','stool','crate','barrel','drawers'),[('bed_blue',b(WATER),26,56),('bed_blue',b(WATER),72,56),('bed_blue',b(WATER),136,56),('bed_blue',b(WATER),182,56)],False,(.60,.60,1.0),.6,.72),
          (2,('bed_2','hay_small','barrel','crate','stool','table_2','hearth'),[('shelf_x',RM.shelf(2),70,14),('shelf_y',RM.shelf(9),138,14)]+C,False,(.90,.70,.90),.7,.72),
          (0,('table_0','bed_0','drawers','stool'),[('table_cups',HH.cups(),104,70),('stool',RM.stool(),66,66),('stool',RM.stool(),142,66)],True,(1.0,.80,.84),.8,.9))
    for i,(kind,drop,more,fire,m,k,d) in enumerate(conf):
        t,l,(x0,y0,y1)=RM.room(kind,fire); t=tone(t,[v*d for v in m],k); c=t[y0-RM.WL-4:y1+7,x0-6:x0+RM.RW+6]; pic[10:10+c.shape[0],RX[i]:RX[i]+c.shape[1],:3]=c[...,:3]
        for n,o,x,y in l:
            if n not in drop: L.append((n,o,x-x0+RX[i]+6,y-y0+10+46))
        for n,o,x,y in more: L.append((n,o,x+RX[i]+6,y+10+46))
    FY=10+4+42; BY=FY+110; HW=BY+6; HF_=HW+42; HB=HF_+66                      # floor of the rooms, their lower edge, wall of the hall, floor of the hall, its lower edge
    rect(pic,14,HW,WD-14,HF_,WALL[2]); [rect(pic,x,HW,x+4,HF_-10,(206,170,150)) for x in range(14,WD-14,8)]; rect(pic,14,HW,WD-14,HW+5,WOOD[1]); rect(pic,14,HF_-10,WD-14,HF_,WOOD[2]); rect(pic,14,HF_-10,WD-14,HF_-9,WOOD[4]); rect(pic,14,HF_-2,WD-14,HF_,WOOD[0])
    for x in range(14,WD-14,116): rect(pic,x,HW,x+5,HF_,WOOD[2]); rect(pic,x,HW,x+1,HF_,WOOD[3])
    for j in range(66):
        r_=j//9
        for x in range(14,WD-14): s=(x+r_*37)%58; k=3 if (r_*7+(x+r_*37)//58*3)%4 else 2; k=1 if j%9==8 else k; k=max(1,k-1) if s==0 else k; pic[HF_+j,x,:3]=mix(np.array(WOOD[k],float),WALL[1],.18)
    for j in range(7): pic[HF_+j,14:WD-14,:3]=mix(pic[HF_+j,14:WD-14,:3].astype(float),(60,40,100),.34-j*.045)
    rg=RM.rug(WD-150,24,CLOTH); paste(pic,rg,75,HF_+24); rect(pic,8,HB,WD-8,HB+6,WOOD[0]); rect(pic,8,HW,14,HB+6,WOOD[0]); rect(pic,WD-14,HW,WD-8,HB+6,WOOD[0])
    DXS=[RX[i]+6+104 for i in range(4)]
    for i,x in enumerate(DXS):                                                # through the wall: a doorway, floor boards, a sign with what is behind it
        for y in range(BY-1,HF_+1):
            for xx in range(x-13,x+13): k=2 if (y//9)%2 else 3; k=1 if y%9==8 else k; pic[y,xx,:3]=mix(np.array(WOOD[k],float),(60,40,90),.34)
        rect(pic,x-17,HW-1,x-13,HF_,WOOD[1]); rect(pic,x+13,HW-1,x+17,HF_,WOOD[1]); rect(pic,x-17,HW-1,x-16,HF_,WOOD[4]); rect(pic,x+13,HW-1,x+14,HF_,WOOD[4]); paste(pic,sign_(('sun','lamp','wax','cup')[i]),x+22,HW+10)
    ex=WD//2; rect(pic,ex-15,HB-2,ex+15,HB+6,THATCH[3]); rect(pic,ex-15,HB-12,ex+15,HB-2,CLOTH[1]); rect(pic,ex-13,HB-10,ex+13,HB-4,CLOTH[2])
    for k in range(20): w=15+k//2; pic[HB-13-k,ex-w:ex+w,:3]=mix(pic[HB-13-k,ex-w:ex+w,:3].astype(float),FIRE[4],.28*(1-k/20))
    for x in [DXS[0]-70,*[(a+b)//2-20 for a,b in zip(DXS,DXS[1:])],DXS[3]+70]:       # paintings: a garden, always the same one
        o=cv(30,22); rect(o,0,0,30,22,THATCH[2]); rect(o,0,0,30,1,THATCH[4]); rect(o,2,2,28,20,WATER[3]); rect(o,2,11,28,20,GRASS[3]); qq=rnd(x); [dot(o,qq.randint(3,27),qq.randint(12,19),(BL:=(FIRE[1],LILAC[2],LINEN[3]))[qq.randint(3)]) for _ in range(26)]; rect(o,17,6,24,12,WALL[3]); [rect(o,16+j,6-j,25-j,7-j,H('6f6aa0')) for j in range(3)]; paste(pic,o,x-15,HW+8)
    for x in [(a+b)//2+22 for a,b in zip(DXS,DXS[1:])]:                                # oil lamps on the wall
        rect(pic,x,HW+14,x+6,HW+24,FIRE[3]); rect(pic,x+1,HW+16,x+5,HW+22,FIRE[4]); rect(pic,x-1,HW+12,x+7,HW+14,IRON[1]); rect(pic,x-1,HW+24,x+7,HW+26,IRON[1]); yy,xx=np.mgrid[0:HG,0:WD]; d_=np.hypot(xx-x-3,(yy-HW-24)*1.2); r=(yy>=HW)&(yy<HB); [pic.__setitem__((m:=r&(d_<rr)),np.concatenate([mix(pic[m][:,:3].astype(float),FIRE[2],a),np.full((m.sum(),1),255.)],1).astype(np.uint8)) for rr,a in((64,.07),(44,.08),(24,.10))]
    R=Room('OldHouse','old_house','His House',pic,'music_orla','1, 0.92, 0.7, 1, 1, 1, 1, 1, 1, 0.85, 0.7, 1',40)
    for n,o,x,y in L:
        if n.startswith('candle'): R.thing(n,o,x,y,0); continue
        R.thing(n,o,x,y,.86,12 if y>FY+16 else 8)
    # walls
    R.wall(0,0,WD,FY); R.wall(0,HB-3,ex-15,HG); R.wall(ex+15,HB-3,WD,HG); R.wall(ex-15,HB+5,ex+15,HG); R.wall(0,0,14,HG); R.wall(WD-14,0,WD,HG); xs=[0,*[v for x in DXS for v in(x-13,x+13)],WD]
    for a,b_ in zip(xs[::2],xs[1::2]): R.wall(a,BY-4,b_,HF_+2)
    for i in range(4): R.wall(RX[i]-14,0,RX[i]+6,BY); 
    R.wall(RX[3]+6+208,0,WD,BY); [R.mark(f'Door{i+1}',x,HF_+1) for i,x in enumerate(DXS)]; [R.mark(f'Room{i+1}',RX[i]+6+104,FY+55) for i in range(4)]; R.mark('Mat',ex,HB-8); Image.fromarray(door_()).save(f'{GAME}/{A}/room_door.png')
    R.thing('hall_table',RM.table(40,CLOTH),(DXS[0]+DXS[1])//2,HF_+16,.86,10); R.thing('flowerpot',RM.pot(),DXS[2]+116,HF_+12,.7,8); R.thing('flowerpot',RM.pot(),24,HF_+12,.7,8)
    R.look('BooksText',RX[0]+32,FY+18,'oh_books','Look at the books','"Lilies." "More about lilies." "What to say to somebody who is scared." The last one is full of small notes, and the last page is empty.')
    R.look('HallText',(DXS[1]+DXS[2])//2-20,HF_+6,'oh_painting','Look at the painting','His garden. It is the same painting on every wall, but on each one there are a few more flowers. He painted what he planted.')
    R.end(ex,HB-26)
def SK_(s): return None
# ---------------------------------------------------------------- the Room of Lost Letters
def letters():
    WD,HG=460,300; t=cv(WD,HG); pv=KK.paving(); n=pv.shape[0]
    for y in range(0,HG,n):
        for x in range(0,WD,n): c=pv[:min(n,HG-y),:min(n,WD-x)]; t[y:y+n,x:x+n,:3]=c; t[y:y+n,x:x+n,3]=255
    t[...,:3]=(t[...,:3]*np.array((.62,.53,.64))).astype(np.uint8); KK.bricks(t,0,0,WD,56,4,14,8,1); q=rnd(3); mid=WD//2
    for x0 in range(10,WD-50,62):
        if abs(x0+26-mid)<46: continue
        w=52; rect(t,x0-2,6,x0+w+2,54,WOOD[1]); rect(t,x0-2,6,x0+w+2,8,WOOD[4]); rect(t,x0-2,8,x0,54,WOOD[3])
        for j in range(4):
            for i in range(4):
                x,y=x0+1+i*13,10+j*10; rect(t,x,y,x+11,y+8,H('1d1430'))
                if q.rand()<.8: [RD.letter(t,x+1+q.randint(0,2),y+7-a*2-3,q.rand()<.4,8,4,1,0) for a in range(q.randint(1,4))]
        rect(t,x0-2,53,x0+w+2,56,WOOD[0])
    rect(t,mid-24,4,mid+24,56,KK.BL[1]); rect(t,mid-21,7,mid+21,56,KK.BL[3]); rect(t,mid-18,10,mid+18,56,H('150e26'))
    for i in range(6): rect(t,mid-18+i,55-i*7,mid+18-i,56-i*7+1,mix(np.array(KK.BL[2],float),(20,14,40),i/7).astype(int))
    for y in range(56,68): t[y,:,:3]=(t[y,:,:3]*(.55+(y-56)*.035)).astype(np.uint8)
    for _ in range(150): x,y=q.randint(14,WD-24),q.randint(72,HG-14); d=np.hypot((x-mid)/(WD/2),(y-180)/110); q.rand()<d and RD.letter(t,x,y,q.rand()<.5,q.randint(7,10),q.randint(4,6),q.randint(1,4),q.uniform(-.4,.4))
    f=t[...,:3].astype(float)*np.array((.92,.80,.82)); yy,xx=np.mgrid[0:HG,0:WD]; B=F.bayer(HG,WD)
    for x,y,r,a in((mid-34,30,110,.5),(mid+34,30,110,.5),(40,120,70,.2),(WD-40,120,70,.2)): v=np.floor(np.clip(1-np.hypot((xx-x)/r,(yy-y)/r),0,1)*a*6+B*.9)/6; f+=v[...,None]*np.array((255,150,70))
    t[...,:3]=np.clip(f,0,255).astype(np.uint8); R=Room('LostLetters','lost_letters','The Room of Lost Letters',t,'music_keep','0.98, 0.92, 0.8, 1, 0.9, 0.82, 0.78, 1, 1, 0.9, 0.7, 1',34)
    for x in(mid-34,mid+34): fr=[KK.walltorch(k) for k in range(4)]; R.inst(f'Torch{x}','res://scenes/props/keep/walltorch.tscn',x,58)
    for i,(w,h,s,x,y) in enumerate(((86,42,1,34,116),(80,40,2,WD-32,122),(110,46,3,42,HG-6),(104,44,4,WD-40,HG-8),(56,22,5,112,84),(60,24,6,WD-112,86),(48,16,7,20,196),(50,18,8,WD-22,204),(90,20,9,mid-70,HG-2),(84,18,10,mid+76,HG-2))): R.thing(f'heap_{i}',Q.heap(w,h,s),x,y,.78,16)
    R.wall(0,0,mid-18,60); R.wall(mid+18,0,WD,60); R.wall(mid-18,0,mid+18,34); R.wall(0,0,6,HG); R.wall(WD-6,0,WD,HG); R.wall(0,HG-10,WD,HG); R.mark('Stairs',mid,66); R.mark('BossStart',mid,108); R.mark('BossSpot',mid,188); R.mark('BlockSpot',mid,60)
    R.look('ShelfText',70,66,'ll_shelf','Look at the shelves','Every letter is sorted. Not by name. By how sad it is.'); R.look('ShelfText2',WD-80,66,'ll_shelf2','Look at the shelves','"Happy ones." There are eleven. The paper is soft at the corners from being read.'); R.look('HeapText',120,96,'ll_heap','Look at the letters','Every one was opened with a clean cut, and folded back exactly the way it was.')
    R.end(mid,72)
# ---------------------------------------------------------------- the cold floor under the factory
def cold():
    WD,HG=430,290; t=cv(WD,HG); pv=KK.paving(); n=pv.shape[0]
    for y in range(0,HG,n):
        for x in range(0,WD,n): c=pv[:min(n,HG-y),:min(n,WD-x)]; t[y:y+n,x:x+n,:3]=c; t[y:y+n,x:x+n,3]=255
    KK.bricks(t,0,0,WD,64,9,18,9,1); g=(t[...,:3]@np.array((.3,.59,.11)))[...,None]; t[...,:3]=np.clip(g*np.array((.44,.50,.66)),0,255).astype(np.uint8); q=rnd(6); mid=WD//2; ICE=ramp('3b4f7a','5f86ac','96c4d8','d2eef4','ffffff')
    for y in(12,24): rect(t,0,y,WD,y+7,IRON[1]); rect(t,0,y,WD,y+1,IRON[3]); rect(t,0,y+6,WD,y+7,IRON[0]); [rect(t,x,y-1,x+5,y+8,IRON[2]) for x in range(20+y,WD,56)]
    for x in range(4,WD,7):                                               # icicles on the pipes
        h=q.randint(2,15) if q.rand()<.75 else 0; [rect(t,x+(j>h*.6),31+j,x+(3 if j<h*.35 else 2),32+j,ICE[1+min(2,j*3//max(1,h))]) for j in range(h)]
    for x0 in(38,122,WD-158,WD-74):                                      # rows of ovens that went out
        rect(t,x0-4,30,x0+40,64,KK.BL[1]); rect(t,x0,36,x0+36,64,IRON[1]); rect(t,x0,36,x0+36,38,IRON[3]); rect(t,x0+5,42,x0+31,60,IRON[0]); [rect(t,x0+7+k*6,42,x0+9+k*6,60,IRON[2]) for k in range(4)]; [dot(t,x0+q.randint(6,30),q.randint(54,59),ICE[2]) for _ in range(9)]
    rect(t,mid-20,8,mid+20,64,WOOD[1]); rect(t,mid-17,11,mid+17,64,H('120e20')); [rect(t,mid-17,60-i*7,mid+17,62-i*7,IRON[2 if i<4 else 1]) for i in range(7)]
    for y in range(64,76): t[y,:,:3]=(t[y,:,:3]*(.55+(y-64)*.035)).astype(np.uint8)
    fz=cv2.resize(q.rand(HG//22+2,WD//22+2).astype(np.float32),(WD,HG),interpolation=cv2.INTER_CUBIC)+q.rand(HG,WD)*.16; yy,xx=np.mgrid[0:HG,0:WD]; edge=np.hypot((xx-mid)/(WD/2),(yy-170)/130); fr=(fz+edge*.55>1.12)&(yy>76); t[fr,:3]=mix(t[fr,:3].astype(float),ICE[2],.40).astype(np.uint8); fr2=(fz+edge*.55>1.30)&(yy>76); t[fr2,:3]=mix(t[fr2,:3].astype(float),ICE[3],.45).astype(np.uint8)
    f=t[...,:3].astype(float); B=F.bayer(HG,WD); v=np.floor(np.clip(1-np.hypot((xx-mid)/90.,(yy-60)/80.),0,1)*.4*6+B*.9)/6; f+=v[...,None]*np.array((255,170,90)); t[...,:3]=np.clip(f,0,255).astype(np.uint8)
    R=Room('ColdFloor','cold_floor','The Cold Floor',t,'music_factory','0.85, 0.95, 1, 1, 0.7, 0.85, 1, 1, 1, 1, 1, 1',60)
    cab=RM.drawers(); R.thing('cabinet',cab,WD-46,HG-34,.9,14); R.thing('cold_shelf',RM.shelf(5),40,92,.9,8); R.thing('cold_shelf',RM.shelf(5),WD-40,92,.9,8)
    for x,y in((26,HG-20),(44,HG-14),(30,150),(WD-24,160)): R.thing('cold_crate',crate(16),x,y,.9,9)
    R.wall(0,0,mid-17,66); R.wall(mid+17,0,WD,66); R.wall(mid-17,0,mid+17,38); R.wall(0,0,4,HG); R.wall(WD-4,0,WD,HG); R.wall(0,HG-6,WD,HG); R.mark('Stairs',mid,74); R.mark('FurnaceSpot',mid,186); R.mark('CabinetSpot',WD-46,HG-26)
    R.look('OvenText',56,74,'cf_oven','Look at the oven','Stone cold. Somebody wrote a name on every door. All of the names are crossed out, and all of them are written in again.'); R.end(mid,80)
house(); letters(); cold()
