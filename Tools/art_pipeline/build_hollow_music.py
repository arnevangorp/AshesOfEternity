"""The music of the third island, calculated like all the rest (instruments: build_boss_music.py). Run: python build_hollow_music.py [hollow|mirror|star ...]
hollow  the shore and the long road: slow voices, a glass bell far away, a harp like water           music_hollow
mirror  the one before you: a melody, and half a bar later the same melody from the other side       music_mirror
orla    a lullaby: the woman on the Forgotten Landing, and home   music_orla
unclaimed  the same song, sung by all who were never fetched       music_unclaimed
garden  the Garden That Stayed: harp, glass and slow strings, in the sun     music_garden
reader  The Reader: a music box, and boots under it     music_reader
shadow  The Last Shadow: the melody of the garden, at night     music_shadow
star    Vorath: a very old choir, an organ, drums that do not stop                                    music_star"""
import sys; from build_boss_music import *
def hollow():
    C='Dm Bb F C Dm Gm Bb A  Dm Bb F C Gm Bb A A'.split(); s=Song(66,64,1.0)
    A='A4:3 D5:1 | C5:2 Bb4:2 | A4:3 F4:1 | G4:4 | A4:2 D5:1 E5:1 | D5:2 Bb4:2 | F4:1 G4:1 A4:2 | E4:4'; B='D5:3 F5:1 | E5:2 D5:2 | C5:3 A4:1 | G4:4 | Bb4:2 D5:2 | D5:1 C5:1 Bb4:2 | A4:2 C#5:2 | A4:4'
    s.line(A,glass,.50,0,0,.2,.9); s.line(A,glass,.14,.5,12,-.5,1.1); s.line(B,choir,.42,32,0,0,1.,vowel='o'); s.line(B,glass,.34,32,0,.3,.9); s.line(B,strings,.16,32,-12,-.4,.7)
    for i,c in enumerate(C):
        a=i*4; r=root(c,38); v=voic(c,57); up=v+[n+12 for n in v]
        for j,n in enumerate(v): s.add(choir(hz(n-12),s.b*4.2,.17,'u'),a,(-.6,0,.6)[j],1.)
        s.add(strings(hz(r-12),s.b*4.,.24,.6),a,0,.4)
        for q in range(8): s.add(harp(hz(up[(0,2,4,3,5,3,4,1)[(q+i)%8]]),.6,.20 if q%4==0 else .13),a+q*.5,-.5+q/7.,.7)
        if i%4==0: s.add(bell(hz(r+12),6.,.24),a,-.3,1.); s.add(taiko(.26,40),a,0,.8)
        if i%4==2: s.add(taiko(.16,40),a+.0,0,.9); s.add(taiko(.11,40),a+.6,0,.9)
    s.save('music_hollow',4.2,4200,.135)
