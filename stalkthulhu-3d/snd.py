import os, numpy as np, wave, subprocess
sr=48000;N=sr*16;r=np.random.default_rng(11);fx=np.zeros((N,2));mu=np.zeros((N,2))
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);h=np.ones_like(f)
    if hi:h/=1+(f/hi)**4
    if lo:h*=(f/lo)**4/(1+(f/lo)**4)
    return np.fft.irfft(X*h,len(x))
T=lambda d:np.arange(int(d*sr))/sr
nz=lambda n:r.normal(size=n)
def put(y,t,g=1,pan=0,bus=None):
    b=fx if bus is None else bus;i=int(t*sr);y=y[:max(0,N-i)];y=y/(abs(y).max()+1e-9)*g;b[i:i+len(y),0]+=y*(1-max(0,pan));b[i:i+len(y),1]+=y*(1+min(0,pan))
def boom(t,g,d=1.6,pan=0):
    a=T(d);y=np.sin(2*np.pi*(38*a+60*(1-np.exp(-a*9))/9))*np.exp(-a*3.2/d)*1.2+filt(nz(len(a)),hi=500)*np.exp(-a*4/d)*5+filt(nz(len(a)),lo=900,hi=5000)*np.exp(-a*16)*1.2;put(np.tanh(y*1.4),t,g,pan)
def thunder(t,g,d=3):
    a=T(d);w=np.interp(a,np.arange(0,d+.3,.17),r.uniform(.3,1,len(np.arange(0,d+.3,.17))));y=filt(nz(len(a)),hi=120)*np.exp(-a*2.4/d)*w;y/=abs(y).max();c=sum(np.where(a>=q,np.exp(-np.maximum(a-q,0)/.04),0) for q in(0,.06,.13))*filt(nz(len(a)),hi=4000);put(np.tanh(1.5*(y+.6*c/abs(c).max())),t,g,r.uniform(-.4,.4))
def roar(t,d,g,f0=62):
    a=T(d);e=np.minimum(a/.12,1)*np.minimum((d-a)/.35,1);f=f0*(1+.35*np.sin(np.pi*a/d)+.05*np.sin(2*np.pi*23*a));p=2*np.pi*np.cumsum(f)/sr;y=sum(np.sin(k*p+k)/k**.7 for k in range(1,16))*(1+.6*np.sin(2*np.pi*31*a))+filt(nz(len(a)),lo=200,hi=1400)*4;put(np.tanh(filt(y,lo=60,hi=1500)*e),t,g)
def whoosh(t,d,g,up=True):
    a=T(d);y=filt(nz(len(a)),lo=300,hi=3000)*np.sin(np.pi*a/d)**2*(a/d if up else 1);put(y,t,g)
def splash(t,g,d=.18):
    a=T(d);put(filt(nz(len(a)),lo=1200,hi=7000)*np.exp(-a*26)+.6*np.sin(2*np.pi*95*a)*np.exp(-a*40),t,g,r.uniform(-.2,.2))
def bong(t,g,f=300,d=1.6):
    a=T(d);put(sum(np.sin(2*np.pi*f*m*a)*np.exp(-a*(2+m))/m**.5 for m in(1,2.76,5.4,8.9)),t,g)
def blip(t,f0,f1,d,g,pan=0):
    a=T(d);put(np.sin(2*np.pi*(f0*a+(f1-f0)*a*a/d/2))*np.sin(np.pi*a/d),t,g,pan)
