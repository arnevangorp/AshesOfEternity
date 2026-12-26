"""Makes every picture of the website out of the files of the game. Run again after the game changed:  python build_site_assets.py
Writes ../../Website/assets and ../../Website/data/sprites.js. The big maps are made from pictures of the levels (folder MAPS, see take_maps.gd)."""
import os,re,sys,json,glob,shutil,math
import numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.join(H,'..','..','Game'); A=os.path.join(G,'assets'); W=os.path.join(H,'..','..','Website'); O=os.path.join(W,'assets')
MAPS=sys.argv[1] if len(sys.argv)>1 else os.path.join(H,'maps')
def out(p): p=os.path.join(O,p); os.makedirs(os.path.dirname(p),exist_ok=True); return p
def im(p): return Image.open(os.path.join(A,p)).convert('RGBA')
def ramp(a,stops,vals): l=(a[...,:3]*[.3,.59,.11]).sum(-1); return np.stack([np.interp(l,vals,[int(s[i:i+2],16) for s in stops]) for i in(0,2,4)],-1)
def lay(c,i,x,y):
    x,y=int(round(x)),int(round(y)); b=(max(0,-x),max(0,-y),min(i.width,c.width-x),min(i.height,c.height-y))
    if b[2]>b[0] and b[3]>b[1]: c.alpha_composite(i.crop(b),(max(0,x),max(0,y)))
def hero():
    """the layers of the start screen"""
    for n in('sky','lands','mist','arch','front','title'): shutil.copy(os.path.join(A,f'ui/menu/{n}.png'),out(f'hero/night/{n}.png'))
    shutil.copy(os.path.join(A,'ui/menu/traveler.png'),out('hero/traveler.png'))
    c=Image.new('RGBA',(320,180))      # one flat picture, for sharing links and behind the game
    for n,x,y in(('sky',-20,-6),('lands',-30,29),('traveler',62,54),('front',-20,76),('arch',-5,-10)):
        i=im('ui/menu/traveler.png').crop((0,0,170,130)) if n=='traveler' else Image.open(out(f'hero/night/{n}.png')); lay(c,i,x,y)
    c.save(out('hero/poster_night.png')); lay(c,Image.open(out('hero/night/title.png')),128,16); c.resize((1280,720),0).convert('RGB').save(out('share.jpg'),quality=88)
SPR={}
def frames(tres,name):
    s=open(tres).read(); reg={m[1]:tuple(int(float(v)) for v in m[2].split(',')) for m in re.finditer(r'id="(f[\d_]+)"\]\s*atlas = .*?\s*region = Rect2\(([^)]*)\)',s)}
    for b in re.split(r'\}, \{\n"frames"',s[s.index('animations'):]):
        m=re.search(r'"name": &"([^"]+)",\s*"speed": ([\d.]+)',b)
        if m and m[1]==name: return [reg[x] for x in re.findall(r'SubResource\("(f[\d_]+)"\)',b)],float(m[2])
    raise KeyError(name)
def strip(key,folder,name,anim='idle_down',px=2):
    d=os.path.join(A,'characters',folder); R,fps=frames(os.path.join(d,name+'_frames.tres'),anim); s=Image.open(os.path.join(d,name+'.png')).convert('RGBA'); F=[s.crop((x,y,x+w,y+h)) for x,y,w,h in R]
    u=np.max([np.array(f)[...,3] for f in F],0); ys,xs=np.where(u>0); b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); w,h=b[2]-b[0],b[3]-b[1]; o=Image.new('RGBA',(w*len(F),h)); [o.paste(f.crop(b),(i*w,0)) for i,f in enumerate(F)]; o.save(out(f'sprites/{key}.png')); SPR[key]=[len(F),int(w),int(h),fps,px]
