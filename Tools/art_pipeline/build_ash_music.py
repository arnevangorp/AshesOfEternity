"""Music of the volcano, level 1. Same instruments as the bosses (build_boss_music.py), no samples. Run: python build_ash_music.py [village] [factory]
village  a slow song for people who stayed: harp, low strings, voices far away, a heartbeat   music_ash
sylval   the boss of the secret place: strings that run and never rest                          music_sylval
magma    the right hand of the King: a slow heavy march, anvils like armour, deep voices; the second half climbs   music_magma
escape   out of the mountain, and quickly: everything runs, nothing rests                              music_escape
azrael   somebody on a cliff who cries: bells, a harp, one voice                                       music_azrael
volcano  the King of the mountain: fast, and the drums hit like he does, six quick ones, a rest and the hard one   music_volcano
castle   his stairs and his halls: a big slow step, an old organ, a horn that calls and gets no answer        music_castle
factory  hammers that never stop, a stubborn bass and a tired tune in the horns on top         music_factory"""
from build_boss_music import *
def anvil(v,f=1320): t=T(.7); return (sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*q) for m,a,q in((1,1,9),(1.51,.6,12),(2.32,.5,16),(3.17,.3,22)))*.5+filt(noise(.7),3000,9000)*np.exp(-t*70)*.8)*np.minimum(1,t/.001)*v*.5
def steam(d,v): t=T(d); return filt(noise(d),1800,8000)*np.minimum(1,t/.03)*np.exp(-t*3.2/d*1.2)*np.clip((d-t)/.1,0,1)*v*.3
def village():
    C='Dm Bb F C Gm Dm A A  Dm Bb F C Gm A Dm Dm  Bb C Am Dm Gm Bb A A'.split(); s=Song(78,96,.60)
    A='A4:3 G4:1 | F4:2 D4:2 | A4:2 C5:2 | G4:4 | Bb4:2 A4:1 G4:1 | F4:2 E4:1 D4:1 | E4:3 C#5:1 | A4:4'
    A2='A4:2 D5:2 | F5:3 E5:1 | C5:2 A4:2 | G4:2 E4:2 | Bb4:2 D5:2 | C#5:2 E5:2 | D5:4 | r:4'
    B='F5:2 D5:2 | E5:3 C5:1 | C5:2 E5:2 | D5:2 A4:2 | Bb4:1 D5:1 G5:2 | F5:2 D5:2 | E5:2 C#5:2 | A4:4'
    s.line(A,strings,.50,0,-12,-.15,.5,bright=.95); s.line(A2,strings,.44,32,0,-.15,.5,bright=1.); s.line(A2,horn,.22,32,-12,.25,.5,br=.8); s.line(B,choir,.50,64,0,.1,.8,vowel='o'); s.line(B,strings,.30,64,-12,-.3,.5)
    for i,c in enumerate(C):
        a=i*4; r=root(c,38); v=voic(c,57); P_=[r+12,v[0],v[1],v[2],v[1]+12,v[2],v[1],v[0]]
        for q,n in enumerate(P_): s.add(harp(hz(n),1.3,(.50 if q in(0,4) else .34)*(1 if i<16 else .8)),a+q*.5+rs.uniform(-.012,.012),-.35+q*.1,.45)
        s.add(strings(hz(r),s.b*3.9,.24,.3),a,.2,.4); [s.add(choir(hz(n),s.b*3.8,.11,'u'),a,(-.5,0,.5)[j],.8) for j,n in enumerate(v)] if i>=8 else None
        s.add(taiko(.30,46),a,0,.5); s.add(taiko(.18,46),a+.62,0,.5); i%4==3 and s.add(bell(hz(r+36),4.,.10),a+2,.5,.9); i%8==6 and s.add(steam(2.4,.35),a+1,-.6,.6)
    s.save('music_ash',2.6,3600,.165)
