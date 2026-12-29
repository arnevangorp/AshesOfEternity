"""After the clothes: the arm of every outfit as a small strip: sleeve, bracer, hand.
player.gd bends it to the handle of the weapon. Also makes the sheets without arms for the painted clothes.   python build_arms.py [all]"""
import os,sys,json,subprocess,math,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.normpath(os.path.join(H,'..','..','Game','assets','characters'))
if 'all' in sys.argv:
    subprocess.run([sys.executable,os.path.join(H,'..','art_pipeline','build_armor.py')],check=True)
    for n in('kingcloak','lilycloak','ashcloak','wanderer','cosmic','deathrobe'):
        for k in('player','free'): subprocess.run([sys.executable,f'{H}/build_{n}.py'],check=True,env=dict(os.environ,SHEET=k))
    subprocess.run([sys.executable,f'{H}/build_drop_armor.py'],check=True); subprocess.run([sys.executable,f'{H}/build_olddeath_clothes.py'],check=True)
# The picture of one arm: 20 along (10 sleeve, 7 bracer, 3 hand), 7 across from the light side to the dark side.
H2=lambda v:np.array([int(v[k:k+2],16) for k in(0,2,4)],float); HAND=('f3d6c2','e6c0aa','dcb4a0','b98478','94615c'); GLOVE=dict(player_blackcloak=('8e97ad','7c869c','616a80','4b5266','363b4b'))     # the hand, or a glove
# light, middle, dark of the sleeve; the same of the bracer; colour of the cuff; straps and buckles
COL=dict(player=(('d2c4bc','a99a9a','6f6070'),('8a7074','5e4a54','352a38'),'8f8088','b9a08c'),player_ironfang=(('cfc6d8','a598ae','5d5270'),('92706a','68505c','3a2c3c'),'9d9a5c','d0b48a'),
 player_king=(('e89058','c0503f','7a2438'),('8c3044','5e1c32','35102a'),'f0b45c','f0b45c'),player_lily=(('fbfafe','cfc8e6','8c84b8'),('aea6d6','7d74b4','4a3c80'),'e6d39a','f4ecd0'),
 player_ash=(('8a7a90','5f506c','332842'),('5a4a66','382c46','1e1628'),'bdb0b8','ddd2ce'),player_wanderer=(('ece6f0','b9afca','71688e'),('8a6e72','5e4a54','352a3a'),'68688b','dccabb'),
 player_cosmic=(('6a54c4','3a2c84','1a1240'),('8468d4','4a389c','21184e'),'dcae66','f2cf86'),player_blackcloak=(('363b4b','181a24','07070b'),('363b4b','181a24','07070b'),'0e0f16','363b4b'),player_death=(('5b4b63','3c3048','1e1828'),('4a3b54','2e2438','150f1c'),'8d7c92','c9b8c0'),player_olddeath=(('7466ac','483c7e','2e2656'),('2e2656','1c1636','0e0a1c'),'483c7e','7466ac'),
 player_highorc=(('a5796c','6f4a4a','33242e'),('c2a4b0','7a5f78','33243a'),'857d5c','ecd6d0'),player_ashbound=(('7d6480','3f2e45','17111d'),('a38a9e','5b4560','291d30'),'a96462','ff8a34'))
def ramp(c,n=9):
    a=[H2(v) for v in c]; k=np.linspace(0,len(a)-1,n); return [a[int(q)]+(a[min(len(a)-1,int(q)+1)]-a[int(q)])*(q-int(q)) for q in k]
for d,(sl,br,cuff,strap) in COL.items():
    S_,B_,H_=ramp(sl),ramp(br),ramp(GLOVE.get(d,HAND)); cf,st=H2(cuff),H2(strap); o=np.zeros((7,20,4),np.uint8); o[...,3]=255
    for y in range(7):
        for x in range(20):
            tone=y+1.                                                # 1 light .. 7 dark
            if x<10:
                if x<2: tone+=2.2-x                                  # in the shadow of the shoulder
                q=x+y*.62                                            # folds run slanting around the arm, close together at the elbow
                for at in(3.6,6.6,8.8,11.2): tone+=1.9 if abs(q-at)<.5 else -1.1 if .5<=q-at<1.4 else 0
                c=S_[int(np.clip(round(tone),0,8))]
            elif x<17:
                c=B_[int(np.clip(round(tone),0,8))]
                if x==10: c=cf*(1.08-.09*y)
                elif x==11: c=B_[8]
                elif x in(13,15): c=B_[int(np.clip(round(tone-2.2),0,8))] if y!=2 else st
                elif x==16: c=B_[int(min(8,tone+2))]
            else:
                tone+=1.6 if (y in(2,4) and x>17) else 0              # between the fingers
                c=H_[int(np.clip(round(tone),0,8))]
            o[y,x,:3]=np.clip(c,0,255)
    Image.fromarray(o).save(f'{C}/{d}/arm.png')
if os.path.isdir('/tmp/wd'):
    D=[d for d in sorted(os.listdir(C)) if d.startswith('player')]; q=Image.new('RGB',(20*14+10,len(D)*108),(84,82,110))
    for i,d in enumerate(D): m=Image.open(f'{C}/{d}/arm.png').resize((20*14,98),0); q.paste(m,(5,i*108+5),m)
    q.save('/tmp/wd/arms.png'); print(D)
