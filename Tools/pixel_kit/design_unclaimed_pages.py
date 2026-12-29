"""The pages of the easter egg mission for the owner: the island, the monster, the people, the staff, the story step by step. python3 design_unclaimed_pages.py [map boss folk staff story gif]"""
import sys; WHAT=sys.argv[1:]; sys.argv=sys.argv[:1]
import unclaimed_scene as S, unclaimed_cut as U, unclaimed_folk as UF, hollow_folk as HF; from design_secret_pages import frame,text,JS,HD,GOLD,INK,SOFT; import design_king_pages as KP,numpy as np,os,json; from PIL import Image,ImageDraw
O='/mnt/user-data/outputs/unclaimed/'; os.makedirs(O,exist_ok=True); KP.O=O; BG=(38,50,84); crop=UF.crop
def pic(c,o,x,y,w): im=(o if isinstance(o,Image.Image) else S.slim(o)); c.paste(im.resize((w,int(w*im.height/im.width)),0),(x,y))
def spr(c,o,cx,base,z): im=Image.fromarray(o).resize((o.shape[1]*z,o.shape[0]*z),0); c.paste(im,(int(cx-im.width/2),base-im.height),im); return im.width
def map_():
    KP.mapped('uncl.png','1 The island - the Forgotten Landing.jpg',2000,1.9,'The Forgotten Landing','Small, and only for this mission. All the little boats that nobody came to get have washed up here.',[(720,940,'You land here'),(400,700,'Boats with people in them'),(520,470,'The staff, in the black'),(850,395,'The monster sleeps here first'),(720,205,'The woman, on the hill')],('First it is quiet: the monster looks like a heap of broken boats. When you walk to the stairs, it stands up.','The black pools are part of the fight. Its arms come out of them.'))
