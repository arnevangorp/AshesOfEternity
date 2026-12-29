"""The pages that show the secret quest of the wanderer to the owner."""
import sys,os,math,pickle; sys.argv=sys.argv[:1]; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=['/tmp/hold',H_]
import importlib.util
sp=importlib.util.spec_from_file_location('sh26',H_+'/designs_2612/sheets.py'); sh=importlib.util.module_from_spec(sp); sp.loader.exec_module(sh)
from PIL import Image,ImageDraw; import numpy as np; from scipy import ndimage as ndi
frame,ground,shadow,up,HD,JS,wrap,HERO=sh.frame,sh.ground,sh.shadow,sh.up,sh.HD,sh.JS,sh.wrap,sh.HERO; GOLD,INK,SOFT,LINE=sh.GLD,sh.INK,sh.SOFT,sh.LINE
import build_ashhelm as AH, build_secret_weapons as SWP, json
G=AH.G; GA=os.path.join(H_,'..','..','Game'); O='/mnt/user-data/outputs/secret/'; os.makedirs(O,exist_ok=True); COL=[tuple(min(255,v+22) for v in a) for a in sh.ISL['ashen']]; J=json.load(open(f'{G}/player_ashbound/player.json'))
SH=lambda k:np.array(Image.open(f'{G}/{k}/player.png').convert('RGBA')); ASHB,WAN,TRV=SH('player_ashbound'),SH('player_wanderer'),SH('player'); fr=lambda s,n,f:AH.frame_(s,J,n,f)
B=pickle.load(open('/home/claude/v/sylval.pkl','rb')); FU=B['full']
def crop(o): ys=np.where(o[...,3].any(1))[0]; xs=np.where(o[...,3].any(0))[0]; return o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
def text(d,x,y,t,f,w,col,step,anchor='la'):
    for l in wrap(d,t,f,w): d.text((x,y),l,font=f,fill=col,anchor=anchor); y+=step
    return y
