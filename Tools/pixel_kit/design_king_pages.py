"""The pages of volcano level 4 for the owner: the maps with names, the boss with his attacks, the cold cave with the axe, and the films."""
import sys,os,subprocess; H_=os.path.dirname(os.path.abspath(__file__)); WHAT=sys.argv[1:]; sys.argv=sys.argv[:1]; sys.path[:0]=['/tmp/hold',H_]
from design_secret_pages import frame,text,JS,HD,GOLD,INK,SOFT,LINE; import numpy as np, math; from PIL import Image,ImageDraw
O='/mnt/user-data/outputs/king/'; VV='/home/claude/v/'
def mapped(src,out,W,S_,title,sub,marks,notes=()):
    m=Image.open(VV+src).convert('RGB'); f=W/m.width; m=m.resize((W,int(m.height*f)),Image.LANCZOS); d=ImageDraw.Draw(m)
    for i,(x,y,t) in enumerate(marks,1):
        X,Y=x*S_*f,y*S_*f; w=d.textlength(t,font=JS(30))+58; X=min(max(6,X-w/2),W-w-6); d.rounded_rectangle([X,Y-20,X+w,Y+20],8,fill=(27,22,40),outline=(227,189,127),width=3); d.text((X+12,Y-1),str(i),font=JS(30),fill=GOLD,anchor='lm'); d.text((X+42,Y-1),t,font=JS(30),fill=INK,anchor='lm')
    nh=len(notes)*42+(24 if notes else 0); c=Image.new('RGB',(W,m.height+122+nh),(27,22,40)); c.paste(m,(0,122)); e=ImageDraw.Draw(c); e.text((24,8),title,font=HD(60),fill=GOLD); e.text((26,80),sub,font=JS(30),fill=SOFT)
    for i,t in enumerate(notes): e.text((26,122+m.height+16+i*42),t,font=JS(32),fill=INK)
    c.save(O+out,quality=90); print(out,c.size)
def maps():
    mapped('k1.png','2 Place 1 - the huge stairs.jpg',2000,1.9,'Place 1: the huge stairs','Straight up now, the same as in the opening film. Four big stairs, five landings. Fight, or run past everybody.',[(880,2600,'Start, after the film'),(880,2330,'Small enemies'),(1690,1720,'Chest, over the bridge'),(880,1830,'A golem in the middle'),(400,1240,'Quiet corner: potion'),(880,1340,'Everybody at once'),(880,560,'The gate: guarded by golems and an oven')],('The enemies here do not follow you up the stairs for long. So running works, but then nobody drops anything for you.',))
    mapped('k2.png','3 Place 2 - inside the castle.jpg',2800,3.64,'Place 2: inside the castle','After your picture. Almost three times as big as the palace of Gorath. No mission: just find the way to him.',[(758,868,'Start'),(758,560,'The great hall'),(255,155,'The forge'),(278,390,'Bedrooms of the guards'),(330,650,'The long hallway'),(130,575,'The rock you can break'),(310,728,'Training room'),(606,130,'Stores'),(968,146,'Weapon room'),(1032,580,'Map room'),(1310,585,'The way to the King'),(1418,500,'The arena')],)
def boss():
    import king_rig as R, volcano_king_maps as V2, king_fight as KF_, king_moves as M, json; G='/home/claude/proj/Game/assets/characters/enemies/'
    def spr(n,anim=0): j=json.load(open(f'{G}{n}/{n}.json')); a=Image.open(f'{G}{n}/{n}.png').convert('RGBA'); w,h=j['frame']; a=a.crop((anim*w,0,anim*w+w,h)); return a.crop(a.getbbox())
    K2=V2.load(); fr=lambda b:(lambda i:i.crop(i.getbbox()))(Image.fromarray(V2.rgba(b))); g=KF_.GUARD
    L=[(spr('king'),'King Gorath'),(Image.open('/home/claude/v/mk_stand.png'),'the Magma Knight'),(fr(V2.small(K2['front'])),'the new boss'),(fr(R.picture({**g,'ph':1.})),'first half'),(fr(R.picture({**g,'A':(110,330),'B':(720,300),'lean':-13,'head':-14,'hip':4,'tw':0,'ph':2.},True)),'second half'),(fr2:=Image.fromarray(M.hero('idle_left')),'you')]; L[-1]=(fr2.crop(fr2.getbbox()),'you')
    z=4; W=2100; pw=(W-56-40)//3; ph=int(pw*9/16*.80); top=640; row=ph+150; c,d=frame(W,150+top+3*row+40,'The King of the Volcano','Now made in the same way as the bosses before him: the same size of pixels, the same few colours, the same dark lines. No eyes.'); s=M.Pic(1418,430,.62,520,150); bg=s.img(4).crop((0,0,W-56,top-40)); c.paste(bg,(28,150)); base=150+top-40-66; tot=sum(i.width*z for i,_ in L); gap=(W-56-60-tot)/(len(L)-1); x=58
    for i,(im,t) in enumerate(L): q=im.resize((im.width*z,im.height*z),0); d.ellipse([x+q.width*.08,base-16,x+q.width*.92,base+16],fill=(34,22,42)); c.paste(q,(int(x),base-q.height),q); d.text((x+q.width/2,base+24),t,font=JS(30),fill=GOLD if 2<=i<=4 else SOFT,anchor='mt'); x+=q.width+gap
    T=(('Seven Fists',4.57,'Six very fast punches. Then he waits, and the seventh is the hard one. Most people roll too early.'),('Behind You',6.62,'One step, so fast that only his glow stays behind. Then he stands at your back.'),('Open Hands',10.05,'He opens his hands and waits. If you hit him now, he catches your weapon and throws you over his head.'),('The Mountain Comes',13.24,'He runs at you with the shoulder of rock. Let him hit the wall: he is dizzy, and that is your chance.'),('Hands From Below',16.4,'Second half. He punches the floor and arms of lava come up. A ring shows where.'),('Burning Hands',19.28,'Two burning punches and one from below that takes him into the air. Stay low.'),('The Black Sun',22.15,'It gets dark. He takes all his fire in one ball.'),('... and down',22.85,'Roll through the rings. After it his fire is out for a few seconds: hit him now.'))
    y=150+top
    for i,(a,t0,t) in enumerate(T):
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t0),'-i',O+'4b The boss fights.mp4','-frames:v','1','/tmp/k4/q.png'],check=True); m=Image.open('/tmp/k4/q.png').convert('RGB').crop((0,144,1280,720)); m=m.resize((pw,ph),Image.LANCZOS); x=28+i%3*(pw+20); yy=y+i//3*row; c.paste(m,(x,yy)); d.text((x+6,yy+ph+4),a,font=HD(36),fill=GOLD); text(d,x+6,yy+ph+48,t,JS(27),pw-16,INK,30)
    x=28+2*(pw+20); yy=y+2*row; d.rectangle([x,yy,x+pw,yy+ph],fill=(44,40,68)); text(d,x+24,yy+24,'Everything moves in "4b The boss fights.mp4". Look at that one first: it is the real speed.',HD(38),pw-48,INK,44); c.save(O+'4 The boss - King of the Volcano.png'); print(c.size)
