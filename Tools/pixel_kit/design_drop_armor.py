"""Pictures of the two suits that enemies leave behind (build_drop_armor.py), for the owner to say yes or no. Run: python design_drop_armor.py <folder>"""
import sys; OUT=sys.argv[1] if len(sys.argv)>1 else '.'; sys.argv=sys.argv[:1]
from build_drop_armor import *; from PIL import ImageDraw,ImageFont
F1=os.path.join(G,'..','fonts'); fnt=lambda n,s: ImageFont.truetype(os.path.join(F1,next(f for f in sorted(os.listdir(F1)) if n in f.lower() and f.endswith('.ttf'))),s)
BG,INK,DIM,LINE_,ACC=(38,31,54),(240,232,246),(160,146,180),(84,70,112),(236,196,120)
def cut(s,j,n,f): y=list(j['anchors']).index(n)*64; return s[y:y+64,f*64:f*64+64]
def foe(n,k=0): j=json.load(open(f'{G}/enemies/{n}/{n}.json')); w,h=j['frame']; o=np.array(Image.open(f'{G}/enemies/{n}/{n}.png').convert('RGBA'))[:h,k*w:k*w+w]; ys=np.where(o[...,3].any(1))[0]; xs=np.where(o[...,3].any(0))[0]; return o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
big=lambda o,k: Image.fromarray(o).resize((o.shape[1]*k,o.shape[0]*k),0)
SHOW=[('walk_down',2),('walk_right',1),('walk_up',2),('run_right',1),('run_right',5),('run_left',2),('run_down',2),('attack_right',2),('hurt_down',0)]
def page(kind,name,line,where,enemy,no):
    s,j=sheet_(kind); im=Image.new('RGB',(1920,1180),BG); d=ImageDraw.Draw(im); T1,T2,T3=fnt('fell',64),fnt('pixel',32) if any('pixel' in f.lower() for f in os.listdir(F1)) else fnt('',32),fnt('',26)
    d.text((60,34),name,font=T1,fill=INK); d.text((62,112),line,font=T2,fill=DIM); d.rectangle((60,160,1860,161),fill=LINE_)
    e=foe(enemy); q=big(e,10); d.rectangle((60,190,470,760),fill=(48,40,68)); q2=big(cut(s,j,'idle_down',0)[4:64,14:50],5)
    k=8 if q.height<=440 and q.width>330 else 9; k=min(9,int(330/e.shape[1]),int(500/e.shape[0])); q=big(e,k); im.paste(q,(265-q.width//2,740-q.height),q); d.text((60,772),where[0],font=T2,fill=ACC); d.text((60,808),where[1],font=T2,fill=DIM)
    for i,(n,t) in enumerate((('idle_down','front'),('idle_right','right'),('idle_up','back'),('idle_left','left'))):
        c=big(cut(s,j,n,0)[3:64,10:54],9); x=510+i*340; d.rectangle((x,190,x+320,760),fill=(74,62,98)); d.ellipse((x+70,722,x+250,750),fill=(56,46,78)); im.paste(c,(x+160-c.width//2,742-c.height),c); d.text((x+8,772),t,font=T2,fill=DIM)
    d.rectangle((60,860,1860,1140),fill=(74,62,98))
    for i,(n,f) in enumerate(SHOW): c=big(cut(s,j,n,f)[2:64,6:58],4); im.paste(c,(74+i*198,1128-c.height),c)
    im.save(f'{OUT}/{no}'); return s,j
def walk(A,out):
    """both suits, walking and running on the ground of their own island"""
    fr=[]
    for t in range(48):
        im=Image.new('RGB',(960,560),(74,62,98)); d=ImageDraw.Draw(im); d.rectangle((0,280,960,281),fill=LINE_)
        for r,(s,j) in enumerate(A):
            for i,(n,fps) in enumerate((('idle_down',4),('walk_down',9),('walk_right',9),('walk_up',9),('run_right',14))): c=cut(s,j,n,int(t/12*fps)%len(j['anchors'][n])); q=big(c[2:64],4); im.paste(q,(-14+i*188-20,r*280+274-q.height),q)
        fr.append(im)
    fr[0].save(out,save_all=True,append_images=fr[1:],duration=83,loop=0)
if __name__=='__main__':
    a=page('highorc','Armor of the High Orcs','Studded shoulder, steel plate, crossed strap, wide belt with pouches, torn olive cloth.',('From: Palace Ogre','always, from one of them'),'ogre_palace','1 Armor of the High Orcs.png')
    b=page('ashbound','Ashbound Armor','Burnt plates, still glowing in the cracks. Torn cape that swings, with a burning edge.',('From: Ashbound Warrior','always, left of the factory'),'ashbound','2 Ashbound Armor.png')
    walk((a,b),f'{OUT}/3 Both walking.gif')
