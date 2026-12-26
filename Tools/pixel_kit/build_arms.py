"""After the clothes: the arm of every outfit as a small strip: sleeve, bracer, hand.
player.gd bends it to the handle of the weapon. Also makes the sheets without arms for the painted clothes.   python build_arms.py [all]"""
import os,sys,json,subprocess,math,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.normpath(os.path.join(H,'..','..','Game','assets','characters'))
if 'all' in sys.argv:
    subprocess.run([sys.executable,os.path.join(H,'..','art_pipeline','build_armor.py')],check=True)
    for n in('kingcloak','lilycloak','ashcloak','wanderer','cosmic','deathrobe'):
        for k in('player','free'): subprocess.run([sys.executable,f'{H}/build_{n}.py'],check=True,env=dict(os.environ,SHEET=k))
N=17; H2=lambda v:(int(v[:2],16),int(v[2:4],16),int(v[4:],16),255); HAND=('e6c0aa','dcb4a0','b98478')
# light, middle, dark of sleeve and bracer
COL=dict(player_cosmic=(('5a44b0','3f2f8a','1d1642'),('dcae66','8468d4','2c2163')),player=(('d2c4bc','bcaca8','93828a'),('7a626a','5e4a54','3f3040')),player_ironfang=(('c4bccc','a79eb4','7d748e'),('7a626a','5e4a54','3f3040')),player_king=(('e89058','d0603f','9a3040'),('8c3044','6a2036','45152c')),player_lily=(('fbfafe','e0dcf0','b0a8d2'),('aea6d6','8a82ba','5a4c90')),
 player_ash=(('7a6a88','5f506c','453850'),('4c3e58','382c46','241c30')),player_wanderer=(('ece6f0','cfc6d8','a498b6'),('7a626a','5e4a54','3f3040')),player_death=(('5b4b63','42354d','2d2435'),('3a2e44','2a2033','1c1624')))
for d,(sl,br) in COL.items():
    o=np.zeros((5,N,4),np.uint8)
    for x in range(N):
        if x<8: rows=[(0,sl[0]),(1,sl[0]),(2,sl[1]),(3,sl[1]),(4,sl[2])] if 1<=x<=6 else [(1,sl[0]),(2,sl[1]),(3,sl[2])]
        elif x<13: rows=[(1,br[0]),(2,br[1]),(3,br[2])]
        else: rows=[(0,HAND[0]),(1,HAND[0]),(2,HAND[1]),(3,HAND[2])] if x<16 else [(1,HAND[1]),(2,HAND[2])]
        for y,c in rows: o[y,x]=H2(c)
    if d in('player','player_wanderer','player_lily'): o[2,3]=o[3,5]=H2(sl[2])
    Image.fromarray(o).save(f'{C}/{d}/arm.png')
if os.path.isdir('/tmp/wd'):
    D=[d for d in sorted(os.listdir(C)) if d.startswith('player')]; q=Image.new('RGB',(18*14+10,len(D)*80),(84,82,110))
    for i,d in enumerate(D): m=Image.open(f'{C}/{d}/arm.png').resize((17*14,70),0); q.paste(m,(5,i*80+5),m)
    q.save('/tmp/wd/arms.png'); print(D)
