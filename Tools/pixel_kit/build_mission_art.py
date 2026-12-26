"""Pictures for the three missions after King Gorath: the Star Eater (after the owner's picture), the bow in the hand, arrow, black hole, golden stone, wardrobe, chains.
The sword was taken over pixel by pixel from his picture (starsword_raw.npy), stars, gold line and the hole above the guard are painted again by hand."""
from kit2 import *; import json, os
A=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets')); V=ramp('120c26','221a44','3a2868','5a3a94','8a5cc8','bf98ec','f0e0ff'); GO=ramp('5e3c3a','9a6c46','c89a5e','ecc888','fff0c4')
def save(o,p): os.makedirs(os.path.dirname(f'{A}/{p}'),exist_ok=True); Image.fromarray(o).save(f'{A}/{p}')
def sword():
    o=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'starsword_raw.npy')).copy()
    for x,y,c in((10,11,6),(9,11,4),(11,11,4),(10,10,4),(10,12,4),(6,16,5),(11,19,6),(5,24,4),(10,27,6),(9,27,3),(11,27,3),(10,26,3),(10,28,3),(6,31,5)): dot(o,x,y,V[c])
    [dot(o,8,y,GO[2]) for y in range(29,36)]; dot(o,8,29,GO[3]); [dot(o,x,36,GO[3]) for x in(7,8,9)]; dot(o,8,35,GO[4]); dot(o,8,37,GO[2])
    for y in range(-3,4):
        for x in range(-4,4):
            d=math.hypot(x+.5,y*1.1)
            if d<3.9 and o[40+y,8+x,3]: dot(o,8+x,40+y,V[0] if d<1.3 else V[6] if d<2.1 else V[4] if d<2.9 else V[3] if (x+y)%2 else V[2])
    save(o,'weapons/star_eater.png'); return o
def asleep_sword():
    """the same sword when the star in it sleeps: plain purple steel, no stars, no hole, no gold line"""
    o=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'starsword_raw.npy')).copy(); g=np.array(Image.open(f'{A}/weapons/star_eater.png').convert('RGBA')); end=next(y for y in range(30,60) if g[y,:,3].astype(bool).sum()>=14)
    for y in range(end):
        X=np.where(g[y,:,3]>0)[0]
        if not len(X): continue
        a,b=X[0],X[-1]; n=b-a+1; t=y/end
        for x in X:
            u=(x-a)/max(1,n-1); k=5 if x==a else 4 if u<.42 else 2 if x==b else 3
            if abs(x-(a+b)/2)<.8 and 10<y<end-7: k=2                  # the groove
            if k==4 and t>.62 and (x+y)%2: k=3
            if k==4 and t<.2: k=5 if (x+y)%2 else 4
            dot(o,x,y,V[k])
    c=8
    for dy,r in((-3,0),(-2,1),(-1,2),(0,2),(1,1),(2,0)): [dot(o,c+dx,end-6+dy,V[1] if abs(dx)==r else V[4] if dx<0 else V[3]) for dx in range(-r,r+1)]
    dot(o,c-1,end-7,V[6]); o[end:]=g[end:]; save(o,'weapons/star_asleep.png')
def bow():
    b=np.array(Image.open(f'{A}/weapons/bow_wood.png').convert('RGBA')); h=b.copy(); m=(b[...,0]>190)&(b[...,2]>190); m[:,2:]=False; h[m]=0; save(h,'weapons/bow_wood_hand.png')
def arrow():
    o=cv(26*4,9)
    for i in range(4):
        X=i*26; rect(o,X+3,4,X+20,5,WOOD[3]); rect(o,X+3,5,X+20,6,WOOD[1]); rect(o,X+19,3,X+22,7,IRON[3]); rect(o,X+22,4,X+25,6,LINEN[3]); [rect(o,X+1+k,2+(k%2),X+4+k,4,LINEN[3 if k%2 else 2]) for k in(0,2)]; [rect(o,X+1+k,6,X+4+k,8-(k%2),LINEN[2 if k%2 else 1]) for k in(0,2)]
    save(o,'effects/fx_arrow_wood.png')
