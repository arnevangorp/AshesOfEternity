"""Everything small of the two long quests: The Stamp and The Last Lantern (weapons and their pictures on the screen), the wax seal, flying letters, the way behind the water, the hatches, the people."""
import json,math,numpy as np; from PIL import Image; import quest_scenes as Q, reader as RD, stay_kit as SK, hollow_folk as HF, build_hollow_folk as BF, unclaimed_folk as UF, rooms as RM; from kit2 import *
G='../../Game/assets/'; E=G+'effects/'; A=G+'environment/quests/'; save=lambda o,p:(Image.fromarray(o).save(p),print(p.split('assets/')[1],o.shape[1],o.shape[0])); crop=UF.crop
def row(L): h=max(o.shape[0] for o in L); w=max(o.shape[1] for o in L); b=np.zeros((h,w*len(L),4),np.uint8); [b.__setitem__((slice(h-o.shape[0],h),slice(i*w+(w-o.shape[1])//2,i*w+(w-o.shape[1])//2+o.shape[1])),o) for i,o in enumerate(L)]; return b
def stamp():
    o=np.zeros((70,40,4),np.uint8); RD.stamp(o,(20,64),(20,22),1,s=.86); return crop(o)
def lantern():
    """his lantern on the pole he walked with"""
    p=UF.staff()*0; o=np.zeros((66,22,4),np.uint8); l=Q.lantern_(); [rect(o,12,y,15,y+1,WOOD[3 if (y//7)%2 else 2]) for y in range(4,66)]; [rect(o,14,y,15,y+1,WOOD[1]) for y in range(4,66)]; rect(o,6,3,15,5,WOOD[4]); rect(o,5,4,7,6,WOOD[2]); l=np.array(Image.fromarray(l).resize((13,20),0)); m=l[...,3]>0; o[5:25,0:13][m]=l[m]; return crop(o)
def seal(R_=60):
    """lies on the ground: a round of wax with a lily in it"""
    h=int(R_*.44); o=np.zeros((h*2+6,R_*2+6,4),np.uint8); Y,X=np.mgrid[0:o.shape[0],0:o.shape[1]]; a=np.arctan2((Y-h-3)/h,(X-R_-3)/R_); d=np.hypot((X-R_-3)/R_,(Y-h-3)/h)*(1+.035*np.sin(a*9)+.025*np.sin(a*5+1)); W=RD.WAX
    for r,c in((1.,W[0]),(.95,W[1]),(.90,W[2]),(.74,W[1]),(.70,W[2])): o[d<r]=(*[int(v) for v in c],255)
    up=(d<.95)&(d>.86)&(a<-.4)&(a>-2.6); o[up]=(*[int(v) for v in W[3]],255); s=crop(Q.seal()); s=np.repeat(np.repeat(s,3,0),3,1); y,x=h+3-s.shape[0]//2,R_+3-s.shape[1]//2; m=s[...,3]>0; o[y:y+s.shape[0],x:x+s.shape[1]][m]=(*[int(v) for v in W[4]],255); return o
def letters(): 
    L=[]
    for k in range(4): o=np.zeros((20,20,4),np.uint8); RD.letter(o,4,5,k%2==0,12,8,0,(-.4,0,.4,.15)[k]); L.append(o)
    return row(L)
def disc(col,f): o=np.zeros((28,28,4),np.uint8); Y,X=np.mgrid[0:28,0:28]; f(o,X,Y); return o
def icon_seal(): s=np.zeros((28,28,4),np.uint8); Y,X=np.mgrid[0:28,0:28]; d=np.hypot(X-13.5,Y-13.5); s[d<13]=(140,36,64,255); s[d<11.4]=(200,60,72,255); l=crop(Q.seal()); m=l[...,3]>0; s[7:7+l.shape[0],8:8+l.shape[1]][m]=(255,214,164,255); return s
def icon_lantern(): s=np.zeros((28,28,4),np.uint8); Y,X=np.mgrid[0:28,0:28]; d=np.hypot(X-13.5,Y-14); s[d<13]=(150,110,60,150); s[d<9]=(255,220,150,190); l=Q.lantern_(); m=l[...,3]>0; s[1:27,5:22][m]=l[m]; return s
def opening():
    """the waterfall goes aside: 4 pictures, 48 wide like the water in The Field of the Great Sword"""
    L=[]
    for k in range(4):
        o=np.zeros((52,48,4),np.uint8); w=(4,9,14,17)[k]; rect(o,24-w,0,24+w,52,H('120c26')); rect(o,24-w+3,8,24+w-3,52,H('1c1438')); [rect(o,24-w-3,y,24-w+1+(y//3)%2,y+1,WATER[5 if (y//2)%3 else 4]) for y in range(52)]; [rect(o,24+w-1-(y//3)%2,y,24+w+3,y+1,WATER[5 if (y//2)%3 else 4]) for y in range(52)]
        for y in range(30,52): q=int((y-30)*.36*w/17); rect(o,24-q,y,24+q,y+1,H('5a4a3a')); rect(o,24-q//2,y,24+q//2,y+1,H('a88a58'))
        L.append(o)
    return row(L)
def step_stone(): o=np.zeros((14,30,4),np.uint8); Y,X=np.mgrid[0:14,0:30]; o[((X-14.5)/14.5)**2+((Y-7.5)/6.2)**2<1]=(*ROCK[1],255); o[((X-14.5)/14.)**2+((Y-5.5)/5.)**2<1]=(*ROCK[3],255); o[((X-12)/8.)**2+((Y-4.5)/2.6)**2<1]=(*ROCK[4],255); return o
def hatch():
    o=np.zeros((34,46,4),np.uint8); rect(o,0,2,46,34,STONE[1]); rect(o,0,2,46,4,STONE[4]); rect(o,0,2,2,34,STONE[3]); rect(o,4,6,42,30,H('120c22')); [rect(o,6,7+i*5,40,9+i*5,STONE[3-min(3,i//1)]) for i in range(4)]; rect(o,0,31,46,34,STONE[0]); return o
def tin(): o=np.zeros((14,14,4),np.uint8); rect(o,2,3,12,13,WATER[2]); rect(o,2,3,5,13,WATER[3]); rect(o,10,3,12,13,WATER[1]); rect(o,1,1,13,4,WATER[3]); rect(o,1,1,13,2,WATER[4]); rect(o,5,7,9,10,LINEN[3]); return o
def cupp(): o=np.zeros((10,12,4),np.uint8); rect(o,1,2,8,10,LINEN[3]); rect(o,6,2,8,10,LINEN[2]); rect(o,1,2,8,3,LINEN[1]); rect(o,8,4,10,5,LINEN[2]); rect(o,9,5,10,7,LINEN[2]); rect(o,8,7,10,8,LINEN[1]); return o
def can(): o=np.zeros((16,24,4),np.uint8); rect(o,8,4,19,15,IRON[2]); rect(o,8,4,11,15,IRON[3]); rect(o,16,4,19,15,IRON[1]); rect(o,8,4,19,5,IRON[3]); line(o,(8,11),(1,5),IRON[2],2); rect(o,0,3,3,6,IRON[3]); line(o,(10,4),(13,1),IRON[1]); line(o,(13,1),(17,4),IRON[1]); return o
def ink(): o=np.zeros((14,10,4),np.uint8); rect(o,3,0,7,4,LINEN[2]); rect(o,1,4,9,14,H('1a1430')); rect(o,1,4,3,14,H('4a3f78')); return o
def note(): o=np.zeros((14,12,4),np.uint8); c=(255,226,170); rect(o,4,1,6,11,c); rect(o,4,1,11,3,c); rect(o,9,1,11,9,c); rect(o,1,9,6,13,c); rect(o,7,7,11,11,c); return o
NIGHT=('5a5472','8a84a4','b8b2cc','dcd6e6','f6f2f4')
if __name__=='__main__':
    f=G+'weapons/weapon_sprites.json'; d=json.load(open(f))
    for n,o,g in(('post_stamp',stamp(),None),('last_lantern',lantern(),None)): save(o,G+f'weapons/{n}.png'); x=np.where(o[-3:,:,3].any(0))[0].mean()+.5; d[n]=dict(size=[o.shape[1],o.shape[0]],grip=[round(x,1),round(o.shape[0]*(.76 if n=='post_stamp' else .60),1)],source='quests')
    open(f,'w').write(json.dumps(d,indent=1)+'\n'); save(seal(),E+'fx_wax_seal.png'); save(letters(),E+'fx_letters.png'); save(icon_seal(),E+'seal_icon.png'); save(icon_lantern(),E+'lily_icon.png'); save(opening(),A+'water_door.png'); save(step_stone(),A+'step_stone.png'); save(hatch(),A+'hatch.png')
    for n,o in(('tin',tin()),('cup',cupp()),('can',can()),('ink',ink()),('note',note()),('lantern',Q.lantern_())): save(o,A+f'thing_{n}.png')
    # the one who came, as a shadow on the floor of the last room
    m=Q.friend(); h,w=m.shape; L=100; z=np.zeros((L,120,4),np.uint8)
    for yy in range(L):
        r=m[int(yy/L*h)]; f_=(1.15+(1-yy/L)*.75)*75/h; xs=np.arange(int(-w/2*f_),int(w/2*f_)); k=np.clip((xs/f_+w/2).astype(int),0,w-1); on=xs[r[k]]+56+int((L-yy)*.12); on=on[(on>=0)&(on<120)]; z[yy,on]=(14,6,30,255)
    save(z,A+'visitor.png'); g=Q.gardener(); BF.person('npc_gardener',g)
    old=HF.cloth(crop(HF.frames('player')['idle_down'][0]).copy(),('0e0a1c','1c1636','2e2656','483c7e','7466ac'),14); BF.person('npc_old_death',old)
    for n,src in(('npc_night_a','npc_elder_woman'),('npc_night_b','npc_wounded_man'),('npc_night_c','npc_young_woman'),('npc_night_d','npc_old_man')): BF.person(n,HF.cloth(crop(HF.npc(src)).copy(),NIGHT,14))
    BF.person('npc_tomas',HF.cloth(crop(HF.npc('npc_miller')).copy(),('2a2648','443e6c','6a6494','9a94bc','cac6de'),14))
    L=[E+'seal_icon.png',E+'lily_icon.png',E+'fx_wax_seal.png',E+'fx_letters.png',G+'weapons/post_stamp.png',G+'weapons/last_lantern.png',A+'water_door.png',A+'hatch.png',A+'thing_tin.png',A+'thing_can.png',A+'thing_lantern.png',A+'visitor.png']+[G+f'characters/npcs/{n}/{n}.png' for n in('npc_gardener','npc_old_death','npc_night_a','npc_night_b','npc_night_c','npc_night_d','npc_tomas')]
    c=Image.new('RGB',(1500,700),(84,110,100)); x=y=4; r=0
    for p in L:
        i=Image.open(p).convert('RGBA'); i=i.resize((i.width*2,i.height*2),0)
        if x+i.width>1490: x=4; y+=r+6; r=0
        c.paste(i,(x,y),i); x+=i.width+10; r=max(r,i.height)
    c.save('/tmp/h/fx.png')
