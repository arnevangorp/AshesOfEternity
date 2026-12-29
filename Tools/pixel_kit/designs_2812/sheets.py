"""Pages that show the designs of the volcano to the owner."""
import sys,os,pickle; sys.path.insert(0,'/tmp/hold'); H_=os.path.dirname(os.path.abspath(__file__)); K_=os.path.dirname(H_)
import importlib.util
sp=importlib.util.spec_from_file_location('sh26',K_+'/designs_2612/sheets.py'); sh=importlib.util.module_from_spec(sp); sp.loader.exec_module(sh); from PIL import Image,ImageDraw; import numpy as np
O='/mnt/user-data/outputs/volcano/'; os.makedirs(O,exist_ok=True); frame,ground,shadow,up,HD,JS,wrap,HERO=sh.frame,sh.ground,sh.shadow,sh.up,sh.HD,sh.JS,sh.wrap,sh.HERO; GOLD,INK,SOFT,LINE=sh.GLD,sh.INK,sh.SOFT,sh.LINE
F=pickle.load(open('/home/claude/v/foes.pkl','rb')); RN=pickle.load(open('/home/claude/v/runs.pkl','rb')); COL=sh.ISL['ashen']; WG=pickle.load(open('/home/claude/v/weap.pkl','rb')) if os.path.exists('/home/claude/v/weap.pkl') else {}
D='/root/.local/share/godot/app_userdata/Ashes of Eternity/self_test/'
def shot(w,s,box=(-62,-52,78,52)):
    a=np.array(Image.open(D+f'w_{w}_{s}.png').convert('RGB')); cx,cy=307,174; a=a[cy+box[1]:cy+box[3],cx+box[0]:cx+box[2]]; m=(np.abs(a.astype(int)-np.array((116,91,118))).sum(2)>6); return np.dstack([a,np.where(m,255,0).astype(np.uint8)])
def text(d,x,y,t,f,w,col,step,anchor='la'):
    for l in wrap(d,t,f,w): d.text((x,y),l,font=f,fill=col,anchor=anchor); y+=step
    return y
