"""One theme for every boss, all of it calculated here, no samples. Run: python build_boss_music.py [name ...]
vargun  a proud march with war drums and horns                      music_vargun
morr    a limping music-box waltz; in the middle he calls and nobody answers   music_morr
knight  glass bells, harp and voices, cold and gentle               music_knight
gorath  organ, a bell and a slow lament, first life                 music_gorath
sentinel  a holy march with organ, glass and bells, in the gold cave   music_sentinel
king    the same lament, twice as fast and on fire, second life     music_king"""
import numpy as np, subprocess, os, sys, wave
SR=32000; HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','..','Game','assets','audio'); TMP=os.environ.get('MUSIC_TMP','/tmp/music'); os.makedirs(TMP,exist_ok=True)
rs=np.random.RandomState(5); PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def num(s): return PC[s[0]]+(1 if '#' in s else -1 if 'b' in s[1:] else 0)+12*(int(s[-1])+1)
hz=lambda n:440*2**((n-69)/12)
T=lambda d:np.arange(int(SR*d))/SR
def adsr(t,d,a,r,s=1.,k=0.): return np.minimum(1,t/a)*np.clip((d-t)/r,0,1)*(s+(1-s)*np.exp(-t*6))*np.exp(-k*t)
def filt(x,lo=None,hi=None,o=4):
    X=np.fft.rfft(x); f=np.maximum(np.fft.rfftfreq(len(x),1/SR),1); g=np.ones_like(f)
    if hi: g/=np.sqrt(1+(f/hi)**o)
    if lo: g/=np.sqrt(1+(lo/f)**o)
    return np.fft.irfft(X*g,len(x))
def noise(d): return rs.normal(size=int(SR*d))
def harm(f,t,amp,det=0.,vib=0.,vr=5.2,ph=None):
    p=2*np.pi*f*(1+det)*t+(vib*f/vr*np.sin(2*np.pi*vr*t+rs.rand()*6)*np.minimum(1,t/.35) if vib else 0); return sum(a*np.sin(k*p+(ph if ph is not None else rs.rand()*6.28)) for k,a in enumerate(amp,1) if a and f*k<13500)
# ---- instruments: (frequency, seconds, loudness)
def strings(f,d,v,a=.07,bright=1.): t=T(d+.25); return sum(harm(f,t,[1/k**(1.25/bright) for k in range(1,15)],q,.0035) for q in(-.004,.0005,.0042))*adsr(t,d+.25,a,.25)*v*.30
def spicc(f,d,v,bright=1.): t=T(min(d,.34)); return sum(harm(f,t,[1/k**(1.05/bright) for k in range(1,13)],q) for q in(-.003,.003))*adsr(t,min(d,.34),.006,.08,.25,5.)*v*.42
def horn(f,d,v,br=1.):
    t=T(d+.12); e=adsr(t,d+.12,.055,.14,.82); return sum((1/k**1.05)*np.clip(e*1.35-(k-1)*.085/br,0,1)*np.sin(k*(2*np.pi*f*t+.0022*f/5*np.sin(2*np.pi*4.8*t)*np.minimum(1,t/.5))+k) for k in range(1,13) if f*k<12000)*v*.62
def choir(f,d,v,vowel='a'):
    t=T(d+.4); x=sum(harm(f,t,[1/k**.9 for k in range(1,18)],q,.006,4.6+i*.35) for i,q in enumerate((-.006,-.002,.003,.0065))); F={'a':((730,1),(1090,.55),(2440,.22)),'o':((480,1),(860,.45),(2300,.10)),'u':((330,1),(720,.25),(2200,.05))}[vowel]; X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/SR); g=sum(a*np.exp(-((fr-c)/(c*.16+60))**2) for c,a in F)+.10/(1+(fr/900)**2); return np.fft.irfft(X*g,len(x))*adsr(t,d+.4,.16,.4)*v*.60
