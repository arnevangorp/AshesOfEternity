"""The pages of volcano level 2 for the owner: maps with the route, the boss, the film."""
import sys,os,pickle; H_=os.path.dirname(os.path.abspath(__file__)); sys.argv=sys.argv[:1]; sys.path[:0]=['/tmp/hold',H_]
from design_secret_pages import *
O='/mnt/user-data/outputs/level2/'; os.makedirs(O,exist_ok=True); SCR=O; V='/home/claude/v/'
def route(src,out,title,sub,lines,marks,W=2400,notes=(),dots=(255,244,214)):
    m=Image.open(V+src).convert('RGB'); f=W/m.width; m=m.resize((W,int(m.height*f)),Image.LANCZOS); d=ImageDraw.Draw(m); Q=lambda x,y:(x*1.9*f,y*1.9*f)
    for r in lines:
        p=[Q(*q) for q in r]; L=[0]; [L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1])) for a,b in zip(p,p[1:])]
        for s in np.arange(0,L[-1],22): x,y=np.interp(s,L,[q[0] for q in p]),np.interp(s,L,[q[1] for q in p]); d.ellipse([x-5,y-5,x+5,y+5],fill=dots,outline=(60,40,66))
    for i,(x,y,t) in enumerate(marks,1):
        X,Y=Q(x,y); w=d.textlength(t,font=JS(30))+58; X=min(max(6,X-w/2),W-w-6); d.rounded_rectangle([X,Y-20,X+w,Y+20],8,fill=(27,22,40),outline=(227,189,127),width=3); d.text((X+12,Y-1),str(i),font=JS(30),fill=GOLD,anchor='lm'); d.text((X+42,Y-1),t,font=JS(30),fill=INK,anchor='lm')
    nh=len(notes)*42+(24 if notes else 0); c=Image.new('RGB',(W,m.height+122+nh),(27,22,40)); c.paste(m,(0,122)); e=ImageDraw.Draw(c); e.text((24,8),title,font=HD(60),fill=GOLD); e.text((26,80),sub,font=JS(30),fill=SOFT)
    for i,t in enumerate(notes): e.text((26,122+m.height+16+i*42),t,font=JS(32),fill=INK)
    c.save(O+out,quality=90); print(out,c.size)