def hole(n=8,S=76):
    q=rnd(5); o=cv(S*n,S); c=S/2-.5; nz=q.rand(24,40)
    for f in range(n):
        for y in range(S):
            for x in range(S):
                dx,dy=(x-c)/1.,(y-c)*1.18; r=math.hypot(dx,dy)
                if r>36: continue
                a=math.atan2(dy,dx); u=(a+math.log(r+3)*2.3+f/n*2*math.pi/2)%(2*math.pi); arm=.5+.5*math.cos(u*2); g=nz[int(r/1.6)%24,int(((a+f*.16)%(2*math.pi))/6.284*40)%40]
                if r<9.5: k=0
                elif r<11.5: k=6 if arm>.25 else 5
                elif r<14: k=5 if arm>.45 else 4
                else:
                    v=arm*1.15+g*.45-(r-14)/22.
                    if v<.42: continue
                    k=5 if v>1.12 else 4 if v>.86 else 3 if v>.62 else 2
                    if r>27 and (x+y)%2 and v<.7: continue
                dot(o,f*S+x,y,V[k])
    save(o,'effects/fx_black_hole.png')
def stone():
    """the golden stone: a lump of light in the rock, 4 pictures of glitter"""
    fr=[]
    for f in range(4):
        o=cv(34,30); b=rock(34,16,7,False); paste(o,b[:14],0,16)
        p=[(17,1),(24,6),(26,15),(22,23),(12,23),(7,16),(9,6)]; o[pmask(o,p)]=(*GO[2],255); o[pmask(o,[(17,1),(9,6),(7,16),(13,14),(16,7)])]=(*GO[3],255); o[pmask(o,[(17,1),(24,6),(21,12),(16,7)])]=(*GO[4],255); o[pmask(o,[(26,15),(22,23),(17,18),(21,12)])]=(*GO[1],255); line(o,(16,7),(13,14),GO[4]); line(o,(13,14),(17,18),GO[4]); line(o,(21,12),(17,18),GO[3])
        for i,(x,y) in enumerate(((11,9),(20,6),(15,19),(23,14))):
            if i==f: dot(o,x,y,(255,255,255)); [dot(o,x+a,y+b_,GO[4]) for a,b_ in((1,0),(-1,0),(0,1),(0,-1))]
        fr.append(o)
    save(np.concatenate(fr,1),'environment/missions/golden_stone.png')