def organ(f,d,v): t=T(d+.15); return sum(a*np.sin(2*np.pi*f*m*t+m) for m,a in((.5,.55),(1,1),(1.5,.28),(2,.62),(3,.30),(4,.34),(6,.12),(8,.14)))*adsr(t,d+.15,.03,.15)*(1+.03*np.sin(2*np.pi*5.7*t))*v*.32
def bell(f,d,v): t=T(d); return sum(a*np.exp(-t*q)*np.sin(2*np.pi*f*m*t) for m,a,q in((.5,.6,.5),(1,1,.8),(1.19,.55,1.1),(1.5,.35,1.4),(2,.5,1.8),(2.74,.3,2.8),(3.76,.18,4)))*np.minimum(1,t/.003)*np.clip((d-t)/.3,0,1)*v*.40
def glass(f,d,v): d=max(d,1.6); t=T(d); return sum(a*np.exp(-t*q)*np.sin(2*np.pi*f*m*t+.9*np.exp(-t*7)*np.sin(2*np.pi*f*3.5*t)) for m,a,q in((1,1,1.5),(2.002,.28,2.6),(4.01,.10,5)))*np.minimum(1,t/.006)*np.clip((d-t)/.3,0,1)*v*.42
def box(f,d,v): t=T(1.5); w=1+.0016*np.sin(2*np.pi*.9*t+rs.rand()*6); return (np.sin(2*np.pi*f*t*w)*np.exp(-t*3.2)+.42*np.sin(2*np.pi*f*3.02*t)*np.exp(-t*9)+.2*np.sin(2*np.pi*f*5.9*t)*np.exp(-t*20))*np.minimum(1,t/.0015)*np.clip((1.5-t)/.2,0,1)*v*.5
def harp(f,d,v): t=T(1.3); return harm(f,t,[1,.55,.30,.16,.08],ph=0)*np.exp(-t*4.2)*np.minimum(1,t/.003)*np.clip((1.3-t)/.2,0,1)*v*.42
def bassoon(f,d,v): t=T(min(d,.42)); return harm(f,t,[.5,1,.8,.35,.45,.2,.12,.08],0,.002)*adsr(t,min(d,.42),.012,.10,.6,2.5)*v*.42
def bass(f,d,v): t=T(d); return np.tanh(harm(f,t,[1,.6,.35,.2,.1],ph=0)*1.4)*adsr(t,d,.008,.05,.6,1.5)*v*.5
def taiko(v,f=58): t=T(.9); return (np.sin(2*np.pi*(f*t+f*.55/16*(1-np.exp(-16*t))))*np.exp(-t*5.2)*1.1+filt(noise(.9),60,700)*np.exp(-t*26)*.7+filt(noise(.9),1500,5000)*np.exp(-t*90)*.25)*v
def timp(n,v): t=T(1.4); f=hz(n); return (sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*q) for m,a,q in((1,1,2.6),(1.5,.45,3.6),(1.99,.3,4.6),(2.44,.16,6)))+filt(noise(1.4),80,900)*np.exp(-t*34)*.5)*v*.8
def snare(v): t=T(.28); return (filt(noise(.28),900,7000)*np.exp(-t*17)*.55+np.sin(2*np.pi*185*t)*np.exp(-t*24)*.6)*v
def tick(v,lo=3000,k=60): t=T(.09); return filt(noise(.09),lo,9000)*np.exp(-t*k)*v
def wood(v,f=820): t=T(.12); return np.sin(2*np.pi*f*t)*np.exp(-t*48)*v
def crash(v): t=T(2.2); return filt(noise(2.2),2500,11000)*np.exp(-t*2.1)*np.minimum(1,t/.004)*v*.34
def rise(d,v): t=T(d); return filt(noise(d),500,6000)*(t/d)**3*v*.4
class Song:
    """a loop: what rings on after the end comes back in at the start"""
    def __init__(s,bpm,beats,lead=1.): s.lead=lead; s.b=60/bpm; s.n=int(SR*s.b*beats); s.dry=np.zeros((s.n,2)); s.wet=np.zeros((s.n,2))
    def add(s,x,beat,pan=0.,rev=.3):
        i=(int(beat*s.b*SR)+np.arange(len(x)))%s.n; l,r=np.sqrt((1-pan)/2)*1.414,np.sqrt((1+pan)/2)*1.414
        for z,g in((s.dry,1.),(s.wet,rev)): np.add.at(z[:,0],i,x*l*g); np.add.at(z[:,1],i,x*r*g)
    def line(s,notes,ins,v,at=0.,up=0,pan=0.,rev=.3,leg=.96,stretch=1.,**k):
        """'E4:1.5 r:1 | B4:2'  note:beats, bars are only for the eye"""
        p=at
        for w in notes.replace('|',' ').split():
            n,d=w.split(':'); d=float(d)*stretch
            if n!='r': s.add(ins(hz(num(n)+up),d*s.b*leg,v*s.lead,**k),p+rs.uniform(-.006,.006),pan,rev)
            p+=d
        return p
    def save(s,name,room=2.2,dark=4200,loud=.20):
        t=T(min(room*1.6,s.n/SR)); ir=np.zeros((s.n,2)); 
        for c in(0,1): ir[:len(t),c]=filt(noise(len(t)/SR)[:len(t)],120,dark)*np.exp(-t*6.9/room)*np.minimum(1,t/.018)
        ir/=np.sqrt((ir**2).sum(0))[None]; w=np.stack([np.fft.irfft(np.fft.rfft(s.wet[:,c])*np.fft.rfft(ir[:,c]),s.n) for c in(0,1)],1); L=s.dry+w*.85
        L=np.stack([filt(L[:,c],28,None) for c in(0,1)],1); L*=loud/np.sqrt((L**2).mean()); L=np.tanh(L*1.15)/1.15; L*=min(1.,.92/np.abs(L).max())
        p=f'{TMP}/{name}.wav'; f=wave.open(p,'wb'); f.setparams((2,2,SR,0,'NONE','')); f.writeframes((L*32767).astype('<i2').tobytes()); f.close(); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-c:a','libvorbis','-q:a','4',f'{OUT}/{name}.ogg'],check=True)
        print(f'{name}: {s.n/SR:.1f} s, loud {np.sqrt((L**2).mean()):.3f}, peak {np.abs(L).max():.2f}')