def sylval():
    """a knight who cannot stand still: strings that run and never rest, a stamping bass, the tune in the horns always one step ahead"""
    C='Dm Dm Bb A Dm F Gm A  Gm Gm Dm Dm Bb C A A  Dm C Bb A Gm F A Dm'.split(); s=Song(152,96,.42)
    A='D5:1 A4:.5 D5:.5 F5:1 E5:1 | D5:1.5 C5:.5 A4:2 | Bb4:1 D5:1 F5:1 G5:1 | E5:2 C#5:2 | D5:1 A4:.5 D5:.5 F5:1 G5:1 | A5:1.5 G5:.5 F5:2 | G5:1 F5:1 E5:1 D5:1 | C#5:2 A4:2'
    B='G5:2 Bb5:2 | A5:1.5 G5:.5 D5:2 | F5:2 A5:2 | G5:1 F5:1 D5:2 | F5:1 G5:1 F5:1 D5:1 | E5:2 G5:2 | A5:3 G5:1 | E5:2 C#5:2'
    s.line(A,horn,.52,0,-12,-.2,.3,br=1.05); s.line(B,strings,.46,32,-12,.1,.35,bright=1.15); s.line(B,choir,.26,32,-12,.3,.6,vowel='a'); s.line(A,horn,.54,64,-12,-.2,.3,br=1.1); s.line(A,strings,.36,64,0,.25,.35,bright=1.2)
    for i,c in enumerate(C):
        a=i*4; r=root(c,38); v=voic(c,62); run=[v[0],v[1],v[2],v[1]+0,v[0]+12,v[2],v[1],v[2]]
        for q in range(16): s.add(spicc(hz(run[(q+i)%8]),s.b*.24,(.46 if q%4==0 else .30)),a+q*.25,.35-.05*(q%4),.18)
        for q,g in enumerate((.62,0,.40,.52,0,.46,.56,.36)): g and s.add(spicc(hz(r+(12 if q in(3,6) else 0)),s.b*.42,g),a+q*.5,-.3,.12)
        s.add(bass(hz(r),s.b*.8,.46),a,0,.05); s.add(bass(hz(r),s.b*.5,.38),a+1.5,0,.05); s.add(bass(hz(r),s.b*.5,.36),a+3,0,.05)
        s.add(taiko(.72,54),a,0,.22); s.add(taiko(.46,60),a+1.5,.1,.22); s.add(taiko(.58,54),a+2.5,-.1,.22); i%2 and s.add(taiko(.40,64),a+3.5,.2,.22)
        for q in range(8): s.add(tick(.15 if q%2 else .09,5200,90),a+q*.5,.45,.08)
        i%2 and s.add(anvil(.20,1500),a+2,.4,.35); i%8==0 and s.add(crash(.40),a,.2,.4); i%8==7 and [s.add(taiko(.34+.06*k,60),a+2+k*.5,(-.3,.3)[k%2],.2) for k in range(4)]
    s.save('music_sylval',1.4,5200,.185)