def boss():
    W=2100; pw=(W-56-40)//3; ph=int(pw*9/16); row=ph+150; top=760; c,d=frame(W,150+top+3*row+10,'The Unclaimed','"Nobody Came For Them". Everybody who was sent here, and never met by Death. They grew together, and they carry their boats.'); y=150; d.rectangle([28,y,W-29,y+top-60],fill=BG); base=y+top-92
    G=f'{HF.A}enemies/'; h=crop(HF.frames('player')['idle_down'][0]); im=Image.fromarray(h).resize((h.shape[1]*3,h.shape[0]*3),0); c.paste(im,(170,base-im.height),im); d.text((170+im.width/2,base+6),'you',font=JS(30),fill=SOFT,anchor='mt')
    k=[f for f in os.listdir(G) if f in('king','gorath')]; j=json.load(open(G+'king/king.json')); g=crop(np.array(Image.open(G+'king/king.png').convert('RGBA'))[:j['frame'][1],:j['frame'][0]]); z=6; im=Image.fromarray(g); im=im.resize((im.width*z,im.height*z),0); c.paste(im,(300,base-im.height),im); d.text((300+im.width/2,base+6),'Gorath',font=JS(30),fill=SOFT,anchor='mt'); x=300+im.width+40
    for P,t in((U.POSES['rest'],'The Unclaimed'),(None,None)):
        if P is None: break
        o=U.picture(P)[:U.GY+3]; o=crop(o)[:,::-1]; im=Image.fromarray(o).resize((o.shape[1]*6//1*5//6,o.shape[0]*5),0); im=Image.fromarray(o).resize((o.shape[1]*z,o.shape[0]*z),0)
    if im.height>top-110: f=(top-110)/im.height; im=im.resize((int(im.width*f),int(im.height*f)),0)
    c.paste(im,(x,base-im.height),im); d.text((x+im.width/2,base+6),'The Unclaimed',font=JS(30),fill=GOLD,anchor='mt')
    j=json.load(open(G+'hollow_sentinel/hollow_sentinel.json')); g=crop(np.array(Image.open(G+'hollow_sentinel/hollow_sentinel.png').convert('RGBA'))[:j['frame'][1],:j['frame'][0]]); x+=im.width+50; im=Image.fromarray(g); im=im.resize((im.width*z,im.height*z),0); c.paste(im,(x,base-im.height),im); d.text((x+im.width/2,base+6),'Underworld Sentinel',font=JS(30),fill=SOFT,anchor='mt')
    T=(('The Reach',S.a_reach,'The black pools get a bright edge. Then arms come up out of them. Stay away from the bright pools.'),('The Boat Slam',S.a_slam,'Both arms go up. When they come down, a ring rolls over the floor. It has one gap: go through it.'),('The Last Trip',S.a_boats,'Two lines show the road. Then it throws a boat along it. Step out of the lines.'),
       ('Down and Up',S.a_sink,'It goes down into the black, and comes up in the pool where the hands are. Run away from the hands.'),('The Lantern',S.a_lamp,'It swings its lantern. Where the light falls, black figures stand up and walk to you.'),('They Wake Up',S.a_cry,'At half health all the faces open their eyes and cry. From then on it is faster and there are more arms.'),
       ('Your moment',S.a_fall,'After four attacks the lantern falls. Without it, it sees nothing for a moment. Hit it now.'),('The end',S.a_end,'It is not killed. It falls apart into the people it was made of. They can sleep now, until Azrael comes for them.'))
    for i,(n,f,t) in enumerate(T): x,yy=28+i%3*(pw+20),y+top+i//3*row; pic(c,f(),x,yy,pw); d.text((x+4,yy+ph+4),n,font=HD(38),fill=GOLD); text(d,x+4,yy+ph+50,t,JS(27),pw-10,INK,31)
    x,yy=28+2*(pw+20),y+top+2*row; d.rectangle([x,yy,x+pw,yy+ph],fill=(34,28,60)); text(d,x+26,yy+24,'It is a hard fight, but easier than Vorath. You can always run away from everything, no jumping.',HD(37),pw-52,INK,44); c.save(O+'2 The monster - The Unclaimed.png'); print(c.size)
def folk():
    W=2100; c,d=frame(W,1690,'Who you meet','One new person on the volcano, and the woman on the island.'); y=150; w=(W-56-40)//3; hh=620
    for i,(o,z,n,t) in enumerate(((UF.knots(),9,'The Knot-Keeper','He stands at the big bridge in The Burnt Village. He makes one knot in his rope for every dead person who came past on the river. The rope is very long. The last knot is 300 years old.'),(UF.orla(),9,'Orla','White linen, because they made her ready for the grave. But a red shawl with a gold pin: the same red and gold as the chief. That is the clue. You only hear her name at the end.'),(crop(HF.npc('npc_chief')),9,'The chief','He put her in the boat himself, with flowers. He never talks about it. When you ask him about the river, he is quiet for a moment.'))):
        x=28+i*(w+20); d.rectangle([x,y,x+w,y+hh],fill=BG); spr(c,o,x+w/2,y+hh-22,z); d.text((x+4,y+hh+10),n,font=HD(42),fill=GOLD); text(d,x+4,y+hh+62,t,JS(29),w-10,INK,34)
    y=1010; w2=(W-56-20)//2; d.rectangle([28,y,28+w2,y+440],fill=BG); spr(c,UF.orla_lies(),28+w2/2,y+385,9); d.text((32,y+450),'How you find her',font=HD(42),fill=GOLD); text(d,32,y+502,'On the boards of her boat, with the flowers. You think she is dead. Then she asks: "Is it morning?"',JS(30),w2-10,INK,36)
    o=S.shot('tmp_chief'); S.put(o,UF.orla(),414,170,flip=True); x=28+w2+20; im=S.slim(o).crop((110,60,110+int(420),60+int(420*440/w2))); c.paste(im.resize((w2,440),0),(x,y)); d.text((x+4,y+450),'Back at the well',font=HD(42),fill=GOLD); text(d,x+4,y+502,'She walks to him alone. You stay behind. First nobody says anything.',JS(30),w2-10,INK,36); c.save(O+'3 Who you meet.png'); print(c.size)
def staff():
    W=2100; c,d=frame(W,1830,'The Staff of Shadows','Looks like the normal staff, but dark purple. Legendary. It lies in the black on the island.'); y=150; d.rectangle([28,y,620,y+740],fill=BG); s=UF.staff(); q=np.array(Image.open(f'{HF.HERE}/../../Game/assets/weapons/quarterstaff.png').convert('RGBA')); spr(c,q,190,y+680,11); spr(c,s,440,y+690,11); d.text((190,y+700),'Quarterstaff',font=JS(28),fill=SOFT,anchor='mt'); d.text((440,y+700),'Staff of Shadows',font=JS(28),fill=GOLD,anchor='mt')
    pic(c,S.staff_scene(2.6),660,y,W-28-660); X=660; 
    y2=y+int((W-28-660)*9/16)+16; d.text((28,y2+0),'The special: Open Ground',font=HD(48),fill=GOLD); yy=text(d,28,y2+62,'You put the staff into the ground, and black opens around you. The people in the black stand up and hold every enemy who is in it, and hit them. It costs 60 mana, and stays 4 and a half seconds. You can walk and fight in the meantime.',JS(32),W-60,INK,38)
    pw=(W-56-40)//3; y3=yy+16
    for i,(t,n) in enumerate(((.52,'1  The staff goes into the ground'),(1.0,'2  The black opens, they come up'),(3.4,'3  Everybody in it is held'))): x=28+i*(pw+20); pic(c,S.staff_scene(t),x,y3,pw); d.text((x+4,y3+int(pw*9/16)+8),n,font=JS(32),fill=INK)
    yy=y3+int(pw*9/16)+66; text(d,28,yy,'Normal hits: a wide swing all around you, like the Quarterstaff, but stronger (about 30 damage). It does not work as well on big bosses: they are not held, only hit.',JS(32),W-60,SOFT,38); c=c.crop((0,0,W,min(c.height,yy+100))); c.save(O+'4 The Staff of Shadows.png'); print(c.size)
def choice():
    """the boat asks where to"""
    o=S.shot('tmp_boat')*.62; im=S.slim(o); d=ImageDraw.Draw(im); d.rectangle([150,106,490,262],fill=(27,22,40),outline=(227,189,127),width=2); d.text((320,116),'Where do you want to go?',font=HD(24),fill=GOLD,anchor='mt')
    for i,(t,on) in enumerate((('The Gold Cave',0),('? ? ?',1),('Stay here',0))): y=152+i*34; on and d.rectangle([170,y-3,470,y+25],fill=(70,48,120)); d.text((320,y+11),t,font=JS(22),fill=(255,240,214) if on else SOFT,anchor='mm')
    return im
def story():
    W=2100; pw=(W-56-20)//2; ph=int(pw*9/16); T=[]
    a=S.shot('tmp_b2'); S.put(a,UF.knots(),390,222,flip=True)
    e=S.island(640,690); 
    ch=S.shot('tmp_chief'); h=S.shot('tmp_chief'); S.put(h,UF.orla(),414,170,flip=True)
    up_=np.array(Image.open(S.VV+'uncl.png').convert('RGB')).astype(float); f=lambda x,y:up_[int(y*1.9)-180:int(y*1.9)+180,int(x*1.9)-320:int(x*1.9)+320].copy()
    l=f(700,300); S.hero(l,300,206,'idle_up')
    r=S.island(640,540); S.boss(r,330,280,U.POSES['slam'],awake=True); S.hero(r,150,300)
    T=((a,'1  The bridge on the volcano','After you beat Vorath, somebody stands on the big bridge. He tells you this river was water once, and carried the dead to the land of Death.','"This was a green island. Like the one of the ogres. We let the boats go by, and I made a knot for every one."'),
       (None,'2  The wanderer and the ones who look like you','The Old Wanderer talks about it too. And the older yous on the shore remember the boats. The Fisher waits for the next one.','"I waited on the shore with the others. The boats stopped. We thought: nobody dies any more. What good news."'),
       (ch,'3  The chief','He tells you the ogre island sent its dead that way. In the same boat that still lies at Last Hearth. New quest: find the boat.','"One boat had already left when we heard about Death. We never knew where it ended." ... "No. I don\'t want to talk about who was in it."'),
       (choice(),'4  The boat','The only boat on the island. Now it asks where you want to go: The Gold Cave, or ???. The boatman gives you his lantern.','"There was always somebody waiting for them. One night there was nobody. I left them there anyway. I have not slept well since."'),
       (r,'5  The Forgotten Landing','You land between hundreds of little boats. The biggest heap stands up. You fight The Unclaimed, and get the Staff of Shadows.','Nothing here talks. Only the faces, when they wake up: "Is it our turn?"'),
       (l,'6  The woman on the hill','She is alive. She has been lying there for 300 years, awake. She does not know that nobody can die any more. You take her with you.','"I kept my eyes shut. That is how you do it, isn\'t it? I did not want to be bad at it."'),
       (h,'7  Back at the well','You go to the chief to tell him what you found. She walks past you, straight to him. Then you understand: it is his wife.','"You put the flowers on the wrong side." ... "I know. I couldn\'t see, I was crying." ... "I heard you say goodbye. I couldn\'t move. I heard all of it."'),
       (None,'8  After that','No music, no reward screen. From then on she lives in the house of the chief, and they sit at the well together in the evening. The boatman takes his hat off when he sees her. The Knot-Keeper opens one knot.','"One less. In 300 years, that is the first time it gets shorter."'))
    rows=(len(T)+1)//2; row=ph+290; c,d=frame(W,150+rows*row,'The story, step by step','An easter egg. Nothing on the map tells you about it, and it only starts after Vorath.')
    for i,(im,n,t,s) in enumerate(T):
        x,y=28+i%2*(pw+20),150+i//2*row
        if im is not None: pic(c,im,x,y,pw)
        elif i==1:
            d.rectangle([x,y,x+pw,y+ph],fill=BG); D=S.D_; k=[crop(HF.npc('npc_oldwanderer')),crop(D['fisher']),crop(D['keeper'])]; [spr(c,o,x+pw*(.2+.3*j),y+ph-40,8) for j,o in enumerate(k)]
        else:
            z=S.shot('tmp_chief'); g=S.glow; z*=np.array((.62,.56,.78)); S.put(z,UF.orla(),414,170,tint=(.8,.74,.9),flip=True); g(z,398,110,120,(255,170,80),.35); pic(c,z,x,y,pw)
        d.text((x+4,y+ph+6),n,font=HD(42),fill=GOLD); yy=text(d,x+4,y+ph+60,t,JS(30),pw-10,INK,35); text(d,x+4,yy+8,s,JS(30),pw-10,(196,170,232),35)
    c.save(O+'5 The story.png'); print(c.size)
def gif():
    I=[S.slim(S.staff_scene(i/12.)) for i in range(0,74)]; p=Image.new('RGB',(640*3,360*2)); [p.paste(I[k],(j%3*640,j//3*360)) for j,k in enumerate((2,6,12,30,50,64))]; p=p.quantize(128); Q=[i.quantize(palette=p,dither=0) for i in I]; Q[0].save(O+'6 The staff in a fight.gif',save_all=True,append_images=Q[1:],duration=80,loop=0,disposal=1); print(os.path.getsize(O+'6 The staff in a fight.gif')//1024,'KB')
if __name__=='__main__': [dict(map=map_,boss=boss,folk=folk,staff=staff,story=story,gif=gif)[n]() for n in(WHAT or('map','boss','folk','staff','story','gif'))]
