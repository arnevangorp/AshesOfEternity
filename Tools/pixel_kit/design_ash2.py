"""Design of the volcano, level 1, place 2: the factory. It is cut into the mountain: the gallery lies as high as the terrace on both sides, the hall as high as the yard,
and the lava of the crater runs beside it. In at the front, over two floors, out on the other side. Layout after ConceptArt/Volcano_level2.png."""
import os; os.environ['PLACE']='99x60x1.9'
from factory_kit import *; from ash_place import *; import palace_kit as PK
J2,K2_,J1,K1_=11,5,21,9                              # grid rows: edge of the upper terrace, its height, edge of the gallery terrace, its height
R=lambda px:px/SN                                      # drawing pixels -> plan
yt,yg,ye,yh=J2*16+8,(J2+K2_)*16+8,J1*16+8,(J1+K1_)*16+8; yb=yh+7*16; x0,x1=32*16,79*16   # roof, floor of the gallery, its edge, floor of the hall, end of the hall
YT,YG,YE,YH,YB,X0,X1=map(R,(yt,yg,ye,yh,yb,x0,x1)); E0,E1=618,700
def crag(o,x,y,w,h,seed): p=trim(basalt(w,h,seed)); paste(o,p,int(x-p.shape[1]/2),int(y-p.shape[0]))
def inside(s):
    o=s.o; f=lambda x:int(round(x*SN)); b=np.zeros((Hh,W),bool); b[yt:yh+1,x0:x1]=True; r=rnd(4); Y,X=np.mgrid[0:Hh,0:W]
    # the floor of the hall runs out into the yard and gets lost under the ash
    nz=ndi.zoom(r.rand(Hh//20+3,W//20+3),20,order=1)[:Hh,:W]; far=yb+14+34*nz-26*np.clip(np.abs(X-(x0+x1)/2)/((x1-x0)/2),0,1)**4; yard=(X>=x0+4)&(X<x1-4)&(Y>=yh)&(Y<far)&~s.wet&~s.facef; t=o.copy(); floorplates(t,x0,yh,x1,yb+60,5); fade=np.clip((Y-(yb-24))/54.,0,1); hole=(nz2:=ndi.zoom(rnd(9).rand(Hh//8+3,W//8+3),8,order=1)[:Hh,:W])<fade*.8; on=yard&~(hole&(Y>yb-24)); o[on]=t[on]; e=on&~np.roll(on,-1,0)&(Y>yh+4); o[e]=(*FL[0],255); s.yard=on
    plates(o,x0,yt,x1,yg,3,IR,(1,1,2)); plates(o,x0,ye,x1,yh,7,IR,(1,1,2),30,34); o[ye:yh,x0:x1,:3]=mix(o[ye:yh,x0:x1,:3].astype(float),(34,20,40),.22).astype(np.uint8); floorplates(o,x0,yg,x1,ye,3)
    bricks_(o,f(748),ye+8,f(1112),yh,5,BR,.28)
    for x in(816,1036): mouth(o,f(x),yh,66,72,x)
    for x in(560,700,1132,1300): pillar_(o,f(x),ye+6,yh+2)
    for x in(1168,1216,1264): pane(o,f(x),ye+34,18,18,1,x)
    pane(o,f(646),ye+34,18,18,1,7)
    for x in(600,690,900,1006,1090,1226): pillar_(o,f(x),yt+8,yg+2)
    for x in(716,740,1030,1054): pane(o,f(x),yt+22,16,18,1,x)
    girder(o,x0,yt,x1,10); girder(o,x0,yt+10,x1,4,IR)
    h0,h1=f(884),f(968); o[yg+8:ye,h0:h1,:3]=np.array(H('2a1a2e')); plates(o,h0,yg+8,h1,ye,9,BR,(0,1),22,20); o[yg+8:ye,h0:h1,:3]=mix(o[yg+8:ye,h0:h1,:3].astype(float),(30,16,30),.45).astype(np.uint8); floorplates(o,h0-4,ye-34,h1+4,ye,8); rect(o,h0,ye-36,h1,ye-33,BZ[3]); girder(o,x0,ye,x1,8); rect(o,x0,ye+8,x1,ye+12,IR[0]); rect(o,h0-3,yg+8,h0,ye-34,BZ[3]); rect(o,h1,yg+8,h1+3,ye-34,BZ[2])
    # the rock closes over the factory: broken edge of stone around it instead of a wall
    for side,xe in((-1,x0),(1,x1)):
        for j,(ya,yz) in enumerate(((yt-14,yg-2),(ye-2,yh+2))):
            m=np.zeros((Hh,W),bool); edge=5+7*ndi.zoom(rnd(20+j+side).rand(Hh//14+3),14,order=1)[:Hh]; q=(X-xe)*-side; m=(q>=-10)&(q<edge[:,None])&(Y>=ya)&(Y<yz); k=m&(q>-2); L=.45-q/22.+(clump(Hh,W,31+j,3)-.5)*.4; tone(o,k,np.clip(L if side<0 else L-.12,0,1),ROCK,5+j,.1); sh=(q>=edge[:,None])&(q<edge[:,None]+7)&(Y>=ya+10)&(Y<yz)&b; o[sh,:3]=(o[sh,:3]*.62).astype(np.uint8)
        rect(o,xe-(9 if side<0 else 1),yg-7,xe+(1 if side<0 else 9),yg,BZ[2]); rect(o,xe-(9 if side<0 else 1),yg-7,xe+(1 if side<0 else 9),yg-5,BZ[4]); rect(o,xe-(9 if side<0 else 1),ye,xe+(1 if side<0 else 9),ye+8,BZ[1])
    # worn plates where the gallery meets the terrace
    for xa,xz in((x0-34,x0+2),(x1-2,x1+36)):
        t=o.copy(); floorplates(t,xa,yg+4,xz,ye-6,6); d=(X-xa)/36. if xa<x0 else (xz-X)/36.; m=(X>=xa)&(X<xz)&(Y>=yg+6)&(Y<ye-8)&(nz2<d*1.15); o[m]=t[m]
    for x,y,rr,a in((816,YH-30,96,.40),(1036,YH-30,96,.40),(926,YH+20,90,.34),(730,YT+60,70,.2),(1150,YT+60,84,.26)): z=o.copy(); F.halo(z,f(x),y*SN,rr,np.array((255,160,70),float),a,6,m=b|on); q=b|on; o[q]=z[q]
    s.house=b; s.noplants=ndi.binary_dilation(b|on,np.ones((3,3)),iterations=3); s.noplants[yg-4:ye+4,x0-40:x1+40]=True; s.noforest|=ndi.binary_dilation(b,np.ones((3,3)),iterations=4)|ndi.binary_dilation(on,np.ones((3,3)),iterations=5)
    w=np.zeros((Hh,W),bool); w[yg+6:ye-2,x0-10:x1+10]=True; w[yg+6:ye-36,h0:h1]=False; w[ye-4:yh+8,f(566):f(622)]=True; w[yh+6:yb+20,x0+8:x1-8]=True; s.inwalk=w
def plan():
    s=Ash(37); s.add({k:(lambda f=f:trim(f() if callable(f) else f)) for k,f in FAC.items()}); s.pic['railing']=railing(56)
    LV=new(); [stroke(LV,p,w) for p,w in(([(452,-20),(452,560),(452,630),(464,676),(506,710),(562,726),(594,744),(602,790),(602,822),(602,880),(612,920),(648,970),(700,1020)],68),([(456,620),(474,664),(520,694),(570,712),(600,744),(602,790),(602,822),(602,880),(616,924),(656,974),(720,1030)],84),([(470,650),(520,688),(566,700),(590,724)],112),([(1452,520),(1452,590),(1446,626),(1418,652),(1386,676),(1374,716),(1374,782),(1374,850),(1362,890),(1340,920),(1360,960)],76),([(1446,618),(1418,646),(1390,668)],100),([(1340,960),(1480,980),(1700,960)],110))]
    path=new(); P_=(([(86,530),(88,600),(120,690),(210,760),(330,800),(460,822),(590,822),(740,822)],44),([(740,822),(720,760),(668,716),(660,650)],44),([(740,822),(880,830),(1020,800),(1130,770),(1240,776),(1390,786),(1520,770)],40),([(530,316),(440,316),(340,322),(240,322),(180,316)],38),([(1322,316),(1430,318),(1520,324),(1586,310),(1590,284)],40))
    for p,w in P_: stroke(path,p,w)
    keep=new(); [stroke(keep,p,w+52) for p,w in P_]
    for a in((230,720,200,70),(820,760,220,90),(1130,730,170,60),(200,318,130,44),(1540,322,120,40),(1560,680,130,110),(330,610,170,80),(940,680,380,46)): ell(keep,*a)
    poly(keep,[(int(X0)-60,int(YG)+2),(int(X1)+60,int(YG)+2),(int(X1)+60,int(YE)),(int(X0)-60,int(YE))])
    e1,e2=R(J1*16+4),R(J2*16+4); T1=poly(new(),[(-20,-90),(1720,-90),(1720,e1+34),(1610,e1+34),(1560,e1+18),(1480,e1+16),(1420,e1),(420,e1),(330,e1),(280,e1+18),(160,e1+18),(100,e1),(-20,e1)]); T2=poly(new(),[(-20,-90),(1720,-90),(1720,e2+18),(1660,e2+18),(1640,e2),(440,e2),(300,e2),(250,e2+17),(100,e2+17),(60,e2),(-20,e2)])
    s.terrain(LV,path,keep,[(T1,K1_),(T2,K2_)],falls=((2,452,e2),(1,452,e1)),stairs=(),bridges=((602,822,3,'iron'),(1374,782,3,'iron'),(452,318,2,'iron')),deep=3); s.noforest=np.zeros((Hh,W),bool); s.bad=s.verify(); s.before=s.o.copy(); inside(s); return s
def furnish(s):
    I=s.item; o=s.o; pi=lambda p,w=11,hot=():pipe(o,[(x*SN,y*SN) for x,y in p],w,IR,[(x*SN,y*SN) for x,y in hot]); free=dict(over=True)
    # ---- on the roof, half in the rock
    top=YT+3
    for n,x in(('stack_a',566),('tank_b',622),('tank_b',684),('stack_b',752),('stack_b',800),('rooftower',930),('tank',1086),('gear',1160),('stack_a',1222),('stack_b',1272)): I(n,x,top,0,0,True,True); s.box.append((*s.rect(s.get(n),x,top),n))
    pi([(500,150),(596,150)],10); pi([(660,166),(740,166)],9)
    # ---- the pipes come out of the mountain and run along it
    pi([(150,YE+70),(150,YE+34),(386,YE+34),(386,YE+96)],12,((150,YE+56),(386,YE+76))); pi([(X1-6,YE+64),(1372,YE+64),(1372,YE+130)],12,((1372,YE+104),)); pi([(1500,YE+60),(1600,YE+60),(1600,YE+150)],12,((1600,YE+110),))
    p=cv(56,56); Y,X=grid(p); d=np.hypot(X-27.5,Y-27.5); tone(p,d<27,.8-(X-28)/60.-(Y-28)/60.,IR,3,.05); tone(p,d<20,.2-(Y-28)/90.,[H('2a1826'),FIRE[0],FIRE[1]],4,.1); s.dec.append((p,1452*SN-28,(YE+96)*SN)); s.rec.append(('dec','outlet',p,1452*SN-28,(YE+96)*SN)); fl=[lavafall(30,int((YH-YE-96)*SN)-20,k) for k in range(6)]; s.dec.append((fl[0],1452*SN-fl[0].shape[1]/2,(YE+96)*SN+34)); s.rec.append(('fall',fl,1452*SN-fl[0].shape[1]/2,(YE+96)*SN+34)); s.light(1452,YE+130,60,(255,150,70),.45); s.box.append((1452*SN-30,(YE+96)*SN,1452*SN+30,YH*SN+10,'outlet'))
    # ---- way in from the village: a tunnel, and two furnace houses against the cliff
    I('tunnel',86,YH+18,0,.3,True)
    I('smelter_b',228,YH+96,0,.3); I('smelter',372,YH+88,0,.3) if 0 else None; s.light(228,YH+70,60,(255,150,70),.42)
    for n,x,y in(('cratepile',340,YH+60),('barrel',376,YH+62),('mold',352,YH+110)): I(n,x,y)
    # ---- west terrace: the hidden chest between fire crystals
    I('chest',150,310); s.light(150,300,34,(255,210,110),.5)
    for n,x,y in(('ecry_a',92,322),('ecry_b',192,362),('ecry_b',128,354),('ecry_a',262,370),('ecry_b',344,358)): I(n,x,y,0,.4); s.light(x,y-14,24,(255,170,80),.35)
    # ---- way out
    I('lavagate',1590,286,0,.3,True); s.light(1590,250,60,(255,170,70),.5); I('cratepile',1382,354); I('ecry_a',1500,364); I('ecry_b',1640,360)
    # ---- yard
    for x,y in((160,800),(400,776),(500,862),(800,790),(1010,846),(1190,720),(1284,826),(1480,820),(300,292),(1474,286)): I('lamppost',x,y,0,.5); s.light(x,y-44,26,(255,200,110),.42)
    I('crane2',1560,716); I('cratepile',1620,790); I('cart',1100,846); I('crate',850,880); I('barrel',872,882); I('cratepile',930,884); I('ecry_b',1180,850); I('barrel',1240,824) if 0 else None; I('crate',1052,714); I('barrel',1074,716); I('ecry_a',250,850); I('mold',860,716); I('mold',930,730); I('cratepile',1010,712); I('orecart2',1060,850) if 0 else None; I('mold',1290,716); I('cratepile',1226,712); I('cart',780,712) if 0 else None
    # ---- hall
    st=s.get('istairs'); s.dec.append((st,594*SN-st.shape[1]/2,(YH+5)*SN-st.shape[0])); s.rec.append(('dec','istairs',st,594*SN-st.shape[1]/2,(YH+5)*SN-st.shape[0])); s.box.append((*s.rect(s.get('istairs'),594,YH+5),'istairs')); I('ladle',926,YH+38,0,0,True,True); I('mold',926,YH+46,0,0,True,True); s.box.append((*s.rect(s.get('mold'),926,YH+46),'mold')); s.light(926,YH+34,40,(255,190,90),.5)
    IN=dict(road=True); I('conveyor_b',1090,YH+44,0,.9,**IN); I('boiler',1236,YH+16,0,.95,**IN); I('cratepile',690,YH+16,0,.4,**IN); I('barrel',730,YH+14,0,.4,**IN); I('lever',1286,YH+76,0,.5,**IN); s.light(1286,YH+58,18,(255,90,70),.5)
    # low broken wall in front, with the way in
    for a,z in((x0+6,int(E0*SN)-14),(int(E1*SN)+20,x1-8)):
        xx=a; q=rnd(int(a))
        while xx<z-10:
            w_=min(z-xx,q.randint(26,64)); h_=q.randint(9,17); p=cv(w_,h_+8); bricks_(p,0,6,w_,h_+8,int(xx)); rect(p,0,4,w_,8,BZ[2]) if h_>12 else None; rect(p,0,4 if h_>12 else 6,w_,5 if h_>12 else 7,BZ[4] if h_>12 else BR[4]); s.props.append((yb+10,xx+w_/2,yb+10,p,0)); s.rec.append(('put',p,xx+w_/2,yb+10,0,0,0)); s.box.append((xx,yb-10,xx+w_,yb+10,'low wall')); xx+=w_+(q.randint(8,22) if q.rand()<.45 else 0)
    for x in(E0-6,E1+6): p=cv(16,54); pillar_(p,3,6,54,9); rect(p,0,0,16,8,BZ[3]); rect(p,0,0,16,2,BZ[4]); s.item(p,x,YB+10,0,.4,True,False,'gatepost')
    # ---- gallery
    I('irondoor_shut',650,YG+3,0,0,True,True); I('gear_b',860,YT+44,0,0,True,True); I('conveyor',806,YG+22,0,.95,True); I('lever',1000,YG+20,0,.5,True); I('boiler',1150,YG+12,0,.95,True); I('cratepile',1270,YG+14,0,.4,True); pi([(1150,YT+30),(1150,YT+24),(1246,YT+24),(1246,YG-8)],8)
    for a,z in((626,880),(976,1318)):
        x=a+30
        while x<z-10: s.put('railing',x,YE-1,0,0); x+=56/SN
    # ---- who works here
    for k,x,y,f in(('worker',400,836,0),('worker',596,826,0),('magma_ball',700,764,0),('lizard',960,836,0),('worker',880,836,1),('worker',1150,790,1),('lizard',1250,800,1),('magma_ball',310,846,0),('worker',752,YH+74,0),('golem',846,YH+102,0),('worker',1010,YH+92,1),('worker',1180,YH+84,1),('worker',700,YG+62,0),('spearman',800,YG+76,1),('worker',1070,YG+60,0),('furnace',1230,YG+82,0),('magma_ball',300,336,0),('worker',1444,320,0),('golem',1560,372,1) if 0 else ('lizard',1572,346,1),('worker',1640,316,1) if 0 else ('magma_ball',1512,304,0)): s.foe(k,x,y,f)
    s.hero=(92,596); s.more(); s.finish(9,.26,(100,24,9)); return s
def make(out='/home/claude/v/a2.png'): return furnish(plan()).show(out)
if __name__=='__main__': make()