CH={'':(0,4,7),'m':(0,3,7),'d':(0,3,6),'s':(0,5,7)}
def chord(c):
    """'Em' -> root pitch class and the steps of the chord"""
    r=c[:2] if len(c)>1 and c[1] in '#b' else c[0]; return PC[r[0]]+(1 if '#' in r else -1 if 'b' in r[1:] else 0),CH[c[len(r):]]
def voic(c,low):
    """the three notes of a chord, the lowest one just above `low`"""
    r,q=chord(c); return [low+(r+x-low)%12 for x in q]
def root(c,low): return low+(chord(c)[0]-low)%12
# =================================================================== 1 Vargun: a proud old warden, two hundred years at his post
def vargun():
    C='Em Em C D Em G Am B  Em D C G Am Em B B  C D Em Em Am C B B'.split(); s=Song(116,96,.55)
    A='E4:1.5 G4:.5 B4:2 | A4:1 G4:.5 A4:.5 B4:2 | C5:1.5 B4:.5 G4:2 | A4:1 F#4:1 D4:2 | E4:1.5 G4:.5 B4:1 E5:1 | D5:1.5 B4:.5 G4:2 | A4:1 C5:1 E5:1 C5:1 | B4:3.5 r:.5'
    A2='E5:1.5 D5:.5 B4:2 | A4:1 F#4:1 A4:1 D5:1 | C5:1.5 B4:.5 G4:1 E4:1 | D4:1 G4:1 B4:2 | C5:1 B4:1 A4:1 E4:1 | G4:2 B4:2 | A4:1 B4:1 D#5:1 F#5:1 | B4:3.5 r:.5'
    B='E5:3 D5:1 | F#5:3 D5:1 | G5:2 F#5:1 E5:1 | B4:4 | C5:2 E5:1 A5:1 | G5:2 E5:2 | F#5:2 D#5:1 B4:1 | B4:4'
    s.line(A,horn,.62,0,0,-.15,.35); s.line(A,horn,.36,0,-12,.2,.35); s.line(A2,horn,.60,32,0,-.15,.35,br=1.2); s.line(A2,strings,.30,32,12,.3,.4)
    s.line(B,horn,.58,64,-12,-.2,.35,br=1.2); s.line(B,choir,.62,64,0,.0,.6); s.line(B,strings,.30,64,0,.35,.4)
    for i,c in enumerate(C):
        a=i*4; r=root(c,28); v=voic(c,52)
        for q in range(8): s.add(spicc(hz(r+12+(0 if q in(0,2,3,6) else 7 if q in(1,5) else 12)),s.b*.45,.62 if q%4==0 else .45),a+q*.5,-.3,.2)
        s.add(bass(hz(r),s.b*1.4,.55),a,0,.05); s.add(bass(hz(r),s.b*.9,.42),a+2,0,.05); s.add(bass(hz(r),s.b*.45,.36),a+3.5,0,.05)
        for j,n in enumerate(v): s.add(strings(hz(n),s.b*3.8,.17,.12),a,(-.5,.1,.5)[j],.4)
        for q,g in((0,1.),(.75,.42),(1,.62),(2,.92),(2.5,.40),(3,.60),(3.5,.5)): s.add(taiko(g*.66,(52,64)[q in(1,3)]),a+q,(-.2,.25)[q in(1,3)],.28)
        for q in(1,3): s.add(snare(.34),a+q,.1,.25)
        if i%8==7: [s.add(snare(.14+.05*k),a+2+k*.25,.1,.2) for k in range(8)]
        if i%8==0: s.add(crash(.6),a,.2,.4)
    s.save('music_vargun',1.9)
