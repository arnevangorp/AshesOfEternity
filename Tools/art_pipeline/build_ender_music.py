"""Music of the last boss, one melody in three lives. Run: python build_ender_music.py [throne first cosmic]
throne  he sleeps on his throne: the melody very slow on glass, a heartbeat, a bell far away      music_ender_throne
first   the man who felled Death: strings, horns, organ and choir, a heavy march                   music_ender
cosmic  the same melody on fire in the sky: twice the drums, full choir, a run of glass stars       music_ender_cosmic
dawn    the last film: the melody once more in the dark, then for the first time in a warm key       music_ender_dawn"""
from build_boss_music import *
import build_boss_music as BB
A='D5:3 A4:1 | Bb4:2 C5:1 D5:1 | E5:3 C5:1 | A4:4 | F5:3 E5:1 | D5:2 G5:2 | F5:1 E5:1 C#5:2 | D5:4'; CA='Dm Bb C Am Bb Gm A Dm'.split()
A2='A5:3 F5:1 | G5:2 F5:1 E5:1 | F5:3 D5:1 | C5:3 E5:1 | D5:1 F5:1 Bb5:2 | A5:1 G5:1 D5:2 | E5:2 G5:1 F5:1 | E5:2 C#5:2'; CA2='F C Dm Am Bb Gm A A'.split()
B='F5:4 | E5:4 | D5:2 E5:2 | F5:4 | D5:4 | G5:2 E5:2 | C#5:4 | E5:4'; CB='Bb C Dm Dm Bb C A A'.split()
X='A5:4 | Db5:2 F5:2 | D5:2 G5:2 | Bb5:2 Gb5:2 | A5:2 F5:2 | F5:2 Db5:2 | E5:2 A5:2 | C#5:4'; CX='Dm Bbm Gm Ebm Dm Bbm A A'.split()          # chords that do not belong together: the sky
for n,q in(('A',A),('A2',A2),('B',B),('X',X)):
    for b in q.split('|'): assert abs(sum(float(w.split(':')[1]) for w in b.split())-4)<1e-6,(n,b)
def stars_(s,c,a,v,seed=0,up=72,step=.25,pat=(0,2,4,1,3,5,2,4)):
    n=voic(c,up); n=n+[q+12 for q in n]; [s.add(glass(hz(n[pat[(q+seed)%8]]),.5,v*(1.25 if q%4==0 else .8)),a+q*step,math_pan(q),.7) for q in range(int(4/step))]
math_pan=lambda q:.7*np.sin(q*1.1)
def throne():
    C=CA+CB; s=Song(58,64,1.7); s.line(A,glass,.70,0,0,.15,1.); s.line(A,glass,.18,.5,12,-.5,1.3); s.line(B,choir,.50,32,0,0,1.1,vowel='u'); s.line(B,glass,.34,32,12,.3,1.1)
    for i,c in enumerate(C):
        a=i*4; r=root(c,26); v=voic(c,50)
        for j,n in enumerate(v): s.add(choir(hz(n),s.b*3.9,.24,'u'),a,(-.5,0,.5)[j],1.)
        s.add(strings(hz(r),s.b*3.9,.42,.5,.8),a,0,.4); s.add(organ(hz(r+12),s.b*3.9,.10),a,.2,.6)
        for q,g in((0,.42),(.42,.26)): s.add(taiko(g,40),a+q,0,.3); s.add(taiko(g*.8,40),a+2+q,0,.3)
        up=voic(c,62); up=up+[n+12 for n in up]; [s.add(harp(hz(up[(0,2,3,5)[q]]),.4,.26),a+1+q*.5,-.4+q*.25,.7) for q in range(4)]
        if i%4==0: s.add(bell(hz(38),7.,.40),a,-.3,1.1)
    s.save('music_ender_throne',4.2,4600,.13)
