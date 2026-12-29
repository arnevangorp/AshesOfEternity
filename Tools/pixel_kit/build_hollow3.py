"""Third island, the secret of level 1: the room with the first star (design_hollow3.py) and the cosmos in it, where Vorath waits. Two places far apart in one scene, scenes/world/hollow_star.tscn.
Pictures go to assets/environment/hollowstar. python3 build_hollow3.py"""
import design_hollow3 as D3; from design_hollow3 import *; from place_scene import Scene,Ve,X2,TX,PS,SC,J,WS,GAME
DIR='assets/environment/hollowstar'; os.makedirs(f'{GAME}/{DIR}',exist_ok=True); IM=lambda n,o:Image.fromarray(o).save(f'{GAME}/{DIR}/{n}.png'); R_='res://'+DIR+'/'
def star(k,n=12):
    """one picture of the star without its glow: two thin rings that turn, and the star in front of them"""
    s,r=100,26; o=np.zeros((s,s,4),np.uint8); Y,X=np.mgrid[0:s,0:s]-49.5; t=k/n*math.pi
    for a,b,q in((1.7,.52,.5),(1.35,.36,-.6)): u=X*math.cos(q+t)+Y*math.sin(q+t); v=-X*math.sin(q+t)+Y*math.cos(q+t); m=np.abs(np.hypot(u/(r*a),v/(r*b))-1)<.06; o[m]=(*STAR[2],255)
    u,v=np.abs(X),np.abs(Y); p=1+.05*math.sin(k/n*2*math.pi); s_=(u/(r*1.5*p))**.62+(v/(r*1.5*p))**.62; [o.__setitem__(s_<k_,(*c,255)) for k_,c in((1.,STAR[1]),(.80,STAR[2]),(.60,STAR[3]),(.42,STAR[4]))]; return o
def cosmos(w,h,seed,second=False):
    """sky above and below, clouds of colour, and far down in the middle the thing that swallows light"""
    c=dict(base='0a0820',a='3a1c74',b='8a3cc0',t='1c5a80',g='b060f0',e='8a70a0') if not second else dict(base='120622',a='5c1a78',b='e058b8',t='3a2a9a',g='ff8ad8',e='e0a0c0'); hx=lambda s:np.array(H(s),float)[:3]
    Y,X=np.mgrid[0:h,0:w].astype(float); B=F.bayer(h,w); n=F.fbm(h,w,90,seed)*.6+F.fbm(h,w,34,seed+1)*.4; n2=F.fbm(h,w,70,seed+7)*.7+F.fbm(h,w,20,seed+8)*.3; q=lambda v,k:np.floor(np.clip(v,0,1)*k+B*.95)/k; o=np.zeros((h,w,3)); o[:]=hx(c['base'])
    o+=q((n-.42)*2.4,5)[...,None]*(hx(c['a'])-hx(c['base'])); o+=q((n-.58)*3.2,4)[...,None]*(hx(c['b'])-hx(c['a']))*.8; o+=q((n2-.56)*2.8,4)[...,None]*(hx(c['t'])-hx(c['base']))*.8
    cx,cy=w/2,CY; d=np.hypot((X-cx)/118.,(Y-cy)/62.); a=np.arctan2((Y-cy)/62.,(X-cx)/118.)
    for r0,k in((1.,1.),(1.42,.45),(1.95,.28)): g=np.exp(-((d-r0-.10*np.sin(a*2+r0*4))/.12)**2)*(.6+.4*np.sin(a*3+d*9)); o+=(q(g,6)*k)[...,None]*(hx(c['g'])*.46-hx('10061e'))
    g=np.exp(-((d-1.0)/.035)**2); o+=q(g,4)[...,None]*hx(c['e'])*.5; o*=np.where(d<.86,.14+.5*q((d-.55)*2.4,4),1.)[...,None]
    dd=np.hypot((X-cx)/270.,(Y-cy)/153.); o*=(1-.26*q(np.clip((1.02-dd)*9,0,1),3)*(d>1.1))[...,None]; o*=np.where(dd>1.02,1.18,1.)[...,None]      # where you stand it is a little darker, so that you see everybody
    r=np.random.RandomState(seed)
    for i in range(int(w*h/420)):
        x,y=r.randint(w),r.randint(h); k=[hx('ffffff'),hx('c8a8ff'),hx('8fe0f0')][r.randint(3)]; f=(.45+.55*r.rand())*(.55 if dd[y,x]<1.02 else 1.); o[y,x]=np.maximum(o[y,x],k*f)
        if r.rand()<.07: [o.__setitem__((min(h-1,max(0,y+j)),min(w-1,max(0,x+i_))),k*f*.6) for i_,j in((1,0),(-1,0),(0,1),(0,-1))]
    return np.clip(o,0,255).astype(np.uint8)
