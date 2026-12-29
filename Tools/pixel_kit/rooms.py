"""One standard house interior: always the same room, the same door and the same grid. Only colours and furniture change."""
from kit2 import *
RW,RH,WL=208,110,42          # floor size and height of the back wall, in big pixels
def bed(c):
    o=cv(32,48); rect(o,0,0,32,14,WOOD[3]); rect(o,0,0,32,3,WOOD[4]); rect(o,2,6,30,14,WOOD[1]); rect(o,1,12,31,44,LINEN[3]); rect(o,4,13,28,21,LINEN[3]); rect(o,4,20,28,22,LINEN[1]); rect(o,5,14,27,16,(255,250,246))
    for y in range(24,44): rect(o,1,y,31,y+1,c[3 if y<27 else 2 if (y//4)%2 else 1])
    rect(o,1,24,31,25,LINEN[2]); rect(o,0,42,32,48,WOOD[2]); rect(o,0,42,32,44,WOOD[4]); rect(o,0,46,32,48,WOOD[0]); return outline(o)
def table(w=52,top=None):
    o=cv(w,34); rect(o,3,20,7,34,WOOD[1]); rect(o,w-7,20,w-3,34,WOOD[1]); rect(o,0,4,w,22,WOOD[3]); rect(o,0,4,w,5,WOOD[4]); [rect(o,0,y,w,y+1,WOOD[2]) for y in(10,16)]; rect(o,0,22,w,25,WOOD[1])
    if top: rect(o,w//2-9,4,w//2+9,24,top[2]); rect(o,w//2-9,4,w//2-7,24,top[3]); [dot(o,x,24,top[3]) for x in range(w//2-9,w//2+9,2)]
    rect(o,8,8,16,12,STONE[3]); rect(o,9,8,15,10,FIRE[2]); rect(o,8,12,16,13,STONE[1]); rect(o,w-15,5,w-12,12,LINEN[3]); dot(o,w-14,3,FIRE[4]); dot(o,w-14,4,FIRE[3]); rect(o,w-17,12,w-10,14,STONE[2]); return outline(o)
def stool(): o=cv(13,14); rect(o,1,6,3,14,WOOD[1]); rect(o,10,6,12,14,WOOD[1]); rect(o,0,1,13,7,WOOD[3]); rect(o,0,1,13,2,WOOD[4]); rect(o,0,7,13,8,WOOD[0]); return outline(o)
def hearth():
    o=cv(48,60); stones(o,4,0,44,24,3,5); stones(o,0,20,48,58,4,6); rect(o,0,18,48,23,WOOD[3]); rect(o,0,18,48,19,WOOD[4]); rect(o,0,22,48,23,WOOD[0]); rect(o,10,30,38,58,FLOOR[0])
    for x in range(28): h=int(4*math.sin(x/27*math.pi)); rect(o,10+x,30-h,11+x,31,FLOOR[0])
    line(o,(14,55),(33,52),WOOD[2],4)
    for k,sc in enumerate((1,.75,.5,.28)): m=pmask(o,[(24+(x-18)*sc*.85,54+(y-26)*sc) for x,y in((18,4),(13,12),(9,18),(10,24),(14,27),(23,27),(27,22),(26,14),(22,10))]); o[m]=(*FIRE[k+1],255)
    for x,c in((8,LILAC),(20,STONE),(32,FIRE)): rect(o,x,12,x+5,18,c[2]); rect(o,x,12,x+5,13,c[3])
    return outline(o[12:])
def shelf(seed=1):
    q=rnd(seed); o=cv(44,50); rect(o,0,0,44,50,WOOD[1]); rect(o,0,0,44,3,WOOD[4]); rect(o,0,0,3,50,WOOD[3]); rect(o,41,0,44,50,WOOD[2])
    for y in(4,19,34):
        rect(o,3,y,41,y+13,WOOD[0]); rect(o,3,y+12,41,y+15,WOOD[3]); x=5
        while x<38:
            k=q.randint(4); w=[3,4,6,2][k]; h=[10,8,7,9][k]; c=[CLOTH,WATER,THATCH,LEAF,LILAC,STONE][q.randint(6)]
            if x+w<40: rect(o,x,y+12-h,x+w,y+12,c[2]); rect(o,x,y+12-h,x+1,y+12,c[3]); 
            x+=w+(q.randint(3) if k else 0)+1
    return outline(o)
def drawers(): 
    o=cv(34,32); rect(o,0,4,34,32,WOOD[2]); rect(o,0,0,34,6,WOOD[3]); rect(o,0,0,34,1,WOOD[4]); [(rect(o,3,y,31,y+7,WOOD[3]),rect(o,3,y+6,31,y+7,WOOD[1]),rect(o,15,y+3,19,y+5,THATCH[4])) for y in(8,16,24)]; return outline(o)
def pot(): 
    o=cv(18,28); 
    for i,(x,h) in enumerate(((9,18),(4,13),(14,14),(6,17),(12,17))): line(o,(9,20),(x,20-h),LEAF[2+i%2],2); rect(o,x-2,19-h,x+2,22-h,LEAF[3+i%2])
    rect(o,3,18,15,28,THATCH[1]); rect(o,2,17,16,20,THATCH[2]); rect(o,3,20,6,28,THATCH[2]); return outline(o)
def rug(w,h,c): 
    o=cv(w,h); rect(o,0,0,w,h,c[1]); rect(o,2,2,w-2,h-2,c[2]); rect(o,5,5,w-5,h-5,c[1]); rect(o,7,7,w-7,h-7,c[2])
    for x in range(12,w-10,11): [rect(o,x-k,h//2-3+abs(0)+k-0,x+k+1,h//2-2+k,c[3]) for k in range(4)]; [rect(o,x-k,h//2+4-k,x+k+1,h//2+5-k,c[3]) for k in range(3)]
    for y in range(0,h,2): dot(o,0,y,LINEN[2]); dot(o,w-1,y,LINEN[2])
    return o
def room(kind=0,fire=True):
    """returns the picture (320 x 180 big pixels) and things that stand in it"""
    c=[CLOTH,WATER[:4],LEAF[:4],THATCH[:4]][kind]; R=np.zeros((180,320,3),np.uint8); R[:]=H('1a1836'); X0=(320-RW)//2; Y0=12+WL; Y1=Y0+RH; q=rnd(kind+5); L=[]
    for y in range(180): R[y,:]=mix(np.array(H('151430'),float),H('2a2250'),y/180*.8)
    t=np.dstack([R,np.full(R.shape[:2],255,np.uint8)])
    # floor boards
    for j in range(0,RH):
        r_=j//9; 
        for x in range(RW): s=(x+r_*37)%58; k=3 if (r_*7+(x+r_*37)//58*3)%4 else 2; k=1 if j%9==8 else k; k=max(1,k-1) if s==0 else k; t[Y0+j,X0+x,:3]=mix(np.array(WOOD[k],float),WALL[1],.18)
    for _ in range(150): x,y=q.randint(X0+2,X0+RW-8),q.randint(Y0+4,Y1-2); t[y,x:x+q.randint(2,6),:3]=(t[y,x,:3]*.92).astype(np.uint8)
    # back wall
    rect(t,X0,Y0-WL,X0+RW,Y0,WALL[2]); 
    for x in range(X0,X0+RW,8): rect(t,x,Y0-WL,x+4,Y0-10,mix(np.array(WALL[2],float),c[2],.20).astype(int))
    rect(t,X0,Y0-WL,X0+RW,Y0-WL+5,WOOD[1]); rect(t,X0,Y0-WL+4,X0+RW,Y0-WL+5,WOOD[0]); rect(t,X0,Y0-10,X0+RW,Y0,WOOD[2]); rect(t,X0,Y0-10,X0+RW,Y0-9,WOOD[4]); rect(t,X0,Y0-2,X0+RW,Y0,WOOD[0])
    for x in(X0,X0+RW//3,X0+2*RW//3,X0+RW-5): rect(t,x,Y0-WL,x+5,Y0,WOOD[2]); rect(t,x,Y0-WL,x+1,Y0,WOOD[3])
    rect(t,X0-6,Y0-WL-4,X0+RW+6,Y0-WL,WOOD[0]); rect(t,X0-6,Y0-WL-4,X0,Y1+4,WOOD[0]); rect(t,X0+RW,Y0-WL-4,X0+RW+6,Y1+4,WOOD[0]); rect(t,X0-6,Y1,X0+RW+6,Y1+6,WOOD[0]); rect(t,X0-6,Y0-WL-4,X0+RW+6,Y0-WL-3,WOOD[1])
    for j in range(7): t[Y0+j,X0:X0+RW,:3]=mix(t[Y0+j,X0:X0+RW,:3].astype(float),(60,40,100),.34-j*.045)
    # the exit: always in the middle of the lower wall, with a mat and daylight
    dx=X0+RW//2; rect(t,dx-13,Y1-1,dx+13,Y1+6,THATCH[3]); rect(t,dx-13,Y1+4,dx+13,Y1+6,THATCH[4]); rect(t,dx-13,Y1-11,dx+13,Y1-1,c[1]); rect(t,dx-11,Y1-9,dx+11,Y1-3,c[2]); [rect(t,x,Y1-7,x+2,Y1-5,c[3]) for x in range(dx-9,dx+9,4)]
    for k in range(18): w=13+k//2; t[Y1-12-k,dx-w:dx+w,:3]=mix(t[Y1-12-k,dx-w:dx+w,:3].astype(float),FIRE[4],.26*(1-k/18))
    # rug and two windows, always in the same places
    paste(t,rug(76,44,c),X0+RW//2-38,Y0+34)
    for wx in(X0+50,X0+RW-66):
        o=cv(34,32); window(o,10,6,15,15,True,kind not in(1,3)); [rect(o,10,6+j,25,7+j,mix(np.array(WATER[3],float),LINEN[3],j/18).astype(int)) for j in range(15)]; rect(o,17,6,18,21,WOOD[1]); rect(o,10,13,25,14,WOOD[1]); paste(t,o,wx-10,Y0-WL+4)
        for k in range(26): t[Y0+4+k,wx+k//3:wx+15+k//2,:3]=mix(t[Y0+4+k,wx+k//3:wx+15+k//2,:3].astype(float),FIRE[4],.20*(1-k/26))
    P=lambda name,o,x,y: L.append((name,o,X0+x,Y0+y))
    P('hearth',hearth(),RW//2,6); P(f'table_{kind}' if kind!=1 else 'table_plain',table(top=c if kind!=1 else None),RW//2,70); P('stool',stool(),RW//2-38,66); P('stool',stool(),RW//2+38,66)            # the fixed heart of every house
    if kind==0: P('bed_0',bed(CLOTH),20,54); P('shelf_a',shelf(1),RW-26,14); P('drawers',drawers(),RW-20,70); P('pot',pot(),12,RH-6); P('pot',pot(),RW-12,RH-6)
    if kind==1: P('bed_1',bed(WATER),20,54); P('bed_1',bed(WATER),RW-20,54); P('drawers',drawers(),20,92); P('crate',crate(16),RW-32,RH-6); P('crate',crate(16),RW-14,RH-10); P('barrel',barrel(),RW-14,RH-26)
    if kind==2: P('shelf_b',shelf(4),26,14); P('shelf_c',shelf(7),RW-26,14); P('bed_2',bed(LEAF),RW-20,84); P('hay_small',hay(.7),22,RH-8); P('barrel',barrel(),12,62); P('crate',crate(16),28,64)
    if kind==3: P('shelf_a',shelf(1),26,14); P('drawers',drawers(),RW-20,24); P('hay_small',hay(.7),22,RH-8); P('hay_small',hay(.7),46,RH-5); P('crate',crate(16),RW-32,RH-6); P('crate',crate(16),RW-14,RH-8); P('crate',crate(16),RW-14,RH-24); P('barrel',barrel(),RW-14,58); P('barrel',barrel(),12,60)
    # firelight in steps
    fy,fx=np.mgrid[0:180,0:320]; d=np.hypot(fx-(X0+RW//2),(fy-Y0-6)*1.25); inside=(fx>=X0)&(fx<X0+RW)&(fy>=Y0-WL)&(fy<Y1)
    for r_,a in((70,.10),(48,.12),(28,.16)) if fire else (): m=inside&(d<r_); t[m,:3]=mix(t[m,:3].astype(float),FIRE[2],a)
    far=inside&(d>104); t[far,:3]=mix(t[far,:3].astype(float),(60,44,110),.16)
    return t,L,(X0,Y0,Y1)
