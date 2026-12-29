"""The people and things of the easter egg mission: the Knot-Keeper at the bridge on the volcano, Orla (the wife of the chief), the little boats, and the Staff of Shadows."""
import hollow_folk as HF; from hollow_folk import npc,cloth,px,R,grow,lum,head,H as HH_; import numpy as np,math; from PIL import Image
import unclaimed_look as U; from unclaimed_look import Pic,small,WOD,LIN,SKN,VIO,SHD
A=HF.A
def crop(o): a=o[...,3]>0; y=np.where(a.any(1))[0]; x=np.where(a.any(0))[0]; return o[y[0]:y[-1]+1,x[0]:x[-1]+1].copy()
def orla(shawl=True):
    """in the white linen of the dead, a red shawl with a gold pin (the chief wears the same red and the same gold), and a grey plait over her shoulder"""
    o=crop(cloth(npc('npc_young_woman'),('4a4466','7a7398','a8a2bc','d0cad8','f0ecf0'))); o=grow(o,6,6,1,2); x,y=head(o); hh,ww=o.shape[:2]; r,g,b=[o[...,i].astype(int) for i in range(3)]; Y,X=np.mgrid[0:hh,0:ww]; sk=(r>150)&(r-b>24); m=(o[...,3]>0)&(Y<y+13)&~sk; l=lum(o); C=[HH_(c) for c in('5c587c','8a86a8','b8b4cc','dedaea')]; o[m,:3]=np.array(C)[np.clip((l[m]/52).astype(int),0,3)]
    top,bot=y+27,hh-3                                                    # the long dress
    for yy in range(top,bot):
        q=(yy-top)/(bot-top); w=6.2+q*4.2+math.sin(yy*.8)*.4
        for xx in range(int(x-w),int(x+w)+1): u=(xx-x)/w; k=2+(u<-.35)+(u<-.75)*0-(u>.45)-(u>.82); k-=(int(xx+math.sin(yy*.22)*1.2)%4==0); R(o,xx,yy,xx+1,yy+1,('4a4466','7a7398','a8a2bc','d0cad8','f0ecf0')[int(np.clip(k,0,4))])
    for xx in range(int(x-10),int(x+11)): (xx*7)%3 and R(o,xx,bot,xx+1,bot+1+(xx*5)%2,'7a7398')
    if shawl:
        for yy in range(y+12,y+22):
            q=(yy-y-12)/10.; w=5.5+q*5.
            for xx in range(int(x-w),int(x+w)+1):
                if abs(xx-x)<q*4.4-1.2: continue
                u=(xx-x)/w; R(o,xx,yy,xx+1,yy+1,('4a1630','74203a','a33346','cc5558')[2+(u<-.5)-(u>.3)-((xx+yy)%5==0)])
        for xx in range(int(x-10),int(x+11),2): abs(xx-x)>3 and px(o,[(xx,y+22),(xx,y+23)],'74203a')
        px(o,[(x,y+14),(x-1,y+14),(x,y+15),(x-1,y+15)],'f0c060'); px(o,[(x-1,y+14)],'fff0b0')
    for k in range(17): c=('8a86a8','dedaea','b8b4cc')[k%3]; R(o,x+4+(k>3),y+9+k,x+7+(k>3),y+10+k,c)
    px(o,[(x+6,y+26),(x+5,y+26)],'a33346')
    for i,(dx,dy) in enumerate(((-3,29),(-1,28),(1,29),(3,28),(0,30),(-2,31),(2,31))): px(o,[(x+dx,y+dy)],('fff4dc','e8c4ff')[i%2]); px(o,[(x+dx,y+dy+1)],'6c8e6a')
    return o
def orla_lies():
    """asleep on the boards of the boat that brought her, with the flowers he gave her"""
    o=orla(); o=np.rot90(o,1).copy(); h,w=o.shape[:2]; q=np.zeros((h+12,w+22,4),np.uint8); r=np.random.RandomState(2)
    for i in range(5):
        for x in range(2+(i%2)*3,w+18-(i*5)%7): R(q,x,5+i*5,x+1,9+i*5,('2b1d2e','4a3446','6e5460','967c84')[2+((x+i*3)%11==0)*-1]); R(q,x,5+i*5,x+1,6+i*5,'967c84'); R(q,x,9+i*5,x+1,10+i*5,'2b1d2e')
    y0,x0=4,10; m=o[...,3]>0; q[y0:y0+h,x0:x0+w][m]=o[m]
    for i in range(20): x,y=r.randint(3,w+16),r.choice([r.randint(1,7),r.randint(h+3,h+10)]); px(q,[(x,y),(x+1,y)],('fff4dc','e8c4ff','c9b0d8')[i%3]); px(q,[(x,y+1)],'6c8e6a')
    return q