def stand(c,o,z,cx,base,sw=.8): q=up(o,z); sw and shadow(c,cx,base-z,int(q.width*sw),z); c.paste(q,(int(cx-q.width/2),base-q.height),q); return q
def stream(L=70,t=0.,seed=3):
    """lava that runs over the ground in one line, small pixels. the start is left"""
    r=np.random.RandomState(seed); h=26; o=np.zeros((h,L,4),np.uint8); Y,X=np.mgrid[0:h,0:L]; m=13+np.sin(X*.22+t)*1.6; w=4.6+1.4*np.sin(X*.5-t*1.4)+np.clip(X/L*2.2,0,2); w=w*np.clip((L-X)/7.,0,1)**.5; q=np.abs(Y-m)/np.maximum(w,.01)
    for k,c in((1.22,(74,28,46)),(1.,(191,53,34)),(.8,(236,90,30)),(.5,(255,150,46)),(.24,(255,214,98))): o[q<k]=(*c,255)
    for _ in range(L//4): x=r.randint(2,L-3); y=int(13-6-r.randint(0,7)*abs(math.sin(t+x))); o[max(0,y):y+2,x:x+2]=((255,190,70,255) if r.rand()<.5 else (240,100,34,255))
    return o
def sylval():
    W,H=1960,1470; c,d=frame(W,H,'Sylval','The knight behind the gate. Small, thin and very fast. Not the boss of the island: the Magma Knight stays for the end.'); gh=720; c.paste(ground(W-56,gh,COL,9),(28,150)); base=150+gh-54
    stand(c,crop(FU['front']),10,360,base,.6); stand(c,crop(FU['idle']),7,900,base,.6); d.text((360,base+14),'front',font=JS(26),fill=INK,anchor='mt'); d.text((900,base+14),'side',font=JS(26),fill=INK,anchor='mt')
    k=pickle.load(open('/home/claude/v/foes.pkl','rb'))['knight']; x=1290
    for o,z,n in((HERO,2,'you'),(crop(FU['front']),4,'Sylval'),(k,4,'Magma Knight')):
        i=Image.fromarray(o); q=i.resize((i.width*z,i.height*z),0); shadow(c,x+q.width//2,base-4,int(q.width*.6),4); c.paste(q,(x,base-q.height),q); d.text((x+q.width//2,base+14),n,font=JS(26),fill=INK,anchor='mt'); x+=q.width+46
    d.text((1290,176),'How big he is',font=HD(40),fill=GOLD); y=150+gh+26; rh=330; c.paste(ground(W-56,rh,COL,12),(28,y)); b2=y+rh-40; cw=(W-56)/4
    for i,(n,t) in enumerate((('dash','Dash'),('cut','Three cuts'),('stream','Lava stream'),('knee','Rest'))):
        cx=int(28+cw*(i+.5)); o=crop(FU[n]); q=up(o,4)
        if n=='dash':
            for g,al in((3,50),(2,80),(1,120)): z=np.array(q); z[...,:3]=(255,140,60); z[...,3]=np.where(z[...,3]>0,al//2,0); zi=Image.fromarray(z); c.paste(zi,(cx-q.width//2-g*26+44,b2-q.height),zi)
            cx+=44
        if n=='stream': s=up(stream(56,1.),4); cx-=90; c.paste(s,(cx+q.width//2-8,b2-q.height+44),s)
        shadow(c,cx-10,b2-4,int(q.width*.5),4); c.paste(q,(cx-q.width//2,b2-q.height),q)
    y+=rh+20; T=(('Dash','He is on the other side of the hall before you turn around. A glowing line shows where he will go.'),('Three cuts','Quick, one after the other. The last one is wider. Roll through him, not away.'),('Lava stream','He lifts the sword and it turns yellow. Then a stream of lava runs over the floor at you. The pillars stop it.'),('Rest','After two or three attacks he leans on his sword and pants. That is your moment.'))
    for i,(a,t) in enumerate(T): x=int(44+cw*i); d.text((x,y),a,font=HD(38),fill=INK); text(d,x,y+50,t,JS(27),int(cw)-40,SOFT,30)
    y+=166; d.text((44,y),'Half beaten he does two dashes in a row and two streams at once. At the end he is on his knees and gives you his sword and what is left of the golden water.',font=JS(27),fill=GOLD); c.save(O+'3 Sylval.png'); print(c.size)
def tree():
    """the dead tree in the burnt village with the helmet on a branch, in game pixels"""
    t=np.array(Image.open(f'{GA}/assets/environment/ash/pale_1.png').convert('RGBA')); t=np.repeat(np.repeat(t,2,0),2,1); a=fr(ASHB,'idle_right',0); f=AH.F_(a,'right',False); bare=a.copy(); bare[:]=0; z=AH.helm(a,'right'); only=np.zeros_like(z); m=(f.Y<f.ny-.5)&(z[...,3]>0)&(np.abs(f.X-f.hx)<15); only[m]=z[m]; red=(only[...,0].astype(int)-only[...,1]>45)&(only[...,0]<205); only[red&(f.Y>f.ny-5)]=0; return t,crop(only)
def wanderer():
    W,H=1960,1480; c,d=frame(W,H,'The old wanderer, and his helmet','Your face, a hundred years of beard, the same armor as yours. He hung the helmet on a tree, and without it he cannot go back through the lava.')
    y=150; h=560; c.paste(ground(1130,h,COL,5),(28,y)); c.paste(ground(W-56-1150,h,COL,7),(1178,y)); base=y+h-60
    a=fr(ASHB,'idle_down',0); q=stand(c,crop(AH.sitting(a)),8,250,base,.8); d.text((250,base+14),'in the cave',font=JS(26),fill=INK,anchor='mt')
    for i,(v,t) in enumerate((('down','back in the village'),('right',''))): stand(c,crop(AH.beard(fr(ASHB,'idle_'+v,0),v)),7,590+i*230,base,.7)
    d.text((704,base+14),'later, in the first village',font=JS(26),fill=INK,anchor='mt'); stand(c,crop(a),7,1040,base,.7); d.text((1040,base+14),'you',font=JS(26),fill=INK,anchor='mt')
    t,hm=tree(); q=up(t,3); shadow(c,1490,base-3,300,6); c.paste(q,(1470-q.width//2,base-q.height),q); he=Image.fromarray(hm).rotate(14,0,expand=True); hq=he.resize((he.width*4,he.height*4),0); hx,hy=1470-q.width//2+int(q.width*.80),base-q.height+int(q.height*.36); c.paste(hq,(hx-hq.width//2,hy),hq); d.text((1500,base+14),'on a dead tree, place 1',font=JS(26),fill=INK,anchor='mt'); big=up(hm,8); c.paste(big,(1905-big.width,470),big)
    y+=h+20; h2=480; c.paste(ground(W-56,h2,COL,8),(28,y)); b2=y+h2-56; L=[('idle_down',0,'down'),('idle_right',0,'right'),('idle_up',0,'up'),('idle_left',0,'left'),('run_right',2,'right'),('attack_down',1,'down')]
    for i,(n,f,v) in enumerate(L): stand(c,crop(AH.helm(fr(ASHB,n,f),v)),6,int(180+i*318),b2,.6)
    d.text((44,y+14),'Ashbound Helm, worn with the Ashbound Armor',font=HD(40),fill=GOLD); y+=h2+20
    y=text(d,44,y,'When you find the helmet it belongs to your Ashbound Armor from then on. Put on the armor and you wear both, there is nothing extra to choose. Only then the lava does not burn you.',JS(30),W-90,INK,36)+14
    for l in ('"You have my face. No. I have yours? Who was first?"','"I scratched the days in the wall. After thirty thousand I noticed I had skipped a Tuesday."','"You sleep in my bed? Good. Are the moths gone? Please say the moths are gone."'): d.text((44,y),l,font=JS(30),fill=SOFT); y+=42
    c.save(O+'5 The wanderer and the helmet.png'); print(c.size)
def hold(s,n,f,w,ang,key,grip,behind=False):
    """the traveler with a sword in his hand. ang 0 = point up"""
    P=Image.new('RGBA',(160,160)); a=Image.fromarray(fr(s,n,f)); x,y,_=J['anchors'][n][f][key]; hx,hy=80+x,120+y; im=Image.fromarray(w); pad=Image.new('RGBA',(160,160)); pad.paste(im,(int(80-im.width/2),int(80-im.height*grip))); pad=pad.rotate(-ang,0,center=(80,80)); L=[(a,(80-32,120-62)),(pad,(int(hx-80),int(hy-80)))]
    for i,p in (L[::-1] if behind else L): t=Image.new('RGBA',P.size); t.paste(i,p); P=Image.alpha_composite(P,t)
    if not behind:
        z=np.array(a); f_=AH.F_(z,n.rsplit('_',1)[1],False); m=f_.hands&(np.hypot(f_.X-32-x,f_.Y-62-y)<5); z[~m]=0; t=Image.new('RGBA',P.size); t.paste(Image.fromarray(z),(48,58)); P=Image.alpha_composite(P,t)
    return crop(np.array(P))
def swords():
    W,H=1960,1330; c,d=frame(W,H,'The two swords','After your two pictures.'); cw=942; gh=800
    M,D=SWP.MOLTEN(124),SWP.DEATH(140); m1,d1=SWP.MOLTEN(58),SWP.DEATH(52); lit=np.clip(m1[...,:3]*1.42+12,0,255).astype(np.uint8); m1[...,:3]=np.where(m1[...,3:]>0,lit,0)
    ghost=np.array(Image.open(f'{GA}/assets/effects/fx_lostsoul.png').convert('RGBA')); gw=ghost.shape[1]//4 if ghost.shape[1]%4==0 else ghost.shape[1]; ghost=crop(ghost[:,:gw])
    for i,(big,z,P,name,kind,t,wh) in enumerate(((M,5,None,'Molten Greatsword','Greatsword, two hands','Special: a stream of lava runs over the ground, straight ahead, through everybody in its way. Costs mana.','You get it from Sylval.'),(D,5,None,'Sword of Death','Sword, one hand','Special: one lost soul rises and hunts the nearest enemy, then it is gone. One at a time. The scythe at the end of the game still calls eight.','The wanderer gives it to you in the village, as a thank you.'))):
        x=28+i*(cw+20); c.paste(ground(cw,gh,COL,i+3),(x,150)); q=up(big,z); c.paste(q,(x+190-q.width//2,150+(gh-q.height)//2),q); b=150+gh-50
        if i==0:
            p=hold(ASHB,'attack_right',1,m1,96,'N',.85); s=up(stream(80,.6),6); stand(c,hold(ASHB,'idle_down',0,m1,205,'L',.85),4,x+470,560,0); q=up(p,4); s=up(stream(44,.6),8); shadow(c,x+470,b-4,150,4); c.paste(q,(x+400,b-q.height),q); s=up(stream(44,.6),4); c.paste(s,(x+752,b-q.height+34),s)
        else:
            stand(c,hold(TRV,'idle_down',0,d1,205,'L',.82),4,x+470,560,0); q=up(hold(TRV,'attack_right',2 if len(J['anchors']['attack_right'])>2 else 1,d1,96,'N',.82),4); shadow(c,x+470,b-4,150,4); c.paste(q,(x+400,b-q.height),q); gq=up(ghost,4); c.paste(gq,(x+700,b-gq.height-60),gq)
        y=150+gh+18; d.text((x+16,y),name,font=HD(46),fill=INK); d.text((x+18,y+60),kind,font=JS(28),fill=GOLD); yy=text(d,x+18,y+96,t,JS(28),cw-40,SOFT,33); d.text((x+18,yy+4),wh,font=JS(28),fill=(232,160,110))
    ch=np.array(Image.open(f'{GA}/assets/environment/village/chest.png').convert('RGBA')); op=crop(ch[:,ch.shape[1]//2:]); q=up(op,4); y=H-120; c.paste(q,(60,y),q); d.text((60+q.width+30,y+10),'In the Lily Grave, where you got the scythe, stands an empty chest from the start:',font=JS(30),fill=INK); d.text((60+q.width+30,y+48),'"Open. Empty. The dust in it has the shape of a sword. Somebody was here before you."',font=JS(30),fill=SOFT); c.save(O+'6 The two swords.png'); print(c.size)
def route():
    m=Image.open('/home/claude/v/cave.png').convert('RGB'); m.save(O+'1 The cave.png'); W=2400; f=W/m.width; m=m.resize((W,int(m.height*f)),Image.LANCZOS); d=ImageDraw.Draw(m); Q=lambda x,y:(x*1.9*f,y*1.9*f)
    R_=[[(268,376),(300,440),(250,480),(190,520),(180,620),(200,752),(300,752),(440,752),(620,756),(700,738),(860,720),(870,650),(866,560),(860,430),(820,340),(804,250)],[(1400,900),(1400,740),(1400,600)]]
    for r in R_:
        p=[Q(*q) for q in r]; L=[0]; [L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1])) for a,b in zip(p,p[1:])]
        for s in np.arange(0,L[-1],22): x,y=np.interp(s,L,[q[0] for q in p]),np.interp(s,L,[q[1] for q in p]); d.ellipse([x-5,y-5,x+5,y+5],fill=(255,244,214),outline=(60,40,66))
    M=((250,410,'You land here, behind the lavafall'),(440,690,'The lake: walk through the lava'),(560,590,'The first days on the wall'),(850,770,'His old camp'),(806,96,'The gate, with your key in it'),(890,322,'The old wanderer'),(1400,950,'You come in here'),(1400,630,'Sylval'),(1520,392,'The pillars stop his lava'),(1400,290,'The last golden water'))
    for i,(x,y,t) in enumerate(M,1):
        X,Y=Q(x,y); w=d.textlength(t,font=JS(30))+58; X=min(max(6,X-w/2),W-w-6); d.rounded_rectangle([X,Y-20,X+w,Y+20],8,fill=(27,22,40),outline=(227,189,127),width=3); d.text((X+12,Y-1),str(i),font=JS(30),fill=GOLD,anchor='lm'); d.text((X+42,Y-1),t,font=JS(30),fill=INK,anchor='lm')
    c=Image.new('RGB',(W,m.height+84),(27,22,40)); c.paste(m,(0,84)); ImageDraw.Draw(c).text((24,8),"The Wanderer's Cave, and the hall of Sylval",font=HD(56),fill=GOLD); c.save(O+'2 The cave - route.jpg',quality=92); print(c.size)
def glowline(W_,H_,p,q,w,col):
    im=Image.new('RGBA',(W_,H_)); ImageDraw.Draw(im).line([p,q],fill=col,width=w); return im
def fight():
    """how fast he is, 20 pictures a second"""
    m=Image.open('/home/claude/v/cave_empty.png').convert('RGB').crop((2210,760,3110,1240)); gy=226; fr_=[]; run=[FU[f'r{i}'] for i in range(8)]; G2=590/8; OX,OY=60,120
    def shot(o,x,flip=False,ghosts=(),px=250,extra=None,face='idle_left'):
        """x and px are in big pixels; one big pixel is two game pixels"""
        c=m.copy(); d=ImageDraw.Draw(c); X=lambda v:int(v*2-OX); Y=gy*2-OY; extra and extra(c,d,X,Y); d.ellipse([X(px)-13,Y-5,X(px)+13,Y+4],fill=(40,28,52)); q=Image.fromarray(fr(ASHB,face,len(fr_)//6%4)); c.paste(q,(X(px)-32,Y-62),q)
        big=lambda z:Image.fromarray(np.repeat(np.repeat(np.ascontiguousarray(z[:,::-1] if flip else z),2,0),2,1))
        for gx,al in ghosts: z=o.copy(); z[...,:3]=(255,140,60); z[...,3]=np.where(z[...,3]>0,al,0); zi=big(z); c.paste(zi,(X(gx)-130,int(Y-G2*2)),zi)
        i=big(o); d.ellipse([X(x)-26,Y-6,X(x)+26,Y+6],fill=(40,28,52)); c.paste(i,(X(x)-130,int(Y-G2*2)),i); fr_.append(c)
    x=70
    for i in range(10): shot(run[i%8],x,px=300); x+=9
    for i in range(5): shot(FU['ready'],x,px=300,extra=lambda c,d,X,Y:d.rectangle([X(x+16),Y-2,X(440),Y+1],fill=(214,96,44) if i%2 else (255,170,80)))
    for k in range(4): x+=64; shot(FU['dash'],min(x,430),ghosts=((x-150,40),(x-100,70),(x-50,110)),px=300,face='idle_left' if k<2 else 'idle_right')
    x=430
    for i in range(3): shot(FU['idle'],x,True,px=300,face='idle_right')
    for a in(('ready',2,0),('cut',3,14),('high',2,4),('cut',3,14),('ready',2,6),('cut',4,18)):
        for i in range(a[1]): x-=a[2]/max(1,a[1])*2; shot(FU[a[0]],x,True,px=280,face='idle_right')
    for i in range(6): x+=9; shot(run[(7-i)%8],x,True,px=280,face='idle_right')
    for i in range(9): shot(FU['high'],x,True,px=280,face='idle_right')
    sx=x-46
    for i in range(16):
        L=min(330,30+i*34)
        def st(c,d,X,Y,L=L,i=i): s=stream(int(L),i*.8)[:,::-1]; q=up(np.ascontiguousarray(s),2); c.paste(q,(X(sx-L),Y-30),q)
        shot(FU['stream'],x,True,px=280,face='idle_right',extra=st) if i<4 else shot(FU['stream'],x,True,px=280,face='idle_right',extra=None if i>12 else st)
    for i in range(16): shot(FU['knee'],x,True,px=280,face='idle_right')
    fr_[0].save(O+'4 Sylval fights.gif',save_all=True,append_images=fr_[1:],duration=50,loop=0); print(len(fr_)); return fr_
def key_and_jump():
    """what happens on the first bridge: first the key goes, later you follow it"""
    m=Image.open('/home/claude/v/a1.png').convert('RGB').crop((1435,720,1925,1050)); out=[]; gy=262; r=np.random.RandomState(5); n=len(J['anchors']['walk_right']); r_=lambda v:int(round(v))
    def splash(d,x,y,k,big=1.):
        for i in range(int(14*big)): a=-math.pi*(.12+.76*i/(14*big-1)); s=(34+12*(i%3))*big; X=x+math.cos(a)*s*k; Y=y+math.sin(a)*s*k*1.3+60*k*k*big; z=2 if k<.7 else 1; d.rectangle([r_(X),r_(Y),r_(X)+z,r_(Y)+z],fill=(255,206,96) if i%2 else (250,120,40))
        w=10+26*k*big; d.ellipse([x-w,y-w*.35,x+w,y+w*.35],outline=(255,214,110))
    def key(c,x,y,a,z=1):
        k=Image.new('RGBA',(26,26)); d=ImageDraw.Draw(k); d.ellipse([9,2,16,9],outline=(255,217,104),width=2); d.line([13,9,13,22],fill=(255,217,104),width=2); d.line([14,17,17,17],fill=(240,180,64)); d.line([14,21,18,21],fill=(240,180,64)); k=k.rotate(a,0); c.paste(k,(r_(x-13),r_(y-13)),k)
    def glow(c,x,y,R,al):
        g=Image.new('RGBA',c.size); d=ImageDraw.Draw(g)
        for q in(1.,.66,.36): d.ellipse([x-R*q,y-R*q,x+R*q,y+R*q],fill=(255,205,100,int(al*(1.3-q)))); L=Image.alpha_composite(c.convert('RGBA'),g).convert('RGB'); c.paste(L)
    def pic(o,x,y,f=None,back=None):
        c=m.copy(); d=ImageDraw.Draw(c); back and back(c,d)
        if o is not None: d.ellipse([x-8,gy-3,x+8,gy+2],fill=(120,100,130)) if y>=gy-1 else None; i=Image.fromarray(o); c.paste(i,(r_(x-32),r_(y-62)),i)
        f and f(c,ImageDraw.Draw(c)); out.append(c.resize((980,660),0))
    W_=[fr(WAN,'walk_right',i) for i in range(n)]; up_=fr(WAN,'idle_up',0); x=70
    for i in range(22): x+=8; pic(W_[i//2%n],x,gy,lambda c,d:glow(c,x-4,gy-26,7+3*math.sin(i),60))
    for i in range(8): pic(up_,x,gy,lambda c,d:glow(c,x+4,gy-26,9+i*1.6,60+i*9))
    A=(x+4,gy-28); B_=(338,92)
    for i in range(12): k=i/11; pic(up_,x,gy,lambda c,d:(glow(c,A[0],A[1]-46*k,18,110),key(c,A[0],A[1]-46*k,-i*20)))
    for i in range(12): k=i/11; X=A[0]+(B_[0]-A[0])*k; Y=A[1]-46+(B_[1]-A[1]+46)*k*k-26*math.sin(k*math.pi); pic(up_,x,gy,lambda c,d:(glow(c,X,Y,16,100),key(c,X,Y,-240-i*48)))
    for i in range(9): pic(up_,x,gy,lambda c,d:splash(d,*B_,i/8.))
    for i in range(10): pic(up_,x,gy)
    H=[AH.helm(fr(ASHB,'walk_right',i),'right') for i in range(n)]; hu=AH.helm(fr(ASHB,'idle_up',0),'up'); hr=AH.helm(fr(ASHB,'run_up',2),'up'); x=70
    for i in range(22): x+=8; pic(H[i//2%n],x,gy)
    for i in range(7): pic(hu,x,gy)
    for i in range(13): k=i/12; Y=gy+(128-gy)*k-62*math.sin(k*math.pi); pic(hr,x+(338-x)*k,Y)
    for i in range(12):
        k=i/11; o=hu.copy(); cut=int(62-54*min(1,k*1.4)); o[max(0,cut):]=0
        if cut>10: pic(o,338,128+62-cut,lambda c,d:splash(d,338,128,k,1.7))
        else: pic(None,0,0,lambda c,d:splash(d,338,128,k,1.7))
    for i in range(12): pic(None,0,0,(lambda c,d:splash(d,338,128,.9,.5)) if i<3 else None)
    out[0].save(O+'7 The key and the jump.gif',save_all=True,append_images=out[1:],duration=60,loop=0); s=Image.new('RGB',(490*4,330*3))
    for q,i in enumerate((10,27,38,48,58,78,99,108,113,118,122,130)): s.paste(out[min(i,len(out)-1)].resize((490,330)),((q%4)*490,(q//4)*330))
    s.save('/tmp/wd/k.png'); print(len(out))
if __name__=='__main__':
    sylval(); wanderer(); swords(); route(); f_=fight(); key_and_jump(); s=Image.new('RGB',(490*4,330*3)); [s.paste(f_[i].resize((490,261)),((q%4)*490,(q//4)*330)) for q,i in enumerate((3,12,16,18,24,27,33,44,52,56,60,72))]; s.save('/tmp/wd/f.png')