def first():
    s=Song(126,192,.57); C=CA+CA2+CB+CX+CA+CA2
    s.line(A,strings,.66,0,0,-.2,.4,bright=1.1); s.line(A,horn,.40,0,-12,.2,.4); s.line(A2,horn,.60,32,0,-.1,.4,br=1.2); s.line(A2,strings,.44,32,0,.3,.4)
    s.line(B,choir,.85,64,0,0,.8,vowel='o'); s.line(B,glass,.44,64,12,.3,.8); s.line(X,choir,.62,96,0,0,.8,vowel='a'); s.line(X,strings,.42,96,0,.3,.5,bright=1.2); s.line(X,horn,.34,96,-12,-.3,.5)
    s.line(A,horn,.62,128,0,-.1,.4,br=1.3); s.line(A,choir,.66,128,0,.1,.7); s.line(A,strings,.40,128,12,.35,.4); s.line(A2,horn,.62,160,0,-.1,.4,br=1.4); s.line(A2,choir,.70,160,0,.1,.7); s.line(A2,strings,.36,160,12,.35,.4)
    for i,c in enumerate(C):
        a=i*4; r=root(c,26); v=voic(c,50); calm=16<=i<24; sky=24<=i<32; full=i>=32
        for j,n in enumerate(v): s.add(organ(hz(n),s.b*3.95,.13 if calm else .22),a,(-.4,0,.4)[j],.5); s.add(strings(hz(n+12),s.b*3.8,.13,.12),a,(.5,0,-.5)[j],.5)
        s.add(bass(hz(r),s.b*1.8,.50),a,0,.05); s.add(bass(hz(r),s.b*.9,.40),a+2.5,0,.05)
        if not calm:
            for q in range(8): s.add(spicc(hz(r+12+(0,0,12,0,7,0,12,3 if chord(c)[1][1]==3 else 4)[q]),s.b*.45,.52 if q in(0,3,6) else .36),a+q*.5,-.35 if q%2 else .1,.22)
            for q,g in((0,1.),(1.5,.55),(2,.40),(3,.85),(3.5,.45)): s.add(taiko(g*.74,(50,60)[q in(1.5,3.5)]),a+q,(-.15,.25)[q in(1.5,3.5)],.3)
            s.add(timp(r+12,.40),a,.2,.35); s.add(snare(.30 if not full else .40),a+2,.1,.3); full and s.add(snare(.24),a+3.75,.1,.3)
        else:
            stars_(s,c,a,.15,i,65,.5); s.add(taiko(.55,44),a,0,.4); s.add(taiko(.30,44),a+.5,0,.4); s.add(taiko(.40,60),a+3,.3,.5)
        if sky or full: stars_(s,c,a,.12 if sky else .08,i,69)
        if i%8==0: s.add(crash(.62),a,.2,.5); s.add(bell(hz(38),6.,.50),a,-.25,.8)
        if i%8==7: [s.add(timp(r+12,.13+.045*k),a+2+k*.25,.15,.35) for k in range(8)]; s.add(rise(s.b*4,.32),a,0,.5)
    s.save('music_ender',2.8,4400,.195)