def actor(key,folder,name,anims,px):
    """one figure with several movements in one picture; every frame keeps the same place for the feet. ACT[key] = [w, h, foot, px, {movement: [row, frames, fps, repeat]}]"""
    d=os.path.join(A,'characters',folder); sheet=Image.open(os.path.join(d,name+'.png')).convert('RGBA'); t=open(os.path.join(d,name+'_frames.tres')).read(); rows=[]
    for a in anims: R,fps=frames(os.path.join(d,name+'_frames.tres'),a); rows.append((a,[sheet.crop((x,y,x+w,y+h)) for x,y,w,h in R],fps))
    u=np.max([np.array(f)[...,3] for _,F,_ in rows for f in F],0); ys,xs=np.where(u>0); W0=rows[0][1][0].width; half=int(max(W0/2-xs.min(),xs.max()+1-W0/2)); x0,x1=int(W0/2-half),int(W0/2+half); y0,y1=int(ys.min()),int(ys.max()+1); foot=int(np.where(np.array(rows[0][1][0])[...,3].any(1))[0][-1]+1-y0)
    w,h=x1-x0,y1-y0; o=Image.new('RGBA',(w*max(len(F) for _,F,_ in rows),h*len(rows))); m={}
    for j,(a,F,fps) in enumerate(rows):
        for i,f in enumerate(F): g=Image.new('RGBA',(w,h)); lay(g,f,-x0,-y0); o.paste(g,(i*w,j*h))
        m[a.replace('_right','').replace('_side','')]=[j,len(F),fps,a.startswith(('idle','walk','run','talk'))]
    o.save(out(f'sprites/act_{key}.png')); ACT[key]=[w,h,foot,px,m]
ACT={}
def actors():
    actor('traveler','player','player',['idle_right','walk_right','run_right','attack_right'],1)
    actor('ogre','enemies/ogre_raider','ogre_raider',['idle_right','walk_right','hurt_right','down_right'],2)
    actor('brute','enemies/ogre_brute','ogre_brute',['idle_right','walk_right','hurt_right','down_right'],2)
    for k,n in dict(chief='npc_chief',elder='npc_elder_woman',runaway='npc_runaway',grandmother='npc_grandmother',miller='npc_miller',weaver='npc_weaver',boatman='npc_boatman',old_man='npc_old_man').items(): actor(k,'npcs/'+n,n,['idle_side','talk_side'],1)
    strip('wisp','enemies/lost_wisp','lost_wisp',re.findall(r'"name": &"([^"]+)"',open(os.path.join(A,'characters/enemies/lost_wisp/lost_wisp_frames.tres')).read())[0])