def factory():
    C='Em Em F Em C Am B B  Em G F Em C Am B Em  Am Em F C Am Em B B'.split(); s=Song(104,96,.55)
    A='E4:1.5 G4:.5 B4:2 | A4:1 G4:1 E4:2 | F4:1.5 A4:.5 C5:2 | B4:4 | C5:1.5 B4:.5 G4:2 | A4:1 C5:1 E5:2 | D#5:2 B4:2 | F#4:4'
    A2='E5:1.5 D5:.5 B4:2 | D5:1 B4:1 G4:2 | C5:1.5 A4:.5 F4:2 | G4:2 B4:2 | E5:2 C5:2 | A4:1 B4:1 C5:2 | B4:2 D#5:2 | E5:3 r:1'
    B='C5:3 B4:1 | B4:2 G4:2 | A4:3 F4:1 | G4:4 | E5:3 C5:1 | B4:2 E5:2 | F#5:2 D#5:2 | B4:4'
    s.line(A,horn,.46,0,0,-.2,.4,br=.9); s.line(A2,horn,.50,32,0,-.2,.4); s.line(A2,strings,.26,32,0,.3,.4); s.line(B,strings,.44,64,0,-.1,.5,bright=1.05); s.line(B,choir,.34,64,-12,.2,.7,vowel='u')
    for i,c in enumerate(C):
        a=i*4; r=root(c,28); v=voic(c,52); calm=16<=i<20
        for q,(d,g) in enumerate(((0,.62),(0,.40),(12,.50),(0,.40),(1,.52),(0,.40),(12,.46),(7,.44))): s.add(bassoon(hz(r+12+d),s.b*.45,g*(.7 if calm else 1)),a+q*.5,-.25,.15); q%2==0 and s.add(spicc(hz(r+d),s.b*.42,g),a+q*.5,.2,.15)
        s.add(bass(hz(r),s.b*.9,.5),a,0,.05); s.add(bass(hz(r),s.b*.5,.38),a+2.5,0,.05); [s.add(strings(hz(n),s.b*3.8,.12,.1),a,(-.5,.1,.5)[j],.4) for j,n in enumerate(v)]
        s.add(taiko(.70,50),a,0,.25); s.add(taiko(.46,50),a+2.5,0,.25)
        if not calm: s.add(anvil(.34,1180),a+1,.35,.45); s.add(anvil(.30,1180),a+3,.35,.45); i%2 and s.add(anvil(.18,1560),a+3.5,-.4,.5)
        for q in range(8): s.add(tick(.13 if q%2 else .07,4200,80),a+q*.5,.5,.1)
        i%4==1 and s.add(steam(1.6,.5),a+2,-.6,.4); i%8==0 and s.add(crash(.34),a,.2,.4)
    s.save('music_factory',1.7,4600,.175)
def magma():
    C='Dm Dm Bb A Dm Eb Gm A  Dm Dm Bb C F Eb A A  Gm Dm Eb A Gm Bb A A  Dm Bb Gm A Dm Eb A Dm'.split(); s=Song(126,128,.52)
    A='D4:1.5 D4:.5 F4:1 A4:1 | G4:1.5 F4:.5 D4:2 | Bb4:1.5 A4:.5 F4:2 | E4:1 G4:1 C#5:2 | D5:1.5 C5:.5 A4:2 | Bb4:1 G4:1 Eb4:2 | D4:1 G4:1 Bb4:1 D5:1 | C#5:2 E5:2'
    A2='D5:1.5 D5:.5 F5:1 E5:1 | D5:1 A4:1 F4:2 | F5:1.5 D5:.5 Bb4:2 | E5:2 G5:2 | A5:1.5 G5:.5 F5:2 | G5:1 Eb5:1 Bb4:2 | C#5:1 E5:1 A5:2 | A5:4'
    B='G5:3 F5:1 | F5:2 D5:2 | Eb5:2 G5:2 | E5:3 C#5:1 | Bb5:2 G5:2 | F5:1 D5:1 Bb4:2 | C#5:2 E5:2 | G5:2 E5:2'
    A3='D5:1.5 A4:.5 D5:1 F5:1 | F5:1.5 D5:.5 Bb4:2 | G5:1.5 D5:.5 Bb4:2 | A5:2 E5:2 | D5:1 F5:1 A5:2 | Bb5:2 G5:2 | A5:1 G5:1 E5:1 C#5:1 | D5:4'
    s.line(A,horn,.58,0,-12,-.2,.35,br=1.05); s.line(A2,horn,.52,32,-12,-.2,.35,br=1.1); s.line(A2,strings,.34,32,0,.3,.4,bright=1.1); s.line(B,choir,.46,64,-12,.1,.7,vowel='a'); s.line(B,strings,.40,64,0,-.2,.4,bright=1.15); s.line(A3,horn,.60,96,-12,-.2,.3,br=1.15); s.line(A3,choir,.34,96,0,.2,.6,vowel='a')
    for i,c in enumerate(C):
        a=i*4; r=root(c,26); v=voic(c,50); big=i>=8
        for q,g in enumerate((.70,0,.40,.50,.62,0,.44,.40)): g and s.add(spicc(hz(r+12+(7 if q==3 else 0)),s.b*.44,g),a+q*.5,-.3,.15)
        s.add(bass(hz(r+12),s.b*1.1,.56),a,0,.05); s.add(bass(hz(r+12),s.b*.7,.44),a+2,0,.05); [s.add(choir(hz(n),s.b*3.8,.10 if not big else .15,'o'),a,(-.5,.1,.5)[j],.6) for j,n in enumerate(v)]
        s.add(taiko(.86,46),a,0,.25); s.add(taiko(.58,52),a+1.5,.15,.25); s.add(taiko(.74,46),a+2,-.1,.25); big and s.add(taiko(.46,60),a+3.5,.3,.25); s.add(anvil(.32,1040),a+1,.35,.4); s.add(anvil(.32,1040),a+3,.35,.4)
        if big:
            for q in range(16): s.add(spicc(hz(v[(q*2+i)%3]+(12 if q%4==3 else 0)),s.b*.22,.24 if q%4 else .36),a+q*.25,.35,.2)
        i%8==0 and s.add(crash(.46),a,.2,.4); i%8==7 and [s.add(taiko(.36+.07*k,56),a+2+k*.5,(-.3,.3)[k%2],.2) for k in range(4)]
    s.save('music_magma',1.8,4800,.185)