def cosmic():
    s=Song(172,256,.37); C=CA+CX+CA2+CA; parts=((A,0),(X,64),(A2,128),(A,192))
    for q,at in parts:
        last=at==192; u=2 if last else 0; s.line(q,choir,.74,at,u,0,.7,stretch=2.); s.line(q,horn,.56,at,u,-.2,.4,stretch=2.,br=1.5); s.line(q,strings,.44,at,12+u,.3,.45,stretch=2.,bright=1.25); s.line(q,horn,.34,at,u-12,.25,.4,stretch=2.,br=1.4)
        last and s.line(q,glass,.40,at,12+u,.4,.8,stretch=2.)
    for i,c in enumerate(C):
        a=i*8; u=2 if i>=24 else 0; r=root(c,26)+u; v=[n+u for n in voic(c,56)]; sky=8<=i<16
        for q in range(32): z=(0,0,12,0,0,7,0,12)[q%8]; s.add(spicc(hz(r+12+z),s.b*.24,.52 if q%8 in(0,3,6) else .32,1.15),a+q*.25,-.4 if q%2 else .4,.18)
        for q in range(8): s.add(bass(hz(r+(12 if q==7 else 0)),s.b*.8,.48),a+q,0,.04); s.add(tick(.17,6000),a+q+.5,.4,.15)
        for q in((0,1.5,2.5,4,5.5,6.5) if not sky else (0,2.5,4,6.5)): s.add(taiko(.86 if q in(0,4) else .56,(48,58)[q%1>0]),a+q,-.1,.25)
        for q in(2,6) if not sky else (4,): s.add(snare(.46),a+q,.05,.3)
        for q in((0,3,6) if i%2==0 else (0,2,3,6,7)): [s.add(organ(hz(n),s.b*.7,.21),a+q,(-.4,0,.4)[j],.45) for j,n in enumerate(v)]
        w=[n+12 for n in v]; w=w+[n+12 for n in w]; [s.add(glass(hz(w[(0,2,4,1,3,5,2,4)[q%8]]),.4,.15 if q%4==0 else .09),a+q*.5,math_pan(q),.7) for q in range(16)]
        if i%4==0: s.add(crash(.72),a,(-.3,.3)[i//4%2],.45); s.add(bell(hz(38+u),4.5,.40),a,.25,.7)
        if i%8==7: [s.add(snare(.10+.03*k),a+4+k*.25,.1,.25) for k in range(16)]; s.add(rise(s.b*8,.5),a,0,.5)
    s.save('music_ender_cosmic',2.2,5600,.215)
M1='D5:3 A4:1 | B4:2 C#5:1 D5:1 | F#5:3 E5:1 | D5:4 | G5:3 F#5:1 | E5:2 A5:2 | G5:1 F#5:1 E5:2 | D5:4'; CM1='D Bm D G G A A D'.split()
M2='A5:3 F#5:1 | G5:2 F#5:1 E5:1 | F#5:3 D5:1 | E5:4 | D5:1 F#5:1 B5:2 | A5:1 G5:1 D5:2 | E5:2 G5:1 F#5:1 | D5:4'; CM2='D G Bm A G G A D'.split()
def dawn():
    """in step with the film: 1 beat = 1 second; it mends at 21, he changes from 26, the warm key comes with his face at 34"""
    s=Song(60,80,1.8); C=CA+CM1+CM2
    s.line(A,glass,.66,0,0,.1,1.); s.line(A,glass,.16,.5,12,-.5,1.3); s.line(A,choir,.30,0,-12,0,1.1,vowel='u')
    s.line(M1,strings,.60,34,0,-.2,.6,bright=1.); s.line(M1,horn,.34,34,-12,.2,.5); s.line(M1,choir,.42,34,0,.1,1.,vowel='o'); s.line(M2,choir,.55,58,0,.1,1.,vowel='a') if 0 else None
    for i,c in enumerate(CA):
        a=i*4; r=root(c,26); s.add(strings(hz(r),3.9,.36,.5,.8),a,0,.4)
        for j,n in enumerate(voic(c,50)): s.add(choir(hz(n),3.9,.10+.02*i,'u'),a,(-.5,0,.5)[j],1.)
        for q,g in((0,.36),(.42,.22)): s.add(taiko(g,40),a+q,0,.3); s.add(taiko(g*.8,40),a+2+q,0,.3)
    s.add(bell(hz(50),7.,.6),21,0,1.2); s.add(taiko(.9,36),21,0,.4)
    for i,c in enumerate(CM1):
        a=34+i*4; r=root(c,26); s.add(strings(hz(r),3.9,.46,.4,.9),a,0,.4); s.add(organ(hz(r+12),3.9,.12),a,0,.6); s.add(taiko(.5,38),a,0,.3)
        for j,n in enumerate(voic(c,55)): s.add(strings(hz(n),3.9,.20,.5,.9),a,(-.6,0,.6)[j],.8); s.add(choir(hz(n),3.9,.20,'o'),a,(.5,0,-.5)[j],1.)
        up=voic(c,62); up=up+[n+12 for n in up]; [s.add(harp(hz(up[(0,1,2,3,4,5,4,2)[q]]),.6,.30),a+q*.5,-.5+q*.14,.7) for q in range(8)]
    for i,c in enumerate('G D A D'.split()):
        a=66+i*3; [s.add(glass(hz(n),2.8,.30),a+j*.4,(-.4,0,.4)[j],1.3) for j,n in enumerate(voic(c,62))]; s.add(strings(hz(root(c,26)),2.9,.30,.6,.8),a,0,.5)
    s.add(bell(hz(50),7.,.4),34,-.2,1.2); s.save('music_ender_dawn',4.4,5200,.13)
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['throne','first','cosmic'])]