def world():
    """what the ground of the pages is painted with (js/world.js): tiles, everything that stands on it, and moving things"""
    E='environment/'; T=dict(grass='village/terrain_grass',path='village/terrain_path',water='village/terrain_water',woods='village/terrain_woods',land='ruins/terrain_land',cliff='ruins/terrain_cliff',road='lily/terrain_road',earth='field/terrain_earth',floor='keep/terrain_floor',wall='keep/terrain_wall')
    for k,p in T.items(): i=im(E+p+'.png'); i.resize((i.width//2,i.height//2),0).save(out(f'world/{k}.webp'),lossless=True,quality=100,method=6)
    N=dict(village='barrel barricade_a bench bush_1 bush_2 bush_3 cabbage carrot cart crate fence fence_short flowers_1 flowers_2 flowers_3 flowers_4 flowers_5 flowers_6 hay hay_small house_awning house_blue house_cottage house_gable house_long house_small laundry leaf_1 leaf_2 leaf_3 leaf_4 lilac_1 lilac_2 lilac_3 log logs_big mill pebble_1 pebble_2 pebble_3 pebble_4 pebble_5 pebble_6 pine_1 pine_2 pine_3 pine_4 pine_5 pine_s1 pine_s2 pine_s3 pot reeds_1 reeds_2 rock_a rock_b rock_c rock_d rock_small rock_big rock_tall scarecrow sheep sign stool stump trellis well woodpile',
      ruins='blocks_a blocks_b blocks_c blocks_d blocks_e column_a column_b column_c column_d pillar_a pillar_d wall_a wall_c wall_d runestone arch_small',field='bigsword blade_a blade_b helmets shield_a shield_b spear_a spear_b spear_c tomb_b tomb_d tornbanner_a tornbanner_b tornbanner_c wheel',
      lily='deadtree lilydisc signpillar_b',camp='boat goldkey grass_0 grass_1 grass_2 grass_3 hut_a flagpole weaponrack menhir',cave='lilies_a lilies_b goldpile_a crystal_a crystal_b',fort='hornbanner cypress_a cypress_b horntower_a horntower_b anvil bench2 stoneogre_a hedge_a',keep='battlement battlement_b flag stub_a stub_b',palace='sack_a sack_b cratepile_a armorrow',front='lampost')
    P={}
    for d,l in N.items():
        for n in l.split():
            i=im(f'{E}{d}/{n}.png'); P[n]=i.crop(i.getbbox()) if n in('goldkey','helmets') else i
    for n in 'sword_basic hand_axe_a battle_axe mace stone_maul sword_earth greatsword_earth war_hammer greatsword halberd spear scythe'.split(): i=im(f'weapons/{n}.png'); P[n]=i.crop(i.getbbox())
    for i in(1,2,3,4,5): c=im(f'maps/cloud_{i}.png'); P[f'cloud_{i}']=c.crop(c.getbbox())
    P['potion_health'],P['potion_mana']=[im(f'items/potion_{k}.png').crop(im(f'items/potion_{k}.png').getbbox()) for k in('health','mana')]
    x=y=r=0; pos={}; SW=1024
    for n,i in sorted(P.items(),key=lambda a:-a[1].height):
        if x+i.width>SW: x,y,r=0,y+r+1,0
        pos[n]=[x,y,i.width,i.height]; x+=i.width+1; r=max(r,i.height)
    o=Image.new('RGBA',(SW,y+r)); [o.paste(P[n],tuple(v[:2])) for n,v in pos.items()]; o.save(out('world/things.webp'),lossless=True,quality=100,method=6); print('things',o.size,len(P))
    M={}
    for k,(p,n,fps) in dict(fall=('camp/fall_1',6,9),fire=('camp/cookfire',4,8),torch=('keep/torch',4,8),sails=('village/mill_sails',6,3),fountain=('fort/fountain',6,8)).items(): i=im(f'{E}{p}.png'); i.save(out(f'world/m_{k}.png')); M[k]=[n,i.width//n,i.height,fps]
    open(os.path.join(W,'data/world.js'),'w').write('// Made by Tools/website/build_site_assets.py. THINGS: place in assets/world/things.webp [x, y, width, height]. MOVING: [frames, width, height, frames per second]. ACTORS: [width, height, feet, size of a pixel, {movement: [row, frames, frames per second, repeat]}]\nwindow.THINGS = '+json.dumps(pos,separators=(',',':'))+';\nwindow.MOVING = '+json.dumps(M)+';\nwindow.ACTORS = '+json.dumps(ACT,default=int)+';\n')
def sprites():
    for k,n in dict(ogre_raider='ogre_raider',ogre_brute='ogre_brute',ogre_palace='ogre_palace',vargun='warden',morr='throne_keeper',gorath='king',gorath_burning='king_burning',sleeping_knight='lily_knight').items(): strip(k,'enemies/'+n,n)
    for k,n in dict(chief='npc_chief',elder='npc_elder_woman',runaway='npc_runaway',grandmother='npc_grandmother',miller='npc_miller',smith='npc_smith',boatman='npc_boatman',weaver='npc_weaver',miners_daughter='npc_miner_c',old_miner='npc_miner_b',sergeant='npc_fallen_a',captain='npc_soldier_b',counting_man='npc_miner_c',old_servant='npc_old_man',bread_woman='npc_grandmother',singer='npc_weaver',mother='npc_young_woman').items():
        a=open(os.path.join(A,'characters/npcs',n,n+'_frames.tres')).read(); an=re.findall(r'"name": &"([^"]+)"',a); strip(k,'npcs/'+n,n,'idle_down' if 'idle_down' in an else an[0],1)
    for k,n in dict(traveler='player',ironfang_armor='player_ironfang',lily_cloak='player_lily',kings_cloak='player_king').items(): strip(k,n,'player',px=1)
    # version 0.18: the village, the missions after the King
    for n in 'bram wenna pip corvin nonna emil fennick quill vane osmund twins maribel hesta dov nyx innkeeper marla old_man'.split(): strip(n,f'npcs/npc_{n}',f'npc_{n}','idle_side',1)
    for k,n in dict(lost_wisp='lost_wisp',hollow_wanderer='hollow_wanderer',spectral_guardian='spectral_guardian',paladin_recruit='paladin_recruit_simple',halo_sentinel='halo_sentinel_simple',radiant_knight='radiant_knight_simple',eternal_sentinel='eternal_sentinel_simple').items(): strip(k,'enemies/'+n,n,'idle_side',2 if n.endswith('simple') else 1)
    strip('wanderer_garb','player_wanderer','player',px=1); unknown()
    for k in('walk_right','run_right'): strip('traveler_'+k,'player','player',k,1)
    for n in 'sword_basic hand_axe_a hand_axe_b battle_axe mace stone_maul sword_earth greatsword_earth war_hammer greatsword halberd spear scythe bow_wood star_asleep'.split():
        i=im(f'weapons/{n}.png'); i.crop(i.getbbox()).save(out(f'weapons/{n}.png'))
    a,b=[Image.open(out(f'weapons/hand_axe_{c}.png')) for c in 'ab']; c=Image.new('RGBA',(a.width+b.width+3,max(a.height,b.height))); c.alpha_composite(a,(0,c.height-a.height)); c.alpha_composite(b,(a.width+3,c.height-b.height)); c.save(out('weapons/hand_axes.png'))
    s=im('weapons/spear.png'); strip('ogre_spear','enemies/ogre_raider','ogre_raider')
    for k,p in dict(potion_health='items/potion_health.png',potion_mana='items/potion_mana.png').items(): i=im(p); i.crop(i.getbbox()).save(out(f'icons/{k}.png'))
    f=im('intro/4_flask.png'); w=f.width//4; F=[f.crop((i*w,0,i*w+w,f.height)) for i in range(4)]; b=f.crop((0,0,w,f.height)).getbbox(); o=Image.new('RGBA',((b[2]-b[0])*4,b[3]-b[1])); [o.paste(x.crop(b),(i*(b[2]-b[0]),0)) for i,x in enumerate(F)]; o.save(out('sprites/golden_potion.png')); SPR['golden_potion']=[4,b[2]-b[0],b[3]-b[1],6,2]
    f=im('intro/10_lily.png'); w=f.width//4; F=[f.crop((i*w,0,i*w+w,f.height)) for i in range(4)]; u=np.max([np.array(x)[...,3] for x in F],0); ys,xs=np.where(u>40); b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); o=Image.new('RGBA',((b[2]-b[0])*4,b[3]-b[1])); [o.paste(x.crop(b),(i*(b[2]-b[0]),0)) for i,x in enumerate(F)]; o.save(out('sprites/lily.png')); SPR['lily']=[4,b[2]-b[0],b[3]-b[1],3,2]
def unknown():
    """the old wanderer: nobody remembers his face. The shape of the player, and a question mark"""
    n,w,h,fps,px=SPR['traveler']; a=np.array(Image.open(out('sprites/traveler.png'))); on=a[...,3]>0; o=np.zeros_like(a); Y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]; p=np.pad(on,1); inner=on&p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]
    for i in range(n):      # the frames lie next to each other: the edge of a frame is an edge of the figure too
        inner[:,i*w]=False; inner[:,i*w+w-1]=False
    for k,c in enumerate(((58,46,84),(46,36,70),(36,28,57))): o[inner&(Y*3//h==k)]=(*c,255)
    o[on&~inner]=(164,144,206,255); Q=['.#####.','##...##','##...##','.....##','....##.','...##..','...##..','.......','...##..','...##..']; top=np.where(on[:,:w].any(1))[0][0]
    for i in range(n):
        y0=int(np.where(on[:,i*w:i*w+w].any(1))[0][0])-top+int(h*.42); x0=i*w+int(round(np.where(on[:16,i*w:i*w+w])[1].mean()))-3
        for y,r in enumerate(Q):
            for x,c in enumerate(r):
                if c=='#': o[y0+y,x0+x]=(255,213,119,255) if y<5 else (226,168,86,255)
    Image.fromarray(o).save(out('sprites/old_wanderer.png')); SPR['old_wanderer']=[n,w,h,fps,px]
def bar():
    """the loading bar is the bar of the game (third plate of the hud): empty frame and what fills it"""
    f=im('ui/hud/hud_t3.png'); l=im('ui/hud/hud_t3_health.png'); b=f.crop((0,0,f.width,30)).getbbox(); f.crop(b).save(out('icons/bar.png')); l.crop(b).save(out('icons/bar_fill.png')); x=l.getbbox(); print('bar',b,'fill from',x[0]-b[0],'to',x[2]-b[0],'of',b[2]-b[0])
def film():
    """five moments of the opening film, put together from its layers"""
    V=(320,138); L=dict(walk=[('1_sky',-28,-9),('1_far',-29,-19),('1_land',-60,31),('1_walk',18,-20,4),('1_front',-60,86)],potion=[('4_window',-30,-8),('4_rays',-30,-8,4),('4_pillars',-30,-8),('4_altar',-30,-6),('4_flask',128,14,4),('4_crowd',-70,50)],kill=[('6_sky',-50,-14),('6_death',97,-31),('6_hill',-24,66),('6_figure',24,8,4)],nobody=[('8_sky',-60,-14),('8_ruins',-60,-14),('8_far',-74,-6),('8_tree',198,-30),('8_people',-120,12)],traveler=[('9_sky',-40,-28),('9_isles',-40,-28),('9_cliff',-33,44),('9_traveler',-13,-28,6)])
    for k,l in L.items():
        c=Image.new('RGBA',V,(20,16,30,255))
        for n,x,y,*f in l: i=im(f'intro/{n}.png'); i=i.crop((0,0,i.width//f[0],i.height)) if f else i; lay(c,i,x,y)
        c.convert('RGB').resize((640,276),0).save(out(f'film/{k}.webp'),lossless=True)
def maps():
    M=json.load(open(os.path.join(G,'data/world.json'))); w=im('maps/world.png'); w.crop((0,0,240,180)).save(out('maps/island.png')); c=w.copy()
    for row in M['islands'][1:]:
        if not row.get('hidden'): lay(c,im(f"maps/closed_{row['id']}.png"),*row['closed'])
        for k,x,y in row['clouds']: lay(c,im(f'maps/cloud_{int(k)}.png'),x,y)
    for k,x,y in M['sea_clouds']: lay(c,im(f'maps/cloud_{int(k)}.png'),x,y)
    c.convert('RGB').save(out('maps/world.webp'),lossless=True); im('maps/stones.png').save(out('maps/stones.png'))
    for f in sorted(glob.glob(MAPS+'/*.png')):
        n=os.path.basename(f)[:-4]; i=Image.open(f).convert('RGB'); i.save(out(f'places/{n}.webp'),quality=90,method=6)
    print({n['id']:n['pos'] for n in M['islands'][0]['nodes']})
def small():
    """little pictures of the places for the list of the codex, around the point `at` in data/codex.js"""
    for m in re.finditer(r'map: "(\w+)", at: \[(\d+), (\d+)\]',open(os.path.join(W,'data/codex.js')).read()): x,y=int(m[2]),int(m[3]); Image.open(out(f'places/{m[1]}.webp')).crop((x-72,y-72,x+72,y+72)).resize((48,48),Image.LANCZOS).save(out(f'places/small/{m[1]}.webp'),quality=92)
def fonts():
    from fontTools.ttLib import TTFont
    for s,d in(('heading_im_fell_english_sc','im-fell-english-sc'),('body_jersey15','jersey-15')): f=TTFont(os.path.join(A,'fonts',s+'.ttf')); f.flavor='woff2'; f.save(out(f'fonts/{d}.woff2'))
os.makedirs(os.path.join(W,'data'),exist_ok=True); hero(); sprites(); actors(); world(); bar(); film(); maps(); small(); fonts()
open(os.path.join(W,'data/sprites.js'),'w').write('// Made by Tools/website/build_site_assets.py: moving pictures. name: [frames, width, height, frames per second, how much bigger one pixel is]\nwindow.SPRITES = '+json.dumps(SPR,default=int).replace('], ','],\n  ')+';\n'); print(len(SPR),'sprites')
