"""The wind of the last place, and the sounds of Dray. All calculated. Writes Game/assets/audio/wind.ogg and dray_*.wav"""
from build_boss_music import *
import build_boss_music as BB
def loopnoise(n,seed):
    r=np.random.RandomState(seed); return r.normal(size=n)
def wind(d=34.):
    """air that whistles through a broken window: noise pushed through narrow, slowly wandering tones. Ends where it starts"""
    n=int(SR*d); t=np.arange(n)/SR; out=np.zeros((n,2)); w=2*np.pi/d
    for k,(f0,dep,rates,amp,pan) in enumerate(((620,.30,(3,7,11),1.,-.4),(930,.26,(2,5,13),.75,.45),(1370,.22,(4,9,15),.42,-.1),(410,.18,(1,6,10),.8,.2))):
        r=np.random.RandomState(k+4); ph=r.rand(6)*6.28; f=f0*(1+dep*(.55*np.sin(w*rates[0]*t+ph[0])+.3*np.sin(w*rates[1]*t+ph[1])+.15*np.sin(w*rates[2]*t+ph[2]))); gust=np.clip(.30+.45*np.sin(w*rates[0]*t+ph[3])+.35*np.sin(w*rates[1]*t+ph[4])+.2*np.sin(w*(rates[2]+6)*t+ph[5]),0,1)**1.6
        m=np.fft.rfft(loopnoise(n,k+20)); fr=np.fft.rfftfreq(n,1/SR); a=np.fft.irfft(m*np.exp(-(fr/13.)**2),n); b=np.fft.irfft(np.fft.rfft(loopnoise(n,k+40))*np.exp(-(fr/13.)**2),n); p=2*np.pi*np.cumsum(f)/SR; p=p-(p[-1]%(2*np.pi))*t/d; x=(a*np.cos(p)+b*np.sin(p)); x/=np.sqrt((x**2).mean()); x*=gust*amp; out[:,0]+=x*np.sqrt((1-pan)/2); out[:,1]+=x*np.sqrt((1+pan)/2)
    body=filt(loopnoise(n,70),60,420); body/=np.sqrt((body**2).mean()); air=filt(loopnoise(n,71),500,2600); air/=np.sqrt((air**2).mean()); g=.45+.3*np.sin(w*3*t+1)+.2*np.sin(w*7*t); out+=(body*.55*g)[:,None]+(air*.16*g**2)[:,None]; out*=.115/np.sqrt((out**2).mean()); return np.tanh(out*1.2)/1.2
def ogg(n,L):
    p=f'{TMP}/{n}.wav'; f=wave.open(p,'wb'); f.setparams((2,2,SR,0,'NONE','')); f.writeframes((L*32767).astype('<i2').tobytes()); f.close(); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-c:a','libvorbis','-q:a','3',f'{OUT}/{n}.ogg'],check=True)
def wav(n,x,v): x=x/np.abs(x).max()*v; f=wave.open(f'{OUT}/{n}.wav','wb'); f.setparams((1,2,SR,0,'NONE','')); f.writeframes((x*32767).astype('<i2').tobytes()); f.close()
def glide(f0,f1,d,k=1.): t=T(d); f=f0+(f1-f0)*(t/d)**k; return np.sin(2*np.pi*np.cumsum(f)/SR)
if __name__=='__main__':
    ogg('wind',wind()); d=.55; t=T(d); wav('dray_vanish',(filt(noise(d),700,6000)*(t/d)**1.5+glide(300,1500,d,2)*.25*(t/d))*np.clip((d-t)/.04,0,1),.5)
    d=.5; t=T(d); wav('dray_appear',(filt(noise(d),300,4000)*np.exp(-t*9)+glide(900,120,d,.5)*np.exp(-t*7)*.6),.6); d=.45; t=T(d); wav('dray_wave',filt(noise(d),500,5000)*np.sin(np.pi*np.minimum(1,t/d))**1.5+glide(1400,300,d)*np.exp(-t*6)*.35,.55)
    d=1.5; t=T(d); wav('dray_hole',(glide(140,38,d,.6)*np.exp(-t*1.4)+filt(noise(d),40,260)*np.exp(-t*2)*.8+glide(70,30,d)*.6)*np.minimum(1,t/.05)*np.clip((d-t)/.2,0,1),.85); d=1.; t=T(d); wav('dray_star',glide(2400,260,d,.5)*(t/d)*.4*np.clip((d-t)/.03,0,1)+filt(noise(d),400,3000)*(t/d)**3*.7*np.clip((d-t)/.03,0,1),.4)
    x=np.zeros(int(SR*1.9)); [np.add.at(x,(int(SR*a)+np.arange(len(g))),g) for a,g in((i*.05,glass(hz(n),.9,.6)[:int(SR*1.4)]) for i,n in enumerate((62,69,74,77,81)))]; wav('dray_ring',x,.5); d=1.1; t=T(d); wav('souls',sum(choir(hz(n),.8,.5,'u')[:int(SR*d)] for n in(62,65,69))*np.minimum(1,t/.06)+filt(noise(d),900,4000)*np.exp(-t*4)*.12,.55); print('ok')