def escape():
    C='Em Em C D Em G Am B  Em C G D Am C B B  Am Em F B Am C B B'.split(); s=Song(172,96,.40)
    A='E5:1 B4:.5 E5:.5 G5:1 F#5:1 | E5:1.5 D5:.5 B4:2 | C5:1 E5:1 G5:2 | F#5:2 D5:2 | E5:1 G5:1 B5:2 | A5:1.5 G5:.5 D5:2 | C5:1 E5:1 A5:2 | F#5:2 D#5:2'
    B='B5:2 G5:2 | G5:2 E5:2 | D5:1 G5:1 B5:2 | A5:2 F#5:2 | A5:1 C6:1 B5:1 A5:1 | G5:2 E5:2 | F#5:3 G5:1 | F#5:2 D#5:2'
    D='A4:2 C5:2 | B4:2 E5:2 | A5:2 F5:2 | F#5:2 D#5:2 | A5:2 E5:2 | G5:2 C6:2 | B5:4 | F#5:1 A5:1 D#5:2'
    s.line(A,horn,.52,0,-12,-.2,.3,br=1.1); s.line(A,strings,.30,0,0,.3,.3,bright=1.2); s.line(B,strings,.46,32,-12,-.1,.3,bright=1.2); s.line(B,choir,.26,32,-12,.3,.6,vowel='a'); s.line(D,choir,.44,64,-12,.1,.6,vowel='a'); s.line(D,strings,.36,64,0,-.3,.35,bright=1.15)
    for i,c in enumerate(C):
        a=i*4; r=root(c,28); v=voic(c,64); run=[v[0],v[1],v[2],v[0]+12,v[2],v[1],v[2],v[1]]
        for q in range(16): s.add(spicc(hz(run[q%8]),s.b*.24,.42 if q%4==0 else .27),a+q*.25,.35-.05*(q%4),.18)
        for q in range(8): s.add(spicc(hz(r+12+(12 if q%4==3 else 0)),s.b*.42,.58 if q%2==0 else .36),a+q*.5,-.3,.12); s.add(tick(.15 if q%2 else .09,5200,90),a+q*.5,.45,.08)
        s.add(bass(hz(r+12),s.b*.8,.52),a,0,.05); s.add(bass(hz(r+12),s.b*.6,.42),a+1.5,0,.05); s.add(bass(hz(r+12),s.b*.6,.42),a+3,0,.05); s.add(taiko(.74,52),a,0,.2); s.add(taiko(.52,58),a+1,.2,.2); s.add(taiko(.62,52),a+1.5,-.1,.2); s.add(taiko(.70,52),a+2.5,0,.2); s.add(taiko(.46,60),a+3.5,.2,.2)
        i%8==0 and s.add(crash(.42),a,.2,.4); i%2 and s.add(anvil(.18,1400),a+2,.4,.35); i%4==3 and s.add(steam(1.4,.5),a+1,-.6,.4)
    s.save('music_escape',1.3,5200,.185)