# =================================================================== 2 Morr: keeps the chair warm, the crown is too big for him
def morr():
    C='Gm Gm Cm Gm Eb Cm D D  Gm Gm Cm F Bb Eb D Gm  Eb Bb Cm Gm Eb Bb Cm D  Gm Gm Gm Gm Gm Gm D D'.split(); s=Song(144,96,.60)
    A='D5:1 G5:1 A5:1 | Bb5:2 A5:1 | G5:1 Eb5:1 C5:1 | D5:3 | Eb5:1 G5:1 Bb5:1 | A5:1 G5:1 Eb5:1 | F#5:1 D5:1 F#5:1 | A5:3'
    A2='D5:1 G5:1 A5:1 | Bb5:2 A5:1 | G5:1 Eb5:1 C5:1 | F5:2 Eb5:1 | D5:1 F5:1 Bb5:1 | G5:2 Eb5:1 | D5:1 C5:1 A4:1 | G4:3'
    B='Bb4:2 Eb5:1 | D5:2 Bb4:1 | C5:1 D5:1 Eb5:1 | D5:3 | G5:2 F5:1 | F5:1 D5:1 Bb4:1 | Eb5:1 D5:1 C5:1 | D5:3'
    s.line(A,box,.80,0,0,.15,.4); s.line(A,box,.24,0,12,-.3,.5); s.line(A2,box,.80,24,0,.15,.4); s.line(A2,strings,.26,24,-12,-.25,.4); s.line(B,strings,.44,48,0,-.1,.45,bright=1.1); s.line(B,horn,.24,48,-12,.3,.4); s.line(B,box,.26,48,12,.4,.5)
    # he calls the guards. Only the hall answers
    for at,call,v in((72,'D4:.5 D4:.5 G4:2',.62),(78,'D4:.5 D4:.5 Bb4:2',.55),(84,'D4:.5 D4:.5 G4:1.6',.34)): s.line(call,horn,v,at,0,-.1,.9,br=1.1); s.line(call,horn,v*.22,at+3.1,0,.7,1.4,br=.6)
    s.line('A4:1 D5:1 F#5:1 | A5:1 C6:1 D6:1',box,.6,90,0,.15,.4)
    for i,c in enumerate(C):
        a=i*3; r=root(c,31); v=voic(c,55); quiet=24<=i<30
        s.add(bassoon(hz(r+(7 if i%2 else 0)),s.b*.9,.26 if quiet else .62),a,-.25,.2)
        if not quiet:
            for q in(1,2): [s.add(spicc(hz(n),s.b*.4,.24),a+q+(.05 if q==2 else 0),(-.4,.0,.4)[j],.3) for j,n in enumerate(v)]; s.add(wood(.16,(760,620)[q-1]),a+q,.4,.3)
            s.add(taiko(.62,50),a,0,.25); i%2 and s.add(taiko(.26,74),a+2.5,.2,.25); i>=16 and i<24 and [s.add(tick(.20),a+q,.3,.2) for q in(0,.5,1,1.5,2,2.5)]
        else: s.add(taiko(.22,44),a,0,.6); s.add(wood(.08,700),a+1.5,.5,.8)
        if i in(0,16): s.add(crash(.36),a,.2,.4)
    s.save('music_morr',2.0,3800,.175)