def wardrobe():
    """shut, open with the garb, open and empty"""
    fr=[]; BL=ramp('4c4a69','69688b','8685aa','a3a3c3','c3c1da')
    for k in range(3):
        o=cv(68,66); rect(o,10,4,58,62,WOOD[1]); rect(o,8,0,60,5,WOOD[3]); rect(o,8,0,60,1,WOOD[4]); rect(o,8,4,60,6,WOOD[0]); rect(o,12,62,17,66,WOOD[0]); rect(o,51,62,56,66,WOOD[0])
        if k==0:
            for x in(12,35): rect(o,x,8,x+21,60,WOOD[2]); rect(o,x,8,x+21,9,WOOD[4]); rect(o,x,8,x+1,60,WOOD[3]); rect(o,x+3,12,x+18,32,WOOD[1]); rect(o,x+4,13,x+18,32,WOOD[3]); rect(o,x+3,36,x+18,56,WOOD[1]); rect(o,x+4,37,x+18,56,WOOD[3])
            rect(o,31,32,33,38,THATCH[4]); rect(o,35,32,37,38,THATCH[4]); [dot(o,x,y,LINEN[1]) for x,y in((9,1),(20,0),(44,0),(57,1),(13,9),(40,10))]
            line(o,(12,8),(18,14),LINEN[1]); line(o,(12,14),(18,8),LINEN[1])           # cobweb
        else:
            rect(o,13,8,55,60,H('2a1c38')); rect(o,13,8,55,12,H('1c1228')); rect(o,14,14,54,16,IRON[2]); rect(o,13,56,55,60,WOOD[0])
            for x0,x1,s in((0,11,1),(57,68,-1)): rect(o,x0,8,x1,60,WOOD[2]); rect(o,x0,8,x1,9,WOOD[4]); rect(o,x0+(2),12,x1-2,56,WOOD[3]); rect(o,x0+2,33,x1-2,35,WOOD[1])
            if k==1:
                m=[(26,18),(42,18),(47,26),(44,30),(43,52),(38,50),(34,54),(29,50),(25,53),(24,30),(21,26)]; o[pmask(o,m)]=(*H('4f445c'),255); o[pmask(o,[(26,18),(42,18),(40,22),(24,34),(20,28)])]=(*BL[2],255); line(o,(26,19),(21,28),BL[4]); line(o,(38,22),(25,32),BL[3]); o[pmask(o,[(34,36),(43,36),(44,54),(40,50),(37,55),(34,48)])]=(*BL[1],255); line(o,(34,36),(35,50),BL[3]); rect(o,25,34,43,36,WOOD[2]); rect(o,38,19,42,23,THATCH[4]); rect(o,39,20,41,22,OUT); rect(o,39,23,41,30,LINEN[3]); rect(o,29,36,30,48,LINEN[3]); rect(o,28,36,31,39,LINEN[2])
            else: [rect(o,x,16,x+5,18,WOOD[3]) for x in(22,34,45)]
        fr.append(outline(o)[:, :])
    save(np.concatenate(fr,1),'environment/missions/wardrobe.png')
def chain():
    o=cv(7,12)
    for y,v in((0,1),(6,0)): (rect(o,1,y,6,y+6,IRON[2]),rect(o,3,y+1,4,y+5,(0,0,0)),o.__setitem__((slice(y+1,y+5),slice(3,4)),0),rect(o,1,y,6,y+1,IRON[3])) if v else (rect(o,3,y,4,y+6,IRON[3]),rect(o,4,y,5,y+6,IRON[1]))
    save(o,'environment/missions/chain.png')
def art(rows,key):
    o=cv(max(map(len,rows)),len(rows))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c in key: dot(o,x,y,key[c])
    return o
def marla_arrow():
    """her arrow, stuck in the ground, white feathers, a note tied to it"""
    o=cv(15,28); line(o,(9,5),(5,26),WOOD[3]); line(o,(10,5),(6,26),WOOD[1])
    for i in range(4): rect(o,6-(i%2),1+i*2,9,3+i*2,LINEN[3]); rect(o,11,1+i*2,14+(i%2),3+i*2,LINEN[2])
    line(o,(10,0),(9,8),WOOD[2]); rect(o,1,12,8,18,LINEN[3]); rect(o,1,17,8,18,LINEN[1]); rect(o,2,14,7,15,LINEN[0]); rect(o,2,16,5,17,LINEN[0]); rect(o,7,13,9,15,H('a83a48')); rect(o,3,26,9,28,WOOD[0]); save(outline(o),'environment/missions/marla_arrow.png')
def crown():
    """a piece of the King's iron crown, one horn still on it"""
    k={'a':IRON[1],'b':IRON[2],'c':IRON[3],'d':IRON[0],'g':GO[2],'G':GO[4],'h':LINEN[3],'i':LINEN[2],'j':LINEN[1]}
    save(outline(art(['..h.................','.hhi................','.hhi........c.......','..hij......cb.......','..hhij....ccb....c..','...hhij...cbb...cb..','....hij.cccbbd.ccb..','..cccccccbbbbbccbbd.','.ccbbgGgbbbgGgbbbad.','.cbbbbgbbbbbgbbbbad.','..aabbbbbbbbbbbaad..','....dddaaaaaaddd....'],k)),'environment/missions/crown.png')