def bosspage():
    B=pickle.load(open(V+'boss.pkl','rb')); FT=pickle.load(open(V+'bossfight.pkl','rb')); S_=pickle.load(open(V+'bossstills.pkl','rb')); W=2100; c,d=frame(W,2050,'The Magma Knight','Your own drawing, with the burning horns, the glowing sword and the torn orange cape of your arena picture. In fine pixels, like Dray and Azrael.'); gh=800; c.paste(ground(W-56,gh,COL,9),(28,150)); base=150+gh-76
    def put_(o,z,cx,foot=208): q=up(o,z); shadow(c,cx,base-z,int(70*z),z); c.paste(q,(int(cx-150*z),int(base-foot*z)),q)
    put_(FT['st0'],4,630); put_(FT['ro0'],4,1390,206); h=up(HERO,4); shadow(c,2010,base-4,96,4); c.paste(h,(2010-h.width//2,base-h.height),h)
    for x,t in((630,'first half'),(1390,'second half: his cape burned and became wings'),(2010,'you')): d.text((x,base+12),t,font=JS(28),fill=INK,anchor='mt')
    y=150+gh+22; w=(W-56-40)//3; T=(('slam','Overhead blow','He lifts the sword with both hands. Three cracks run over the floor and burst one after the other. Stand between them.'),('sweep','Wide sweep','A big half circle in front of him. Step back, or roll through it.'),('ring','The burning rings','He puts the sword in the floor and the old stone rings catch fire: first the outer one, then the inner one. Look which ring glows and stay away from it.'),
       ('roar','Half beaten','First the film of the change. Then the floor is full of cracks with lava, and the outer ring keeps burning, so the arena is smaller.'),('leap','He flies','He goes up in the air and hangs above you. Only his shadow follows you, and then he comes down with the sword.'),('rain','Burning feathers','While he flies, feathers of fire fall out of his wings. First you see the shadow, then the feather. They burn for a moment where they land.'))
    for i,(k,a,t) in enumerate(T):
        im=Image.fromarray(S_[k]); im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); im=im.crop((0,0,w,360)) if im.height>360 and k in('leap',) else im.crop((0,(im.height-360)//2,w,(im.height-360)//2+360)); x=28+i%3*(w+20); yy=y+i//3*530; c.paste(im,(x,yy)); d.text((x+6,yy+366),a,font=HD(38),fill=GOLD); text(d,x+6,yy+414,t,JS(27),w-20,INK,30)
    c.save(O+'4 The Magma Knight.png'); print(c.size)
def film():
    """what you see and hear after the fight"""
    W=1960; pw=950; ph=534; c,d=frame(W,2290,'The film after the fight','Four moving pictures. The words are my first try, change what you want.'); S_=pickle.load(open(V+'bossstills.pkl','rb')); F=lambda n:Image.open(f'{V}film/{n}.png').convert('RGB')
    k=pickle.load(open(V+'bossfight.pkl','rb'))['kn1']; bg=Image.open(V+'a4.png').convert('RGB').crop((1767-160,878-96,1767+160,878+84)); bg=np.array(bg).astype(float); Y,X=np.mgrid[0:180,0:320]; bg=np.clip(bg*(.42+.5*np.clip(1-np.hypot((X-160)/170.,(Y-110)/100.),0,1))[...,None]+np.array((60,16,4))*np.clip(1-np.hypot((X-160)/150.,(Y-130)/70.),0,1)[...,None],0,255).astype(np.uint8); im=Image.fromarray(bg); g=ImageDraw.Draw(im); r=np.random.RandomState(4)
    for j in range(8):
        a=j/8*6.283+.3; p=[(160,142)]; [p.append((p[-1][0]+math.cos(a)*(20+r.randint(8))+r.randint(-5,6),p[-1][1]+math.sin(a)*(10+r.randint(5))+r.randint(-3,4))) for _ in range(9)]; [g.line(p,fill=cc,width=ww) for ww,cc in((5,(122,36,48)),(3,(226,73,31)),(1,(255,214,110)))]
    q=Image.fromarray(k); im.paste(q,(160-150,146-208),q); P=((im,'1  He goes down on one knee. The floor breaks open under his sword.','Magma Knight:  "I was not guarding the door."  ...  "I was holding the mountain down."'),(F('eruption'),'2  The mountain breaks open. The whole sea turns red.','No words. Only the sound.'),(F('shore'),'3  Far away, on the next island. Somebody is standing on the cliff.','Azrael:  "The mountain is awake."  ...  "So there is another one."'),(F('close'),'4  He turns his face to the light. The first time you see him.','Azrael:  "They always get this far."  ...  "Please. Let this be the last one."'))
    y=150
    for i,(im,a,t) in enumerate(P[:3]):
        x=28+(i%2)*(pw+4) if i<2 else 28; yy=y if i<2 else y+ph+130; ww,hh=(pw,ph) if i<2 else (pw,ph); c.paste(im.resize((ww,hh),0),(x,yy)); d.text((x+4,yy+hh+8),a,font=JS(29),fill=GOLD); text(d,x+4,yy+hh+44,t,JS(29),ww-10,INK,34)
    im,a,t=P[3]; x=28+pw+4; yy=y+ph+130; c.paste(im.resize((pw,ph),0),(x,yy)); d.text((x+4,yy+ph+8),a,font=JS(29),fill=GOLD); text(d,x+4,yy+ph+44,t,JS(29),pw-10,INK,34)
    yy=y+2*(ph+130)+6; big=F('close').resize((1280,720),0); c.paste(big.crop((0,0,1280,720)),(28,yy)); X=1336; ty=text(d,X,yy+10,'After this film the door at the top right opens and the lava comes into the arena. Run!',JS(34),580,INK,40)+24; ty=text(d,X,ty,'You see Azrael here before his island opens. He knows about you, but you do not know him yet. When you meet him later, you remember this face.',JS(30),580,SOFT,36)
    c=c.crop((0,0,W,yy+750)); ImageDraw.Draw(c).rectangle([8,8,W-9,yy+741],outline=LINE,width=4); c.save(O+'6 The film.png'); print(c.size)
def change():
    """the film in the middle of the fight"""
    P=pickle.load(open(V+'phasestills.pkl','rb')); W=1960; w=943; h=int(w*292/640); H=150+3*(h+112)+30; c,d=frame(W,H,'The film of the change','In the middle of the fight, when he is half beaten. About nine seconds. "5b Film - the change.gif" shows it moving.')
    T=(('a','1  He goes down on one knee. You think you have won.','"Enough."'),('b','2  The floor breaks open. The lava runs to him, not away from him.','"I was being careful."'),('c','3  He looks up. His horns grow.',''),('d','4  His cape catches fire.',''),('e','5  And then it is not a cape any more.','Lava shoots out of the floor all around him.'),('f','6  The second half begins.',''))
    for i,(k,a,t) in enumerate(T):
        x=28+i%2*(w+18); y=150+i//2*(h+112); im=Image.fromarray(P[k][34:326]).resize((w,h),0); c.paste(im,(x,y)); d.text((x+4,y+h+8),a,font=JS(30),fill=GOLD); t and d.text((x+4,y+h+46),t,font=JS(30),fill=INK)
    c.save(O+'5c Film - the change, in pictures.png'); print(c.size)
def after():
    """what is different on the island when you come back"""
    A=Image.open(V+'a1b.png').convert('RGB'); B_=Image.open(V+'a1.png').convert('RGB'); W=2400; m=A.resize((W,W//2),Image.LANCZOS); box=(2120,640,3020,1090); q=[z.crop(box).resize((1160,580),0) for z in(B_,A)]; H=122+m.height+70+580+110; c=Image.new('RGB',(W,H),(27,22,40)); d=ImageDraw.Draw(c); d.text((24,8),'The island after the eruption',font=HD(60),fill=GOLD); d.text((26,80),'The burnt village, when you come back later. Big rocks fell everywhere, they still glow and smoke, and one house did not make it.',font=JS(30),fill=SOFT); c.paste(m,(0,122)); y=122+m.height+60; d.text((26,y+634),'Rocks also lie on the other places of the island, but never on the road, so you can still go everywhere.',font=JS(30),fill=SOFT)
    for i,(z,t) in enumerate(zip(q,('before','after'))): x=26+i*1188; c.paste(z,(x,y)); d.text((x+4,y-44),t,font=JS(34),fill=INK)
    d.text((26,y+594),'It is the House of Paper Stars. Nobody was at home, luckily. In the ash you find one star that did not burn, with "999" on it.',font=JS(30),fill=INK); c.save(O+'10 The island after the eruption.png'); print(c.size)
if __name__=='__main__':
    for a,b in(('a3','1 Map 1 - the ruins.png'),('a4','3 Map 2 - inside the volcano.png'),('a5','7 Map 3 - the escape.png'),('a6','9 Outside - here level 3 begins.png')): Image.open(f'{V}{a}.png').convert('RGB').save(O+b)
    route('a3.png','2 Map 1 - route.jpg','Map 1: the ruins','No quest, no person to visit. Only: find the key of the volcano.',[[(190,800),(300,800),(460,790),(520,780),(520,620),(440,570),(396,540),(390,380),(410,330),(430,280),(420,190),(360,150)],[(390,370),(500,362),(820,350),(1120,356),(1400,358),(1470,350),(1510,280),(1530,170),(1572,146)]],((190,880,'Start: from the factory'),(356,196,'The key, and a Magma Golem in front of it'),(906,184,'The great hall of the old people'),(1452,900,'Chest: Knight\'s Sword and Shield'),(140,420,'A quiet corner, a potion'),(1560,196,'The gate of the volcano, needs the key')),notes=('The dotted line is the shortest way: the key is at the top left, the gate at the top right.','Only enemies you already have: Ember Spearmen, Ashbound Warriors, Magma Balls, Fire Lizards and one Magma Golem.'))
    route('a5.png','8 Map 3 - route.jpg','Map 3: the escape','The door of the arena is open and the lava comes after you. No enemies, no special armor. Only run.',[[(620,690),(800,700),(960,640),(1050,500),(1120,360),(1280,300),(1460,310),(1580,420),(1650,580),(1780,680),(1960,690),(2110,600),(2200,470),(2320,400),(2400,390)]],((160,130,'The door of the arena'),(330,640,'The lava follows you'),(740,300,'Chest, if you dare'),(1080,240,'Stones fall: look at the shadows'),(1880,270,'Chest, if you dare'),(2400,230,'Out! The level is done')),W=2800,notes=('You can wear what you want. If the lava gets you, you start again at the door.','The way goes left to right, you cannot get lost. The two chests cost time, that is the risk.'))
    bosspage(); film(); change(); after()