# =================================================================== 3 The Sleeping Knight: a servant of the land of death
def knight():
    C='Bm C Bm Am Bm G C F#  Bm C Bm Am Bm G C F#  Em Bm C Bm Em G F# F#'.split(); s=Song(108,96,1.25)
    A='F#5:3 E5:1 | G5:2 E5:2 | F#5:1 D5:1 B4:2 | C5:2 A4:2 | D5:3 F#5:1 | G5:2 B5:2 | C6:2 G5:2 | F#5:4'
    A2='B4:2 D5:2 | E5:3 C5:1 | D5:2 F#5:2 | E5:4 | F#5:2 B5:2 | D6:2 B5:2 | C6:1 B5:1 G5:1 E5:1 | F#5:4'
    B='G5:2 F#5:2 | D5:4 | E5:2 G5:2 | F#5:4 | B5:2 A5:1 G5:1 | D5:2 G5:2 | F#5:2 A#5:2 | F#5:4'
    s.line(A,glass,.70,0,0,.2,.7); s.line(A,glass,.22,.25*3,12,-.5,.9); s.line(A2,strings,.40,32,0,-.15,.6); s.line(A2,glass,.42,32,12,.35,.8); s.line(B,choir,.66,64,0,0,.8,vowel='o'); s.line(B,glass,.50,64,0,.25,.7); s.line(B,strings,.26,64,-12,-.35,.5)
    for i,c in enumerate(C):
        a=i*4; r=root(c,35); v=voic(c,59); up=v+[n+12 for n in v]
        for j,n in enumerate(v): s.add(choir(hz(n-12),s.b*3.9,.24,'u'),a,(-.5,0,.5)[j],.8)
        for q in range(16): s.add(harp(hz(up[(0,2,1,3,2,4,3,5,4,3,5,2,4,1,3,2)[q]]),.3,.30 if q%4==0 else .21),a+q*.25,-.5+q/15.,.45)
        s.add(strings(hz(r-12),s.b*3.7,.34,.15),a,0,.25)
        for q,g in((0,.60),(.5,.34),(2,.46),(2.5,.26)): s.add(taiko(g*(1. if i<8 else 1.3),46),a+q,0,.35)
        if i>=8:
            for q in range(8): s.add(spicc(hz(r+(12 if q%3 else 24)),s.b*.4,.34),a+q*.5,.35,.3); s.add(tick(.11 if q%2 else .18,5000),a+q*.5,-.35,.35)
            s.add(taiko(.36,70),a+3,.3,.35); s.add(taiko(.26,70),a+3.5,.4,.35)
        if i%8==0: s.add(bell(hz(47),5.,.42),a,-.2,.8)
    s.save('music_knight',3.4,5200,.165)
# =================================================================== 4 and 5 King Gorath: one lament, two lives
LAM='Eb4:1.5 D4:.5 C4:2 | D4:3 G3:1 | C4:1.5 Bb3:.5 Ab3:2 | B3:4 | C4:1 Eb4:1 G4:2 | F4:1.5 Eb4:.5 C4:2 | D4:1 F4:1 Ab4:1 F4:1 | G4:4 | C5:2 Bb4:1 Ab4:1 | G4:3 Eb4:1 | F4:1 Ab4:1 C5:2 | G4:4 | Ab4:1.5 G4:.5 Eb4:2 | F4:1 Eb4:1 C4:2 | B3:2 D4:2 | G4:4'
LC='Cm Gm Ab G Cm Fm Dd G Ab Eb Fm Cm Ab Fm G G'.split()
def gorath():
    s=Song(80,64,.62); s.line(LAM,horn,.62,0,0,-.1,.45,br=1.1); s.line(LAM,horn,.42,0,-12,.15,.45); s.line(LAM,choir,.46,0,0,.2,.7,vowel='o')
    for i,c in enumerate(LC):
        a=i*4; r=root(c,24); v=voic(c,48)
        for j,n in enumerate(v): s.add(organ(hz(n),s.b*3.95,.30),a,(-.3,0,.3)[j],.5); i>=8 and s.add(strings(hz(n+12),s.b*3.9,.17,.2),a,(.5,-.1,-.5)[j],.5)
        s.add(organ(hz(r+12),s.b*3.95,.46),a,0,.3); s.add(bass(hz(r),s.b*3.6,.34),a,0,.05)
        for q in range(8): s.add(spicc(hz(r+12+(12 if q%4==3 else 0)),s.b*.45,.46 if q%2==0 else .30),a+q*.5,-.25,.25)
        for q,g in((0,1.),(2,.62),(3,.40),(3.5,.55)): s.add(timp(r+12+(7 if q==2 else 0),g*.52),a+q,.15,.35)
        s.add(taiko(.86,42),a,0,.35); s.add(taiko(.55,42),a+2.5,-.1,.35); s.add(taiko(.40,60),a+3.75,.2,.3)
        if i%2==0: s.add(bell(hz(36),6.,.52),a,.25,.7)
        if i%8==0: s.add(crash(.6),a,-.1,.5)
        if i%4==3: [s.add(timp(r+12,.12+.04*k),a+2+k*.25,.15,.35) for k in range(8)]
    s.save('music_gorath',3.2,3600,.19)