def knots():
    """he counts. One knot in the rope for everybody who came past here on the river. The rope is very long"""
    o=npc('npc_corvin'); o=crop(o); a=o[...,3]>0; xs=np.where(a[6:12].any(0))[0]; o=o[:,:]; hh,ww=o.shape[:2]; X=np.mgrid[0:hh,0:ww][1]; x,y=head(o); o[:, x+13:]=0; o=cloth(o,('1c1218','35202a','55323a','7c4a48','a8705c'),99); o[:24,x+12:]=0; o=grow(o,16,20,1,7); x,y=head(o)
    def rope(p,n=0):
        for i,((x0,y0),(x1,y1)) in enumerate(zip(p,p[1:])):
            L=int(max(abs(x1-x0),abs(y1-y0),1))
            for k in range(L+1): t=k/L; u,v=int(round(x0+(x1-x0)*t)),int(round(y0+(y1-y0)*t)); R(o,u,v,u+1,v+2,('d8b888','9a7858')[(k//2)%2])
        for i,(u,v) in enumerate(p[1:-1]): (i%1==0) and (R(o,int(u)-1,int(v)-1,int(u)+2,int(v)+2,'f0dcb0' if (i+n)%5 else 'cc4a4a'),R(o,int(u)-1,int(v)+1,int(u)+2,int(v)+2,'9a7858' if (i+n)%5 else '7a2838'))
    rope([(x-7,y+18),(x-3,y+23),(x+3,y+27),(x+8,y+31),(x+10,y+36)]); rope([(x+9,y+17),(x+4,y+22),(x-2,y+27),(x-8,y+32),(x-11,y+37)],2); rope([(x-11,y+36),(x-12,y+42),(x-14,y+48),(x-12,y+54),(x-18,y+58),(x-10,y+60),(x-2,y+59),(x+6,y+61),(x+14,y+60),(x+20,y+62),(x+26,y+60)],1); rope([(x+10,y+35),(x+12,y+42),(x+13,y+50),(x+18,y+56),(x+25,y+57),(x+30,y+61)],3)
    return crop(o)
def staff():
    """the Quarterstaff, but the night is in it"""
    s=np.array(Image.open(f'{HF.HERE}/../../Game/assets/weapons/quarterstaff.png').convert('RGBA')); h,w=s.shape[:2]; o=np.zeros((h+2,w+4,4),np.uint8); l=lum(s); red=(s[...,0].astype(int)-s[...,1]>50)&(s[...,0]<190)&(np.abs(np.mgrid[0:h,0:w][0]-28)<8); grey=np.abs(s[...,0].astype(int)-s[...,2])<34
    C=[HH_(c) for c in('140b28','281650','45277e','6a3fb6','9a70e0')]; G=[HH_(c) for c in('2c0f5c','6a26c4','b064ff','e8c4ff')]; t=np.zeros((h,w,3)); q=np.clip((l-40)/34.,0,4).astype(int); t[:]=np.array(C)[q]; k=grey&(s[...,3]>0); t[k]=np.array(G)[np.clip((l[k]-70)/42,0,3).astype(int)]; t[red]=np.array(C)[np.clip(q[red]-2,0,4)]
    a=s[...,3]>0; o[1:-1,2:-2][a]=np.concatenate([t[a],np.full((a.sum(),1),255)],1)
    for x,y in((1,3),(6,7),(1,12),(6,41),(1,46),(6,51),(1,30)): px(o,[(x,y)],'6a26c4')
    for x,y in((6,4),(1,8),(6,47),(1,52)): px(o,[(x,y)],'3a1a70')
    return o
def boats():
    """the little boats of the dead: 0 with somebody in it, 1 empty on its side, 2 half gone, 3 only the bow, 4 a whole one with a lamp that is out"""
    L=[]
    for k in range(5):
        p=Pic(); w=60; x0,y0=30,60; B=lambda q:[(x0+x,y0+y) for x,y in q]; d=dict(l=(-.3,-.9),k=1.5)
        if k in(0,4,2):
            p.f(B([(0,-4),(10,4),(28,7),(46,4),(60,-10),(56,-2),(48,14),(30,20),(12,16),(4,8)]),WOD,8,.50,.25,3,**d); p.f(B([(3,-2),(12,-7),(30,-9),(48,-8),(57,-8),(46,3),(28,6),(11,3)]),[SHD[0],SHD[1],WOD[1]],5,.35,.2,4)
            for i in range(3): p.i(p.ln(B([(3+i*2,3+i*4),(16+i,9+i*4),(30,11+i*3.6),(46-i,8+i*3.6),(56-i*2,-2+i*4)]),.8),WOD[0])
            p.f(p.ln(B([(1,-3),(11,3.4),(28,6.4),(46,3.4),(59,-10)]),2.6),WOD,1.6,.70,.15,5); p.f(p.ln(B([(3,-3),(12,-7),(30,-9),(48,-8),(58,-10)]),2.2),WOD,1.4,.56,.15,6); p.f(p.ln(B([(58,-9),(63,-15),(60,-20),(56,-18)]),2.6,1.4),WOD,1.4,.6,.1,7)
            if k==0:
                p.f(B([(11,-1),(18,-6),(38,-7),(46,-4),(40,2),(20,3)]),LIN,5,.56,.2,8); p.f(p.e(x0+13,y0-3,4.4,3.8),LIN,3.4,.62,.15,9); [p.i(p.ln(B([(20+i*7,-6),(21+i*7,2)]),.9),LIN[1]) for i in range(4)]; [p.i(p.e(x0+x,y0+y,1,1),c) for x,y,c in((26,-2,LIN[4]),(29,-3,VIO[3]),(31,-1,LIN[4]),(28,-4,LIN[4]))]
            if k==4: U.lantern.__globals__; p.f(B([(56,-13),(61,-13),(60,-6),(57,-6)]),WOD,2,.4,.1,2,sm=False); p.i(p.e(x0+58.6,y0-9.5,1.3,1.8),SHD[3])
            if k==2: p.i(p.q_(B([(30,-14),(36,-4),(31,4),(38,12),(33,24),(70,24),(70,-24)])),[0,0,0]); m=p.q_(B([(30,-14),(36,-4),(31,4),(38,12),(33,24),(70,24),(70,-24)])); p.o[m]=0
        elif k==1:
            p.f(B([(0,12),(8,-6),(26,-14),(46,-12),(62,-18),(56,2),(46,12)]),WOD,9,.50,.25,13,**d); [p.i(p.ln(B([(2+i*3,8-i*.6),(12+i*2,-3+i*2.6),(28,-10+i*4.4),(46,-9+i*4),(58-i*2,-13+i*5)]),.8),WOD[0]) for i in range(4)]; p.f(p.ln(B([(0,12),(8,-6),(26,-14),(46,-12),(62,-18)]),2.8),WOD,1.6,.66,.15,14); p.i(p.e(x0+30,y0+1,6,4),SHD[0]); p.f(B([(18,10),(30,6),(40,14),(34,19),(20,17)]),LIN,4,.5,.25,15)
        else: p.f(B([(20,20),(22,2),(30,-16),(42,-28),(48,-24),(44,-10),(42,6),(44,20)]),WOD,8,.50,.25,23,**d); [p.i(p.ln(B([(25+i*5,19),(27+i*4,2),(34+i*3,-13),(43+i,-24)]),.8),WOD[0]) for i in range(4)]; p.f(p.ln(B([(20,20),(22,2),(30,-16),(42,-28),(47,-32)]),3.,1.8),WOD,1.8,.66,.15,24); p.f(B([(38,-12),(46,-10),(44,2),(41,-2),(38,6)]),LIN,3,.5,.2,25)
        L.append(crop(small(p.o)))
    return L
if __name__=='__main__':
    P=[orla(),orla_lies(),knots(),crop(npc('npc_chief')),staff()]+boats(); W=Image.new('RGB',(1500,760),(56,60,92)); x=8; y=8; hh=0
    for o in P:
        im=Image.fromarray(o); im=im.resize((im.width*5,im.height*5),0)
        if x+im.width>1490: x=8; y+=hh+16; hh=0
        W.paste(im,(x,y),im); x+=im.width+22; hh=max(hh,im.height)
    W.save('/tmp/k4/uf.png')