def weapons():
    L=[('chain_sickle','Chain Sickle','Hook','Long reach. Every blow pulls small enemies to you.','Chest in map 1, behind the lava','right','a0',3),('steel_gauntlets','Steel Gauntlets','Fists','No blade. Four very fast punches in a row.','Chest in map 2, cave beside the factory','down','a1',3),('quarterstaff','Quarterstaff','Staff, two hands','Swings around you and hits everybody close by.','Later on this island','right','a1',2),
       ('knight_sword',"Knight's Sword and Shield",'Sword','While you stand still, the shield stops blows from the front.','Later on this island','down','a0',3),('fire_gauntlet','Fire Gauntlet','Magic, costs mana','Shoots fire from the palm. Works as fists without mana.','Later on this island','down','a1',3),('greatsword_molten','Molten Greatsword','Greatsword, two hands','The slam opens a crack of lava in the ground. Costs mana.','The sword of the boss','right','a2',2)]
    cw,ch=930,640; W,H=cw*2+56+20,150+3*(ch+20)+16; c,d=frame(W,H,'Weapons of the volcano','After your own drawings in Weapons/Volcano. Left the weapon, right how it looks in your hands in the game.')
    for i,(k,n,kind,t,wh,a,b,z) in enumerate(L):
        x=28+(i%2)*(cw+20); y=150+(i//2)*(ch+20); gh=ch-190; c.paste(ground(cw,gh,COL,i+3),(x,y)); big=WG[k]; z=max(1,min((gh-50)//big.shape[0],330//big.shape[1])); q=up(big,z); c.paste(q,(x+190-q.width//2,y+(gh-q.height)//2),q)
        for j,s in enumerate((a,b)): p=up(shot(k,s),3 if j else 3); p=p.crop((60,0,p.width,p.height)); p=p.crop((0,0,min(p.width,cw-(330+j*235)-4),p.height)); c.paste(p,(x+330+j*235,y+gh-p.height-10),p)
        ty=y+gh+12; d.text((x+16,ty),n,font=HD(42),fill=INK); d.text((x+18,ty+56),kind,font=JS(27),fill=GOLD); yy=text(d,x+18,ty+88,t,JS(27),cw-40,SOFT,30); d.text((x+18,yy+2),'Where: '+wh,font=JS(27),fill=(232,160,110))
    c.save(O+'1 Weapons.png'); print(c.size)
def row(c,d,y,title,items,Z,h,W):
    d.text((44,y),title,font=HD(40),fill=GOLD); y+=56; c.paste(ground(W-56,h,[tuple(min(255,v+26) for v in a) for a in COL],y),(28,y)); base=y+h-34; n=len(items); cw=(W-56)/n
    for i,(o,name,note,frames) in enumerate(items):
        cx=int(28+cw*(i+.5)); pics=[o]+frames; g=34; tot=sum(p.shape[1]*Z for p in pics)+g*(len(pics)-1); x=cx-tot//2
        for p in pics: q=up(p,Z); shadow(c,x+q.width//2,base-2,int(q.width*.62),Z); c.paste(q,(x,base-q.height),q); x+=q.width+g
        d.text((cx,y+h+10),name,font=HD(36),fill=INK,anchor='mt'); [d.text((cx,y+h+54+k*28),l,font=JS(26),fill=SOFT,anchor='mt') for k,l in enumerate(wrap(d,note,JS(26),int(cw)-40))]
    return y+h+150
def crop(o): ys=np.where(o[...,3].any(1))[0]; xs=np.where(o[...,3].any(0))[0]; return o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
def enemies():
    W=1960; c,d=frame(W,2100,'Enemies of the volcano','One family now: worker, lizard and spearman are built from your own Ashbound, Golem and Furnace drawings.'); r=lambda k,*i:[crop(RN[k][j]) for j in i]
    y=row(c,d,150,'Small and fast, they run',[(F['magma_ball'],'Magma Ball','Bounces at you and bursts. Lights up before it does.',r('magma_ball',1,3)),(F['lizard'],'Fire Lizard','Runs in a curve around you and bites from the side.',r('lizard',2)),(F['worker'],'Factory Worker','Comes with friends. Slow hammer, fast legs.',r('worker',2))],4,250,W)
    y=row(c,d,y,'Normal',[(F['spearman'],'Ember Spearman','A blade on both ends. Two stabs, then he spins.',r('spearman',2)),(F['ashbound'],'Ashbound Warrior','Slow and patient. Leaves burning ash where he walks.',[])],5,300,W)
    y=row(c,d,y,'Strong',[(F['golem'],'Magma Golem','Throws rocks and hits the ground. The cracks glow first.',[]),(F['furnace'],'Living Furnace','Opens its door and breathes fire. Hit it when it is open.',[])],5,360,W)
    d.text((44,y),'As big as they are next to you',font=HD(40),fill=GOLD); y+=56; h=190; c.paste(ground(W-56,h,COL,77),(28,y)); base=y+h-22; pics=[Image.fromarray(HERO)]+[up(F[k],2) for k in('magma_ball','lizard','worker','spearman','ashbound','golem','furnace')]+[up(knight_armed(),2)]; tot=sum(p.width for p in pics); g=(W-120-tot)/len(pics); x=60+g/2
    for p in pics: shadow(c,int(x+p.width/2),base-1,int(p.width*.6),2); c.paste(p,(int(x),base-p.height),p); x+=p.width+g
    y+=h+24
    c=c.crop((0,0,W,y+6)); d=ImageDraw.Draw(c); d.rectangle([8,8,W-9,c.height-9],outline=LINE,width=4); c.save(O+'2 Enemies.png'); print(c.size)
def knight_armed(): 
    k=F['knight']; s=WG['molten_chunky'].copy(); s[...,:3]=np.clip(s[...,:3]*1.22+8,0,255); im=Image.fromarray(s); im=im.crop((0,0,im.width,im.height)); g=(im.width/2,im.height*.84); P=Image.new('RGBA',(140,150)); pad=Image.new('RGBA',(140,140)); pad.paste(im,(int(70-g[0]),int(70-g[1]))); pad=pad.rotate(-16,Image.NEAREST,center=(70,70)); hx,hy=38+59,150-k.shape[0]+44; P.alpha_composite(pad,(hx-70,hy-70)); kn=Image.fromarray(k); P.alpha_composite(kn,(38,150-k.shape[0])); 
    a=np.array(pad); a[74:]=0; return crop(np.array(P))
def boss():
    W,H=1960,1010; c,d=frame(W,H,'The Magma Knight','Boss of the volcano. He comes at the very end of the island, not in this level.'); gh=H-150-28; c.paste(ground(W-56,gh,COL,9),(28,150)); k=knight_armed(); Z=9; q=up(k,Z); base=H-80
    while q.height>gh-70: Z-=1; q=up(k,Z)
    shadow(c,470,base-4,int(q.width*.55),Z); c.paste(q,(500-q.width//2,base-q.height),q); s=up(k,2); x=1040; shadow(c,x+s.width//2,base-2,int(s.width*.6),2); c.paste(s,(x,base-s.height),s); h=Image.fromarray(HERO); shadow(c,x-46,base-2,30,2); c.paste(h,(x-46-h.width//2,base-h.height),h); d.text((x+30,base+10),'you and him in the game',font=JS(26),fill=INK,anchor='mt')
    X=1000; y=190; d.text((X,y),'How he fights',font=HD(44),fill=GOLD); y+=64
    for a,t in(('Cleave','A wide swing with the greatsword. Step back, not aside.'),('Crack','He drives the sword into the ground. A line of lava runs to you.'),('Cape','He turns away in his burning cape and is gone. He comes back behind you.'),('Second half','His armour cracks open. He is faster, and the floor gets less and less.')): d.text((X,y),a,font=JS(32),fill=INK); y=text(d,X,y+36,t,JS(27),880,(222,206,226),30)+18
    c.save(O+'3 Boss.png'); print(c.size)
def gif():
    W,H,Z=560,250,3; g=ground(W//Z*2,H//Z+1,COL,4,1) if 0 else None; import cv2; sys.path.insert(0,K_); from ash_kit import ash
    t=ash(); G=np.tile(t,(2,4,1)); w,h=W//2,H//2; out=[]; who=[('worker',0,84,1.0),('magma_ball',74,112,1.0),('lizard',118,80,1.0),('spearman',200,116,1.0)]
    for f in range(32):
        o=Image.fromarray(np.roll(G,-f*4,1)[:h,:w]); d=ImageDraw.Draw(o)
        for k,x,y,_ in sorted(who,key=lambda a:a[2]): p=RN[k][(f//1)%8] if k!='magma_ball' else RN[k][(f)%8]; d.ellipse([x+p.shape[1]*.25,y-3,x+p.shape[1]*.78,y+3],fill=(88,66,92)); q=Image.fromarray(p); o.paste(q,(x,y-q.height),q)
        out.append(o.resize((w*4,h*4),0))
    out[0].save(O+'8 The small ones run.gif',save_all=True,append_images=out[1:],duration=70,loop=0); out[3].save('/home/claude/v/gif.png')
def lab(src,dst,title,marks,route,z):
    m=Image.open(src).convert('RGB'); W=2400; f=W/m.width; m=m.resize((W,int(m.height*f)),Image.LANCZOS); d=ImageDraw.Draw(m); Q=lambda x,y:(x*1.9*f,y*1.9*f)
    for r in route:
        p=[Q(*q) for q in r]; L=[0]; [L.append(L[-1]+np.hypot(b[0]-a[0],b[1]-a[1])) for a,b in zip(p,p[1:])]
        for s in np.arange(0,L[-1],20): x,y=np.interp(s,L,[q[0] for q in p]),np.interp(s,L,[q[1] for q in p]); d.ellipse([x-5,y-5,x+5,y+5],fill=(255,244,214),outline=(60,40,66))
    for i,(x,y,t) in enumerate(marks,1):
        X,Y=Q(x,y); w=d.textlength(t,font=JS(30))+54; X=min(max(6,X-w/2),W-w-6); d.rounded_rectangle([X,Y-20,X+w,Y+20],8,fill=(27,22,40),outline=(227,189,127),width=3); d.text((X+12,Y-1),str(i),font=JS(30),fill=(227,189,127),anchor='lm'); d.text((X+36,Y-1),t,font=JS(30),fill=INK,anchor='lm')
    c=Image.new('RGB',(W,m.height+84),(27,22,40)); c.paste(m,(0,84)); ImageDraw.Draw(c).text((24,8),title,font=HD(56),fill=GOLD); c.save(dst,quality=92); print(c.size)
if __name__=='__main__': [globals()[a]() for a in(sys.argv[1:] or ('weapons','enemies','boss','gif'))]