def cave():
    import water_axe as A, king_moves as M
    W=2000; m=Image.open(VV+'k3.png').convert('RGB').crop((110,110,1664,1060)); k=W-56; m=m.resize((k,int(m.height*k/m.width)),Image.LANCZOS); y=150+m.height+24; c,d=frame(W,y+890,'The cold cave and the water axe','Behind the rock at the left end of the long hallway. You do not have to find it. But the boss is much easier if you do.'); c.paste(m,(28,150)); bg=(44,40,68); d.rectangle([28,y,W-29,y+840],fill=bg)
    a=Image.fromarray(A.axe()).resize((62*8,96*8),0); r=A.ref(0,531); r=Image.fromarray(r).resize((r.shape[1]*8,r.shape[0]*8),0); c.paste(r,(60,y+24),r); c.paste(a,(400,y+14),a); d.text((200,y+812),'your sword',font=JS(30),fill=SOFT,anchor='mm'); d.text((610,y+812),'as an axe',font=JS(30),fill=INK,anchor='mm')
    s=M.Pic(1418,430,.62,330,120); h=M.hero('cast_right',1); s.put(h,60,84); w=M.water(212); s.put(w,206,56,1.,None,False,False); ax=np.array(Image.fromarray(A.axe()).resize((31,48),0).rotate(-62,expand=True,resample=0)); s.put(ax,88,58,1.,None,False,False); im=s.img(3); im=im.resize((1040,int(im.height*1040/im.width)),Image.LANCZOS); c.paste(im,(930,y+30)); X=930; yy=y+30+im.height+20
    d.text((X,yy),'Its special: the stream of water',font=HD(40),fill=(150,214,232)); yy=text(d,X,yy+52,'A long stream in a straight line, with the water of the ogre island. It pushes small enemies away and puts out fire.',JS(30),1030,INK,35)+12; text(d,X,yy,'Against the King it does much more damage in his second half. That is all: you do not see anything special on him.',JS(30),1030,SOFT,35); c.save(O+'5 The cold cave and the water axe.png'); print(c.size)
def films():
    import castle_shot as C; im=Image.fromarray(C.picture()); im.resize((im.width*2,im.height*2),0).save(O+'1 The opening shot.png')
def video():
    import castle_shot as C, king_films as F; fps=20; n=8; P=[C.picture(i*2*math.pi/n) for i in range(n)]; V_=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r',str(fps),'-i','-','-vf','scale=1280:720:flags=neighbor','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',O+'1b The opening moves.mp4'],stdin=subprocess.PIPE); top=P[0].shape[0]-360
    def out(a,k=1.): V_.stdin.write((a*k).astype(np.uint8).tobytes())
    N=int(fps*11)
    for i in range(N): t=np.clip((i/fps-1.6)/6.8,0,1); e=t*t*(3-2*t); y=int(round(top*(1-e*.945))); k=min(1.,i/fps/1.2,(N-i)/fps/.7); out(P[(i//3)%n][y:y+360],k)
    M_=int(fps*4.6)
    for i in range(M_): t=i/fps; h=np.clip((t-.4)/.8,0,1)*(1+.12*math.sin(t*5)); k=np.clip((t-1.8)/1.3,0,1); k=k*k*(3-2*k); out(F.wake(float(k),float(min(1.,h))),min(1.,(M_-i)/fps/.5))
    V_.stdin.close(); V_.wait(); print(os.path.getsize(O+'1b The opening moves.mp4')//1024,'KB')
if __name__=='__main__': [globals()[n]() for n in(WHAT or('maps','boss','cave','films','video'))]
