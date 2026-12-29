"""The films as a moving picture outside the game, with their words, title, shaking and flashes, to show the owner."""
import math,os,numpy as np; from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); FONT=f'{HERE}/../../Game/assets/fonts/heading_im_fell_english_sc.ttf'
def make(films,picture,f='/mnt/user-data/outputs/Vorath cutscenes.gif',fps=10):
    ft,big,mid=[ImageFont.truetype(FONT,s) for s in(18,46,20)]; I=[]
    for film in films.values():
        for s in film['shots']:
            r=np.random.RandomState(3); D=r.rand(s['specks'][1],3)
            for i in range(int(s['time']*fps)):
                t=i/fps; a=picture(s,t).copy()
                for x,y,v in D: a[int((y*138-t*(6+14*v)+6*math.sin(t+v*9))%138),int((x*320+t*8*v)%320)]=(200,160,255)
                sh=max([0]+[e[2]*6*math.exp(-(t-e[0])*3) for e in s['events'] if e[1]=='shake' and t>=e[0]]); fl=max([0]+[1-(t-e[0])/.35 for e in s['events'] if e[1]=='flash' and t>=e[0]]); a=a[np.clip(np.arange(138)+int(sh*math.sin(i*2.3)/2),0,137)][:,np.clip(np.arange(320)+int(sh*math.cos(i*1.7)/2),0,319)]; a=a+(255-a)*max(0,fl)
                o=s.get('open',0) or (.5 if s.get('join')=='dark' else 0); a=a*min(1,t/o) if o else a
                im=Image.new('RGB',(640,360)); im.paste(Image.fromarray(a.astype(np.uint8)).resize((640,276),0),(0,26)); d=ImageDraw.Draw(im); w=s['lines']
                for j,(t0,x) in enumerate(w):
                    t1=w[j+1][0]-.35 if j+1<len(w) else s['time']-.25; k=max(0,min(1,(t-t0)/.9,(t1-t)/.35)); k>0 and d.text((320-d.textlength(x,font=ft)/2,317),x,font=ft,fill=tuple(int(v*k) for v in(241,230,214)))
                if 'title' in s:
                    k=max(0,min(1,(t-s['title_at'])/s['title_in']))
                    if k>0: d.text((320-d.textlength(s['title'],font=big)/2,284),s['title'],font=big,fill=tuple(int(v*k) for v in(241,230,214))); d.text((320-d.textlength(s['sub'],font=mid)/2,331),s['sub'],font=mid,fill=tuple(int(v*k) for v in(200,170,235)))
                I.append(im)
    n=len(I); p=Image.new('RGB',(640*5,360*5)); [p.paste(I[int((k+.5)*n/25)],(k%5*640,k//5*360)) for k in range(25)]; p=p.quantize(80); Q=[i.quantize(palette=p,dither=0) for i in I]; Q[0].save(f,save_all=True,append_images=Q[1:],duration=1000//fps,loop=0,disposal=1); print(n,'pictures',os.path.getsize(f)//1048576,'MB'); [I[int((k+.5)*n/24)].save(f'/tmp/k4/gf{k:02d}.png') for k in range(24)] if os.path.isdir('/tmp/k4') else 0