def king():
    s=Song(158,128,.46); s.line(LAM,horn,.60,0,0,-.15,.35,stretch=2.,br=1.5); s.line(LAM,horn,.40,0,-12,.2,.3,stretch=2.,br=1.5); s.line(LAM,choir,.62,0,12,.1,.6,stretch=2.); s.line(LAM,strings,.34,0,12,-.35,.4,stretch=2.,bright=1.2)
    for i,c in enumerate(LC):
        a=i*8; r=root(c,24); v=voic(c,60); s.add(rise(s.b*4,.5),a+4,0,.4) if i in(7,15) else None
        for q in range(32):
            z=(0,0,12,0,7,0,12,3 if chord(c)[1][1]==3 else 4)[q%8]; s.add(spicc(hz(r+12+z),s.b*.24,.56 if q%8==0 else .36,1.15),a+q*.25,-.4 if q%2 else .4,.18)
        for q in range(8): s.add(bass(hz(r+(12 if q%4==3 else 0)),s.b*.8,.50),a+q,0,.04); s.add(snare(.44) if q%2 else taiko(.92,48),a+q,.05,.22); s.add(tick(.20,6000),a+q+.5,.4,.15)
        for q in(.5,2.5,2.75,4.5,6.5,6.75): s.add(taiko(.52,56),a+q,-.15,.22)
        for q in((0,3,6) if i%2==0 else (0,2,3,6,7)): [s.add(organ(hz(n),s.b*.7,.24),a+q,(-.4,0,.4)[j],.4) for j,n in enumerate(v)]; i>=8 and [s.add(choir(hz(n),s.b*.6,.20),a+q,(.4,0,-.4)[j],.6) for j,n in enumerate(v)]
        if i%2==0: s.add(crash(.7),a,(-.3,.3)[i//2%2],.35); s.add(bell(hz(48),4.,.34),a,.3,.6)
        if i%4==3: [s.add(snare(.12+.035*k),a+6+k*.125,.1,.2) for k in range(16)]
    s.save('music_king',1.7,5200,.215)
# =================================================================== 6 the Eternal Sentinel: a holy march that never gets tired
def sentinel():
    M_='D5:3 A4:1 | Bb4:2 G4:2 | A4:3 F4:1 | E4:4 | D5:2 E5:1 F5:1 | E5:2 C5:2 | D5:1 C5:1 Bb4:1 G4:1 | A4:4'; CH='Dm Gm F A Bb C Gm A'.split()
    s=Song(126,64,.5); s.line(M_+' | '+M_,horn,.5,0,-12,-.1,.4,br=1.3); s.line(' | '.join([M_]),choir,.5,32,0,.15,.7); s.line(' | '.join([M_]),strings,.3,32,12,-.3,.4,bright=1.2)
    for i in range(16):
        c=CH[i%8]; a=i*4; r=root(c,24); v=voic(c,52)
        for j,n in enumerate(v): s.add(organ(hz(n),s.b*3.8,.26),a,(-.35,0,.35)[j],.5)
        for q in range(16): s.add(glass(hz(v[q%3]+24),.5,.10 if i<8 else .16),a+q*.25,.5 if q%2 else -.5,.5) if q%2==0 or i>=8 else None
        for q in range(8): s.add(spicc(hz(r+12+(12 if q in(3,6) else 0)),s.b*.42,.5 if q%4==0 else .32),a+q*.5,-.2,.2)
        for q,g in((0,.95),(1.5,.45),(2,.75),(3.5,.5)): s.add(taiko(g,50),a+q,0,.25)
        for q in(1,3): s.add(snare(.34),a+q,.1,.25)
        if i%2==0: s.add(bell(hz(r+24),4.,.40),a,.25,.7)
        if i%8==0: s.add(crash(.6),a,-.1,.5)
        if i%8==7: [s.add(snare(.10+.03*k),a+2+k*.25,.1,.2) for k in range(8)]
    s.save('music_sentinel',2.4,5200,.20)
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['vargun','morr','knight','gorath','king','sentinel'])]