def azrael():
    C='Bm G Em F# Bm D Em F#  G A Bm Bm Em F# Bm Bm'.split(); s=Song(66,64,.70)
    A='r:2 F#5:2 | B4:2 D5:2 | E5:3 G5:1 | F#5:2 C#5:2 | D5:3 B4:1 | A4:2 F#5:2 | G5:2 E5:2 | C#5:4'
    B='B4:2 D5:2 | C#5:2 E5:2 | D5:1 F#5:1 B5:2 | A5:1 F#5:3 | G5:2 E5:2 | F#5:2 C#5:2 | B4:4 | r:4'
    s.line(A,choir,.46,0,0,.05,1.,vowel='o'); s.line(B,choir,.50,32,0,.05,1.,vowel='o'); s.line(B,strings,.24,32,-12,-.3,.7)
    for i,c in enumerate(C):
        a=i*4; r=root(c,35); v=voic(c,59)
        for q,n in enumerate((r+12,v[0],v[1],v[2],v[0]+12,v[2])): s.add(harp(hz(n),1.8,.46 if q==0 else .30),a+q*.62+rs.uniform(-.02,.02),-.4+q*.14,.6)
        s.add(strings(hz(r),s.b*3.9,.22,.4),a,.2,.6); i%2==0 and s.add(bell(hz(v[1]+24),5.,.13),a,.5,1.); i%4==3 and s.add(bell(hz(v[2]+24),5.,.09),a+2,-.5,1.); i>=8 and s.add(taiko(.22,40),a,0,.7)
    s.save('music_azrael',3.2,3400,.150)
def volcano():
    C='Em Em C D Em G F B  Em Em C D Am C F B  C D Em Em Am C F# B  Em G C D Em F B Em'.split(); s=Song(152,128,.50)
    A='E4:.75 E4:.25 G4:.5 B4:.5 E5:2 | D5:.75 B4:.25 A4:1 B4:2 | C5:.75 B4:.25 G4:1 E4:2 | F#4:1 A4:1 D5:2 | E5:.75 E5:.25 D5:1 B4:2 | D5:1 B4:1 G4:2 | F4:1 A4:1 C5:1 F5:1 | D#5:2 F#5:2'
    A2='E5:.75 E5:.25 G5:1 F#5:1 E5:1 | B4:1 E5:1 G5:2 | G5:.75 E5:.25 C5:1 G5:2 | F#5:1 D5:1 A5:2 | A5:1.5 G5:.5 E5:2 | G5:1 E5:1 C5:2 | A5:1 F5:1 C5:1 F5:1 | F#5:2 D#5:2'
    B='G5:3 E5:1 | A5:3 F#5:1 | B5:2 G5:2 | E5:4 | C6:2 A5:2 | G5:2 E5:2 | F#5:2 A#5:2 | B5:4'
    A3='E5:1 B4:1 E5:1 G5:1 | B5:1.5 G5:.5 D5:2 | C6:1 G5:1 E5:2 | A5:1 F#5:1 D5:2 | B5:1 G5:1 E5:1 B4:1 | A5:1 F5:1 C5:2 | D#5:1 F#5:1 B5:2 | E5:4'
    s.line(A,horn,.60,0,0,-.2,.3,br=1.2); s.line(A,strings,.26,0,-12,.3,.3); s.line(A2,horn,.54,32,-12,-.2,.3,br=1.2); s.line(A2,strings,.38,32,0,.3,.35,bright=1.2); s.line(B,choir,.52,64,-12,.1,.7,vowel='a'); s.line(B,strings,.40,64,0,-.2,.4,bright=1.2); s.line(A3,horn,.60,96,-12,-.2,.3,br=1.2); s.line(A3,strings,.36,96,0,.3,.35,bright=1.25); s.line(A3,choir,.36,96,-12,.2,.6,vowel='a')
    for i,c in enumerate(C):
        a=i*4; r=root(c,28); v=voic(c,52); up=v+[n+12 for n in v]
        for q in range(16): s.add(spicc(hz(r+12+(0,0,12,0,7,0,12,0,0,10,12,0,7,0,12,7)[q]),s.b*.24,.56 if q%4==0 else .38),a+q*.25,-.3,.15)
        s.add(bass(hz(r+12),s.b*1.3,.58),a,0,.05); s.add(bass(hz(r+12),s.b*.5,.44),a+1.5,0,.05); s.add(bass(hz(r+12),s.b*.9,.48),a+2.5,0,.05)
        if i%2==0: [s.add(taiko(.52+.04*q,56+4*(q%2)),a+q*.25,(-.25,.25)[q%2],.2) for q in range(6)]; s.add(taiko(1.,44),a+2.5,0,.35); s.add(anvil(.34,980),a+2.5,.2,.5)
        else: s.add(taiko(.80,46),a,0,.25); s.add(taiko(.50,58),a+1.5,.2,.25); s.add(taiko(.70,46),a+2,0,.25); s.add(taiko(.42,62),a+3.25,-.2,.2); s.add(taiko(.5,58),a+3.5,.2,.2)
        s.add(snare(.40),a+1,.1,.2); s.add(snare(.44),a+3,.1,.2); [s.add(tick(.16 if q%2 else .10),a+q*.5,.35,.15) for q in range(8)]
        if i>=8:
            for q in range(8): s.add(spicc(hz(up[(q*2+i)%6]+12),s.b*.3,.26),a+q*.5,.4,.25)
        [s.add(choir(hz(n),s.b*3.8,.13,'o'),a,(-.5,.1,.5)[j],.6) for j,n in enumerate(v)]
        i%8==0 and s.add(crash(.5),a,.2,.4); i%8==7 and [s.add(snare(.16+.05*k),a+2+k*.25,.1,.2) for k in range(8)]
    s.save('music_volcano',1.6,5200,.190)