def mirror():
    C='Am F C G Am Dm F E  Am F C G Dm F E E  F G Am Am F G E E  Dm Am F E Am F E E'.split(); s=Song(138,128,.6)
    A='E5:1 A5:1 G5:.5 E5:.5 D5:1 | C5:2 A4:2 | G4:1 C5:1 E5:1 G5:1 | D5:3 B4:1 | C5:1 E5:1 A5:1 C6:1 | B5:1 A5:1 F5:2 | A5:1 G5:1 F5:1 C5:1 | E5:4'; B='A5:2 C6:2 | B5:2 D6:2 | C6:1 B5:1 A5:1 E5:1 | A5:4 | F5:2 A5:2 | G5:2 B5:2 | G#5:2 B5:1 D6:1 | E6:4'; D='F5:1 A5:1 D6:2 | E5:1 A5:1 C6:2 | A5:1 C6:1 F6:1 E6:1 | D6:2 B5:2 | C6:1 A5:1 E5:1 A5:1 | F5:1 A5:1 C6:2 | B5:1 G#5:1 E5:1 G#5:1 | B5:4'
    for m,at,ins in((A,0,strings),(A,32,strings),(B,64,horn),(D,96,strings)): s.line(m,ins,.42,at,0 if ins is strings else -12,-.55,.4); s.line(m,ins,.30,at+2,0 if ins is strings else -12,.75,.7)
    s.line(A,glass,.34,32,12,-.6,.7); s.line(A,glass,.24,34,12,.8,.9); s.line(B,choir,.46,64,0,0,.7)
    for i,c in enumerate(C):
        a=i*4; r=root(c,33); v=voic(c,57); hard=i>=8
        for q in range(16): s.add(spicc(hz(r+(0,12,7,12,0,12,3 if chord(c)[1][1]==3 else 4,7)[q%8]+(12 if q%8==7 else 0)),s.b*.24,.44 if q%4==0 else .30),a+q*.25,-.45 if q%2 else .45,.2)
        for q in(0,1.5,3): s.add(bass(hz(r),s.b*.9,.44),a+q,0,.05)
        for q,g in((0,.9),(1.5,.5),(2.5,.6),(3.5,.4)): s.add(taiko(g*(1. if hard else .7),50),a+q,-.1,.25)
        if hard:
            for q in(1,3): s.add(snare(.36),a+q,.1,.25)
        for q in range(8): s.add(tick(.15 if q%2 else .08,6000),a+q*.5,.4 if q%2 else -.4,.15)
        for j,n in enumerate(v): s.add(choir(hz(n-12),s.b*3.8,.16 if hard else .10,'u'),a,(-.5,0,.5)[j],.7)
        if i%8==0: s.add(crash(.5),a,-.2 if i%16 else .2,.4)
        if i%8==7: [s.add(snare(.12+.05*k),a+2+k*.25,(-.4,.4)[k%2],.25) for k in range(8)]
    s.save('music_mirror',2.0,4600,.185)
def star():
    C='Cm Ab Fm G Cm Eb Dd G  Cm Ab Fm G Ab Fm G G  Fm Cm Dd G Ab Eb Fm G  Cm Ab Fm G Cm Ab G G'.split(); s=Song(150,128,.5)
    A='C5:3 D5:1 | Eb5:2 C5:2 | Ab4:2 C5:2 | B4:4 | C5:1 Eb5:1 G5:2 | Bb5:2 G5:2 | Ab5:2 F5:2 | G5:4'; B='G5:3 F5:1 | Eb5:2 C5:2 | F5:1 Eb5:1 D5:1 C5:1 | D5:4 | Ab5:2 C6:2 | Ab5:1 G5:1 F5:2 | G5:2 B5:2 | D6:4'; D='C6:2 Ab5:1 F5:1 | G5:2 Eb5:2 | D5:1 F5:1 Ab5:2 | B5:4 | C6:2 Eb6:2 | Bb5:2 G5:2 | Ab5:1 C6:1 F6:2 | G6:4'
    s.line(A,choir,.72,0,-12,0,.7,vowel='o'); s.line(A,horn,.44,0,-12,-.2,.4); s.line(B,choir,.74,32,0,0,.7); s.line(B,horn,.48,32,-12,.2,.4,br=1.4); s.line(D,choir,.66,64,0,0,.8); s.line(D,strings,.36,64,0,-.4,.4,bright=1.2); s.line(A,horn,.58,96,0,-.15,.4,br=1.5); s.line(A,choir,.66,96,0,.1,.7); s.line(A,glass,.26,96,12,.5,.8)
    for i,c in enumerate(C):
        a=i*4; r=root(c,24); v=voic(c,48); up=voic(c,72)+voic(c,84)
        for j,n in enumerate(v): s.add(organ(hz(n),s.b*3.9,.22),a,(-.4,0,.4)[j],.5)
        s.add(organ(hz(r+12),s.b*3.9,.34),a,0,.3)
        for q in range(16): s.add(spicc(hz(r+12+(0,0,12,0,0,7,12,0)[q%8]+(1 if q==15 else 0)),s.b*.24,.56 if q%4==0 else .34,1.2),a+q*.25,-.4 if q%2 else .4,.18)
        for q in range(4): s.add(bass(hz(r+(12 if q==3 else 0)),s.b*.8,.48),a+q,0,.04); s.add(taiko((.95,.5,.75,.55)[q],(44,58,46,62)[q]),a+q,0,.25)
        for q in(1,3): s.add(snare(.40),a+q,.08,.22)
        for q in(.75,2.75,3.5): s.add(taiko(.34,72),a+q,.3,.25)
        for q in range(8): s.add(glass(hz(up[(0,3,1,4,2,5,1,4)[(q+i)%8]]),.5,.10 if i<16 else .15),a+q*.5,-.7+q*.2,.8)
        if i%4==0: s.add(bell(hz(36),5.,.44),a,.2,.6)
        if i%8==0: s.add(crash(.7),a,-.1,.45)
        if i%8==7: s.add(rise(s.b*4,.5),a,0,.4); [s.add(taiko(.25+.06*k,60),a+2+k*.25,(-.3,.3)[k%2],.25) for k in range(8)]
    s.save('music_star',2.6,4200,.19)