rain=filt(nz(N),lo=700,hi=8000);rain/=rain.std();a=T(16);env=.028*(1-.7*np.clip((a-12.8)/2,0,1));fx[:,0]+=rain*env;fx[:,1]+=np.roll(rain,997)*env
for n in range(1,23):splash(n/5.1,.17)
for x in(.35,1.9,3.1,4.75,6.05,7.85,8.7,10.35,12):thunder(x+.05,.3)
for x,g in((.95,.5),(1.2,.35),(1.75,.42),(2.75,.45),(3.3,.33),(3.75,.48),(4.2,.35),(4.75,.45),(5.5,.35),(9.6,.35)):boom(x,g,1.3,r.uniform(-.5,.5))
for k in range(9):boom(1.5+k*.435,.16,.5)
roar(.95,1.5,.36);roar(5.5,1.45,.5,54);roar(9.2,1.5,.42,70)
splash(4.6,.4,.5);blip(4.5,900,250,.45,.13);whoosh(4.55,.8,.25,False)
a=T(1.8);put(sum(np.sin(2*np.pi*f*a) for f in(220,330,440,660))*np.minimum(a/1.4,1)**2*(1+.3*np.sin(2*np.pi*9*a)),6.15,.13)
a=T(.9);put(np.sin(2*np.pi*(1500*a-650*a*a))*(a/.9)**1.5,7.0,.16);whoosh(7.2,.72,.4);boom(7.9,.95,2.2);bong(7.92,.3,210)
blip(8.85,1400,2200,.25,.12);bong(8.85,.1,1300,.7);whoosh(9.9,.6,.4,False);whoosh(11.15,.47,.55)
bong(11.6,.5,240,2.2);boom(11.62,1.0,3);boom(11.75,.55,1.5,-.4);boom(11.85,.55,1.5,.4)
for i in range(46):t=12.2+r.random()*2.8;blip(t,r.uniform(280,650),r.uniform(90,200),.08,r.uniform(.03,.1),r.uniform(-.7,.7))
blip(12.6,150,420,.3,.22);splash(13.1,.35,.35);boom(13.1,.25,.5)
# original percussion score: driving toms and low pulse in D minor
def drum(t,f,g):
    a=T(.4);put(np.sin(2*np.pi*(f*a+f*.5*(1-np.exp(-a*30))/30))*np.exp(-a*10)+.12*nz(len(a))*np.exp(-a*60),t,g,0,mu)
def bass(t,m,d,g):
    a=T(d);f=440*2**((m-69)/12);put(np.tanh(1.8*sum(np.sin(2*np.pi*f*k*a)/k for k in(1,2,3,4,5)))*np.exp(-a*5),t,g,0,mu)
def horn(t,m,d,g):
    a=T(d);f=440*2**((m-69)/12);y=sum(np.sin(2*np.pi*f*k*a*(1+q))/k**1.2 for k in range(1,9) for q in(-.003,.003));put(y*np.minimum(a/.03,1)*np.minimum((d-a)/.08,1)*np.exp(-a*1.2),t,g,0,mu)
s=.15;i=0;t=0
while t<5.4:
    if i%8 in(0,3,6):drum(t,70,.34)
    if i%8 in(2,5,7):drum(t,130,.17)
    if i%2==0:bass(t,38+[0,0,1,0,3,1,0,-2][(i//2)%8],.28,.17)
    i+=1;t+=s
for k in range(4):drum(5.8+k*.5,60,.3)
for x,ms in((7.95,(50,57,62)),(8.45,(50,58,62)),(8.85,(53,60,65,69))):
    for m in ms:horn(x,m,.42 if x<8.8 else .9,.09)
t=9.75;i=0
while t<11.5:
    drum(t,75+i*5,.2+i*.012);bass(t,38+i,.2,.15);i+=1;t+=.15
for k,(x,ms) in enumerate(((12.7,(50,62,66)),(13.1,(55,62,67)),(13.5,(57,64,69)),(13.9,(62,66,69,74)))):
    for m in ms:horn(x,m,.36 if k<3 else 1.7,.08)
    drum(x,75,.28)
for x in(14.3,14.5,14.7,15.1):drum(x,120,.15)
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32)
vo=np.zeros(N)
for n,t in((1,1.35),(4,5.0),(5,8.15),(6,12.3)):
    p=f'voice/l{n}.mp3'
    if not os.path.exists(p):print('no narration file',p);continue
    y=load(p);q=np.where(abs(y)>.01)[0];y=y[q[0]:q[-1]+1];print(n,t,round(t+len(y)/sr,2));i=int(t*sr);y=y[:N-i];vo[i:i+len(y)]+=y/np.sqrt((y**2).mean())*.17
e=np.convolve(abs(vo),np.ones(9600)/9600,'same');du=1/(1+np.clip(e/.05,0,1)*1.25)
mix=(np.tanh(fx*.8)*.62+mu*.62)*du[:,None]+vo[:,None];mix=np.tanh(mix*1.05)*.93;mix[-7200:]*=np.linspace(1,0,7200)[:,None]
b=fx*du[:,None]*.5
for t in(1.5,5.5,8.5,12.8):i=int(t*sr);j=i+sr*2;print(t,'voice/bed dB',round(20*np.log10(np.sqrt((vo[i:j]**2).mean())/np.sqrt((((np.tanh(fx*.8)*.62+mu*.62)*du[:,None])[i:j]**2).mean())),1))
w=wave.open('snd.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((mix*32767).astype('<i2').tobytes())