def castle():
    C='Dm Bb Gm A Dm F Eb A  Bb C Dm Dm Gm Eb A A  Dm Bb Gm A Dm Eb A Dm'.split(); s=Song(76,96,.75)
    A='D4:2 F4:1 A4:1 | Bb4:3 A4:1 | G4:2 D4:1 G4:1 | E4:4 | A4:2 D5:1 C5:1 | A4:2 F4:2 | G4:1 Bb4:1 Eb5:2 | C#5:4'
    B='D5:3 F5:1 | E5:2 C5:2 | A4:4 | r:4 | Bb4:2 D5:1 G5:1 | G5:2 Eb5:2 | E5:3 C#5:1 | A4:4'
    s.line(A,horn,.46,0,-12,-.2,.7,br=.9); s.line(B,choir,.50,32,0,.1,.9,vowel='o'); s.line(B,strings,.24,32,-12,-.3,.6); s.line(A,strings,.36,64,0,.25,.6); s.line(A,horn,.40,64,-12,-.2,.7,br=.9)
    for at,v in((44,.34),(47,.13)): s.line('A3:.5 A3:.5 D4:2',horn,v,at,0,-.4 if v>.2 else .7,1.2,br=1.)
    for i,c in enumerate(C):
        a=i*4; r=root(c,26); v=voic(c,50)
        s.add(organ(hz(r+12),s.b*3.95,.34),a,0,.6); [s.add(organ(hz(n),s.b*3.95,.13),a,(-.4,0,.4)[j],.7) for j,n in enumerate(v)]
        s.add(taiko(.66,42),a,0,.5); s.add(taiko(.34,42),a+2,0,.5); s.add(taiko(.24,56),a+3.5,.2,.4)
        for q in range(8): s.add(harp(hz((v+[v[0]+12])[(0,1,2,3,2,1,2,1)[q]]+12),.4,.17 if q%4 else .26),a+q*.5,-.4+q*.1,.6)
        i%4==3 and s.add(anvil(.12,740),a+3,.6,1.); i%4==0 and s.add(bell(hz(r+36),5.,.20),a,-.4,1.)
    s.save('music_castle',3.0,3600,.150)
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['village','factory','sylval','magma','escape','azrael','volcano','castle'])]