LULL='A4:1 C5:1 D5:1 | E5:2 D5:1 | C5:1 A4:1 G4:1 | A4:3 | A4:1 C5:1 D5:1 | E5:1 G5:1 E5:1 | D5:1 C5:1 D5:1 | E5:3 | F5:2 E5:1 | D5:2 C5:1 | E5:2 D5:1 | C5:2 A4:1 | Bb4:1 C5:1 D5:1 | C5:1 A4:1 G4:1 | A4:2 G#4:1 | A4:3'
LC='Am Am F Am Am C G E Dm Bb C Am Bb F E Am'.split()
def orla():
    """a lullaby. She hummed it, and the chief still knows it"""
    s=Song(84,96,1.0); s.line(LULL,glass,.52,0,0,.15,1.); s.line(LULL,glass,.40,48,12,-.2,1.); s.line(LULL,strings,.20,48,0,.35,.8); s.line(LULL,choir,.16,48,-12,0,1.,vowel='u')
    for k in range(2):
        for i,c in enumerate(LC):
            a=k*48+i*3; r=root(c,38); v=voic(c,57); up=v+[n+12 for n in v]
            for q in range(6): s.add(harp(hz(up[(0,2,4,3,4,2)[q]] if q else r+12),.7,(.30,.13,.15,.18,.14,.12)[q]),a+q*.5,-.4+q*.16,.7)
            if k: s.add(strings(hz(r),s.b*3.1,.16,.5),a,0,.6)
    s.save('music_orla',4.0,4600,.12)