def cold():
    """a flame that keeps nobody warm, 4 pictures"""
    B=ramp('1f3a66','2f6aa0','58b0d0','a8e6ee','f4ffff'); fr=[]
    for f in range(4):
        o=cv(20,30)
        for y in range(26):
            t=y/25; w=(1-abs(t-.68)*1.5)*8.2 if t>.2 else t*16; w=max(.6,min(8.2,w*(1 if t<.8 else 1-(t-.8)*2.2))); c=10+math.sin(f*1.57+y*.42)*(1-t)*2.6
            for x in range(20):
                d=abs(x+.5-c)/w
                if d<1: dot(o,x,y+2,B[4] if d<.28 and t>.55 else B[3] if d<.52 and t>.35 else B[2] if d<.78 else B[1])
        dot(o,4+f*3%11,3+f,B[3]); dot(o,15-f*2,1+f*2%5,B[2]); fr.append(o)
    save(np.concatenate(fr,1),'environment/missions/cold_flame.png')
def chain_stone():
    """holds one of her chains: whole, cracked, broken"""
    fr=[]
    for k in range(3):
        o=cv(30,34); r=rock(28,26,11,False); r=r[-24 if k<2 else -12:]; paste(o,r,1,34-r.shape[0])
        if k<2:
            rect(o,12,4,19,6,IRON[3]); rect(o,12,4,14,14,IRON[2]); rect(o,17,4,19,14,IRON[1]); rect(o,10,13,21,16,IRON[1]); rect(o,10,13,21,14,IRON[3])
            c=H('7cd0dc') if k==0 else H('c8f6f8'); [dot(o,x,y,c) for x,y in((14,20),(15,20),(13,21),(16,21),(14,22),(15,22),(15,23),(14,24),(15,25),(12,23),(17,23))]
            if k==1: line(o,(8,16),(12,24),OUT); line(o,(12,24),(10,30),OUT); line(o,(21,17),(18,26),OUT); line(o,(18,26),(22,31),OUT)
        else: [paste(o,pebble(i),x,y) for i,x,y in((1,3,18),(2,20,20),(3,12,16))]; rect(o,8,20,12,22,IRON[2]); rect(o,18,18,20,23,IRON[1])
        fr.append(outline(o))
    save(np.concatenate(fr,1),'environment/missions/chain_stone.png')