def stone():
    """a piece of a broken sky: you stand behind it when the black sun burns"""
    w,h=40,46; Y,X=np.mgrid[0:h,0:w].astype(float); r=np.random.RandomState(7); a=np.arctan2(Y-24,X-20); n=np.interp(a,np.linspace(-math.pi,math.pi,12),np.r_[k:=r.uniform(.82,1.08,11),k[0]]); d=np.hypot((X-20)/18.,(Y-24)/21.)/n; m=d<1; C=[H(c)[:3] for c in('141030','241c4c','3a2e6e','56489a','8a7cc8','d8ccf4')]
    P=[(r.uniform(2,38),r.uniform(2,44)) for _ in range(11)]; cell=np.argmin([np.hypot(X-x,(Y-y)*1.1) for x,y in P],0); lv=2.4-(Y-20)*.075-(X-20)*.03+np.array([r.uniform(-.8,.8) for _ in P])[cell]+(F.bayer(h,w)-.5)*.5; o=np.zeros((h,w,4),np.uint8); o[...,:3]=np.array(C)[np.clip(np.round(lv),0,4).astype(int)]; e=m&~np.roll(m,1,0); o[e,:3]=C[5]; e=m&(np.roll(m,1,0))&~np.roll(m,2,0); o[e,:3]=C[4]; k=(cell!=np.roll(cell,1,0))|(cell!=np.roll(cell,1,1)); o[k&m&(Y>8),:3]=C[0]
    o[...,3]=m*255; o[~m]=0; return o
CW,CH,CY=760,500,268                                     # the cosmos in pixels of 2, and the height of its middle
AT=(9000,1000)                                           # where that middle lies in the scene
if __name__=='__main__':
    IM('stone',stone()); IM('room',room()[...,:3]); IM('room_dark',room(1.,False)[...,:3]); IM('star',np.concatenate([star(k) for k in range(12)],1)); IM('cosmos',cosmos(CW,CH,3)); IM('cosmos_2',cosmos(CW,CH,12,True))
    s=Scene(); PX_,PY_=W*2,Hh*2; ex=s.e; cx=W; N=s.n
    N('HollowStar','Node2D',None,script=ex(SC,WS+'level.gd'),level_id=J('hollow_secret'),level_name=J('The First Star'),level_size=f'Vector2i({PX_}, {PY_})',music=J(''),fixed_weather=J('none'))
    N('Ground','Node2D',z_index=-20); N('Room','Sprite2D',parent='Ground',texture=ex(TX,R_+'room.png'),centered='false',scale=X2); N('RoomDark','Sprite2D',parent='Ground',texture=ex(TX,R_+'room_dark.png'),centered='false',scale=X2,modulate='Color(1, 1, 1, 0)')
    N('Decals','Node2D',z_index=-10); N('Walls','StaticBody2D',collision_layer=1,collision_mask=0); N('World','Node2D',y_sort_enabled='true')
    B=[(cx,250,PX_,532),(86,PY_/2,172,PY_),(PX_-86,PY_/2,172,PY_),(cx,PY_-6,PX_,12),(cx,634,232,124)]                        # the wall behind, left, right, below, the altar
    B+=[(cx+x*2,y*2-8,a,16) for x,y,a in((-150,361,72),(148,361,72),(-262,300,22),(262,300,22),(-251,474,46),(236,476,22))]     # the candles
    B+=[(cx+sg*(330-i*30)*2,(530+i*10)*2+10,72,24) for sg in(-1,1) for i in range(4)]                                           # the floor gets narrower below
    for i,(x,y,w,h) in enumerate(B): N('Wall%d'%(i+1),'CollisionShape2D',parent='Walls',position=Ve(round(x),round(y)),shape=s.r('RectangleShape2D',size=Ve(round(w),round(h))))
    N('BossStart','Marker2D',parent='World',position=Ve(cx,860)); N('DoorSpot','Marker2D',parent='World',position=Ve(cx,1040))
    N('Star','Node2D',parent='World',script=ex(SC,WS+'hollow/first_star.gd'),position=Ve(cx,716)); N('PotionLeft',parent='World',inst=ex(PS,'res://scenes/world/pedestal_health.tscn'),position=Ve(cx-330,840)); N('PotionRight',parent='World',inst=ex(PS,'res://scenes/world/pedestal_mana.tscn'),position=Ve(cx+330,840))
    N('Cosmos','Node2D',script=ex(SC,WS+'hollow/cosmos.gd'),position=Ve(*AT)); [N(n,'Sprite2D',parent='Cosmos',texture=ex(TX,R_+f'{p}.png'),scale=X2,position=Ve(0,CH-CY*2),z_index=-15) for n,p in(('First','cosmos'),('Second','cosmos_2'))]
    N('Vorath',parent='World',inst=ex(PS,'res://scenes/actors/hollow/vorath.tscn'),position=Ve(AT[0]+90,AT[1]+20),passive='true')
    N('BossFight','Node',script=ex(SC,WS+'hollow/vorath_fight.gd'),boss='NodePath("../World/Vorath")',star='NodePath("../World/Star")',cosmos='NodePath("../Cosmos")',room_dark='NodePath("../Ground/RoomDark")',talk_id=J('vorath'))
    N('Player',parent='World',inst=ex(PS,'res://scenes/actors/player.tscn'),position=Ve(cx,1030)); N('Petals','Node2D',script=ex(SC,'res://scripts/ui/petals.gd'),count=46,area=Ve(PX_,PY_),z_index=30,colors='PackedColorArray(0.72, 0.62, 0.95, 1, 0.55, 0.95, 0.88, 1, 0.9, 0.8, 1, 1)')
    N('Hud',inst=ex(PS,'res://scenes/ui/hud.tscn')); N('Menus','CanvasLayer',layer=5); N('PauseMenu',parent='Menus',inst=ex(PS,'res://scenes/ui/pause_menu.tscn')); s.save('scenes/world/hollow_star.tscn'); print('hollow_star.tscn',PX_,PY_)