def unclaimed():
    """the same lullaby, sung by all of them, with oars that hit the water"""
    s=Song(126,144,.7); C=LC*3
    for k,(ins,g,t) in enumerate(((choir,.62,-12),(horn,.50,-12),(choir,.70,0))): s.line(LULL,ins,g,k*48,t,(-.2,.2,0)[k],.6,**(dict(vowel='o') if ins is choir else {}))
    s.line(LULL,glass,.30,0,12,.5,1.); s.line(LULL,strings,.34,48,0,-.5,.5); s.line(LULL,horn,.46,96,-12,.3,.4); s.line(LULL,glass,.26,96,12,-.5,1.)
    for i,c in enumerate(C):
        a=i*3; r=root(c,26); v=voic(c,50); hard=i>=16
        for j,n in enumerate(v): s.add(choir(hz(n-12),s.b*2.9,.18,'u'),a,(-.5,0,.5)[j],.7)
        s.add(organ(hz(r+12),s.b*2.9,.26),a,0,.35)
        for q in range(12 if hard else 6): n=12 if hard else 6; s.add(spicc(hz(r+12+(0,0,7,12,7,3 if chord(c)[1][1]==3 else 4)[q%6]),s.b*(.24 if hard else .45),.50 if q%(n//3)==0 else .28,1.1),a+q*3/n,-.4 if q%2 else .4,.2)
        for q,g in((0,.95),(1,.35),(2,.6)): s.add(taiko(g,(42,60,50)[q]),a+q,0,.35); s.add(bass(hz(r),s.b*.8,.42 if q==0 else .24),a+q,0,.05)
        if hard:
            for q in(1,2): s.add(snare(.26),a+q,.1,.3)
            s.add(taiko(.34,72),a+2.5,-.3,.3)
        if i%8==0: s.add(crash(.5),a,.15,.5); s.add(bell(hz(45),5.,.36),a,-.2,.8)
        if i%16==15: [s.add(taiko(.25+.06*k_,62),a+1.5+k_*.25,(-.3,.3)[k_%2],.25) for k_ in range(6)]
    s.save('music_unclaimed',2.4,4300,.18)
GARD='A4:1 C5:1 F5:2 | E5:1 D5:1 C5:2 | D5:1 F5:1 A5:2 | G5:4 | A5:1 G5:1 F5:2 | D5:1 E5:1 C5:2 | Bb4:1 D5:1 C5:1 G4:1 | A4:4'; GAR2='C5:2 F5:1 G5:1 | A5:3 F5:1 | Bb5:1 A5:1 G5:2 | C5:4 | D5:2 F5:1 A5:1 | G5:2 E5:2 | F5:1 E5:1 D5:1 E5:1 | F5:4'
def garden():
    """nothing here has changed for a thousand years"""
    C='F C Dm Bb F Dm Bb F  F Dm Gm C Dm C Bb F'.split(); s=Song(80,64,1.); s.line(GARD,glass,.44,0,0,.2,1.); s.line(GAR2,glass,.42,32,0,-.2,1.); s.line(GARD,strings,.16,0,-12,.4,.8); s.line(GAR2,strings,.20,32,0,-.4,.8)
    for i,c in enumerate(C):
        a=i*4; r=root(c,38); v=voic(c,57); up=v+[n+12 for n in v]
        for q in range(8): s.add(harp(hz(up[(0,2,4,3,5,3,4,1)[(q+i)%8]] if q else r+12),.8,(.30,.13,.16,.12,.20,.12,.15,.11)[q]),a+q*.5,-.5+q/7.,.7)
        s.add(strings(hz(r),s.b*4.1,.15,.6),a,0,.5)
        if i>7: [s.add(choir(hz(n-12),s.b*4.,.08,'u'),a,(-.6,0,.6)[j],1.) for j,n in enumerate(v)]
        if i%4==3: s.add(bell(hz(r+24),4.,.12),a+2,.4,1.)
    s.save('music_garden',4.2,5000,.12)
def reader():
    """he has only ever heard music in letters"""
    C='Gm Eb Cm D Gm Bb F D  Eb Bb Cm Gm Eb Cm D D  Gm Eb Cm D Gm Bb D Gm'.split(); s=Song(132,96,.7)
    A='G5:1 D5:1 G5:1 A5:1 | Bb5:2 G5:2 | A5:1 G5:1 F5:1 Eb5:1 | D5:4 | G5:1 A5:1 Bb5:1 C6:1 | D6:2 Bb5:2 | C6:1 A5:1 F5:1 A5:1 | F#5:4'; B='G5:2 Bb5:2 | F5:3 D5:1 | Eb5:1 F5:1 G5:1 Eb5:1 | D5:4 | Eb5:2 G5:1 Bb5:1 | A5:1 G5:1 Eb5:2 | D5:1 F#5:1 A5:1 C6:1 | D6:4'
    for m,at in((A,0),(B,32),(A,64)): s.line(m,glass,.44,at,0,.2,.8); s.line(m,horn,.42 if at else .30,at,-24,-.25,.35); at and s.line(m,strings,.30,at,-12,.4,.5)
    for i,c in enumerate(C):
        a=i*4; r=root(c,28); v=voic(c,52)
        for q,g in((0,1.),(1,.45),(2,.8),(3,.45)): s.add(taiko(g,(40,58)[q%2]),a+q,-.1,.3)
        for q in(1,3): s.add(snare(.34),a+q,.12,.25)
        for q in range(8): s.add(spicc(hz(r+12+(0,7,12,7,0,7,3 if chord(c)[1][1]==3 else 4,7)[q]),s.b*.4,.46 if q%4==0 else .28,1.1),a+q*.5,-.4 if q%2 else .4,.2); s.add(tick(.10 if q%2 else .16,5200),a+q*.5,.5,.2)
        for q in(0,2): s.add(bass(hz(r),s.b*1.4,.46),a+q,0,.05)
        if i>7: [s.add(choir(hz(n-12),s.b*3.8,.14,'o'),a,(-.5,0,.5)[j],.6) for j,n in enumerate(v)]
        if i%8==0: s.add(crash(.45),a,-.2,.4)
        if i%8==7: [s.add(snare(.12+.05*k),a+2+k*.25,(-.4,.4)[k%2],.25) for k in range(8)]
    s.save('music_reader',2.0,4600,.18)
GN='A4:1 C5:1 E5:2 | D5:1 C5:1 B4:2 | C5:1 E5:1 A5:2 | G#5:4 | A5:1 G5:1 E5:2 | D5:1 E5:1 C5:2 | B4:1 D5:1 C5:1 B4:1 | A4:4'; GN2='C5:2 E5:1 G5:1 | A5:3 E5:1 | Bb5:1 A5:1 G5:2 | E5:4 | D5:2 F5:1 A5:1 | G#5:2 E5:2 | F5:1 E5:1 D5:1 B4:1 | A4:4'
def shadow():
    """the same garden, but the sun is gone"""
    C='Am E Am E Am Dm E Am  C Am Gm Am Dm E Dm Am'.split()*2; s=Song(140,128,.8)
    for k,(m,ins,g,t) in enumerate(((GN,choir,.62,0),(GN2,horn,.52,-12),(GN,strings,.44,0),(GN2,choir,.70,0))): s.line(m,ins,g,k*32,t,(-.15,.2,-.3,0)[k],.6,**(dict(vowel='o') if ins is choir else {})); s.line(m,glass,.28,k*32,12,.5,1.)
    s.line(GN,horn,.46,64,-12,.25,.4); s.line(GN2,strings,.36,96,0,-.4,.5)
    for i,c in enumerate(C):
        a=i*4; r=root(c,28); v=voic(c,52); up=voic(c,69)+voic(c,81); hard=i>=8
        for q in range(8): s.add(harp(hz(up[(0,2,4,3,5,3,4,1)[(q+i)%8]]),.5,.20 if q%4 else .28),a+q*.5,-.5+q/7.,.6)
        for q in range(16 if hard else 8): n=16 if hard else 8; s.add(spicc(hz(r+12+(0,0,12,7,0,12,7,3)[q%8]),s.b*(.23 if hard else .42),.50 if q%4==0 else .27,1.1),a+q*4/n,-.4 if q%2 else .4,.2)
        for q,g in((0,.95),(1.5,.45),(2.5,.6),(3.25,.35)): s.add(taiko(g,(42,60)[q>1]),a+q,0,.35)
        for q in(0,2): s.add(bass(hz(r),s.b*1.6,.44),a+q,0,.05)
        if hard: [s.add(snare(.28),a+q,.1,.3) for q in(1,3)]; [s.add(choir(hz(n-12),s.b*3.8,.15,'u'),a,(-.5,0,.5)[j],.7) for j,n in enumerate(v)]
        if i%8==0: s.add(crash(.5),a,.15,.5); s.add(bell(hz(45),5.,.40),a,-.2,.8)
        if i%16==15: [s.add(taiko(.25+.06*k_,62),a+2+k_*.25,(-.3,.3)[k_%2],.25) for k_ in range(8)]
    s.save('music_shadow',2.4,4400,.18)
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['hollow','mirror','star'])]