def wheels():
    """eight little pictures for the lock on the wardrobe: well, bee, bell, star, fish, moth, anvil, lily"""
    S=IRON[2]; k={'s':ROCK[3],'S':ROCK[1],'w':WOOD[3],'W':WOOD[1],'r':THATCH[3],'R':THATCH[1],'b':H('4f8fc0'),'B':H('a8e0f0'),'y':GO[3],'Y':GO[4],'o':GO[1],'k':H('2a1c38'),'l':LINEN[3],'L':LINEN[1],'p':V[4],'P':V[5],'i':IRON[3],'I':IRON[1],'g':H('6fa05a'),'G':H('3f7048')}
    P=[['......rr......','....rrrrrr....','..rrrrRRrrrr..','.rrRRRRRRRRrr.','...w......w...','...w..II..w...','...w.IllI.w...','..ssssssssss..','.sbbBBbbbbBbs.','.SssssssssssS.','.sSsssSsssSss.','.ssssSssssSs..','.SssSsssSsssS.','..SSSSSSSSSS..'],
     ['...ll....ll...','..lLLl..lLLl..','..lLLLllLLLl..','...lLLllLLl...','....llkkll....','...yykkyykk...','..yyykkyykkyk.','.kkyykkyykkykk','.kkyykkyykkyk.','..yyykkyykky..','...yykkyykk...','.....k..k.....','....k....k....','..............'],
     ['......yy......','.....y..y.....','.....yyyy.....','....yYYyyo....','...yYYyyyoo...','...yYyyyyoo...','...yYyyyyoo...','..yYYyyyyyoo..','..yYyyyyyyoo..','.yyYyyyyyyyoo.','.oooooooooooo.','......ww......','......oo......','..............'],
     ['......YY......','......YY......','.....yYYy.....','.....yYYy.....','yyyyyYYYYyyyyy','.yYYYYYYYYYYy.','..yyYYYYYYyy..','...yYYYYYYy...','...yYYYYYYy...','..yYYYyyYYYy..','..yYyy..yyYy..','.yyy......yyy.','.y..........y.','..............'],
     ['..............','......bb......','....bbbbb....b','..bbBBBBbb..bb','.bbBBBBBBbbbb.','bbkBBBbBBBbbb.','bbBBBbBbBBBbb.','.bBBBBbBBbbbbb','..bbBBBBbb..bb','....bbbbb....b','.....bb.......','..............','.B....B.......','..............'],
     ['..k........k..','...k......k...','pp..k....k..pp','pPPp.kkkk.pPPp','pPYPpkllkpPYPp','pPPPPkLLkPPPPp','.pPPPkllkPPPp.','..pppkLLkppp..','..pPPkllkPPp..','.pPYPkLLkPYPp.','.pPPp.kk.pPPp.','..pp......pp..','..............','..............'],
     ['..............','..............','..iiiiiiiiii..','iiiiiiiiiiiiii','.IIIIIIIIIIIi.','...IIIIIIII...','.....IIII.....','.....iIII.....','.....iIII.....','....iiIIII....','...iiIIIIII...','..iIIIIIIIII..','..IIIIIIIIII..','..............'],
     ['......ll......','..l...ll...l..','..ll.llll.ll..','..lLllllllLl..','..lLllLLllLl..','...lllYYlll...','....llYYll....','.....lyyl.....','......gg......','..gg..gg..gg..','...ggGggGgg...','....gGggGg....','......gG......','......gG......']]
    save(np.concatenate([outline(np.pad(art([(r+'.'*14)[:14] for r in q],k),((1,1),(1,1),(0,0)))) for q in P],1),'environment/missions/wheels.png')
if __name__=='__main__':
    s=sword(); asleep_sword(); bow(); arrow(); hole(); stone(); wardrobe(); chain(); marla_arrow(); crown(); cold(); chain_stone(); wheels()
    p=f'{A}/weapons/weapon_sprites.json'; W=json.load(open(p)); W['star_eater']=dict(size=[s.shape[1],s.shape[0]],grip=[8.0,53.0],source='owner 26 Dec',hands=[50,57]); W['star_asleep']=dict(W['star_eater'],source='star_eater without the star'); W['bow_wood']['grip']=[6.0,21.0]; W['bow_wood']['in_hand']='bow_wood_hand'; json.dump(W,open(p,'w'),indent=1)
    if os.path.isdir('/tmp/wd'):
        L=[np.array(Image.open(f'{A}/environment/missions/{f}.png')) for f in('marla_arrow','crown','cold_flame','chain_stone','wheels')]; q=cv(sum(i.shape[1]+4 for i in L),44); q[:]=(84,82,110,255); x=2
        for i in L: paste(q,i,x,4); x+=i.shape[1]+4
        Image.fromarray(q[...,:3]).resize((q.shape[1]*4,176),0).save('/tmp/wd/mart2.png')
        q=cv(330,180); q[:]=(84,82,110,255); x=4
        for f in('weapons/star_eater','weapons/bow_wood_hand','effects/fx_arrow_wood','environment/missions/golden_stone','environment/missions/chain'): i=np.array(Image.open(f'{A}/{f}.png')); paste(q,i,x,2); x+=i.shape[1]+4
        paste(q,np.array(Image.open(f'{A}/environment/missions/wardrobe.png')),4,72); paste(q,np.array(Image.open(f'{A}/effects/fx_black_hole.png'))[:,:76],215,80); Image.fromarray(q[...,:3]).resize((1650,900),0).save('/tmp/wd/mart.png')
