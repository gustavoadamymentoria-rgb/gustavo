import numpy as np,wave,subprocess
B='/tmp/claude-0/s/768570697043/scratchpad/vid/';SR=48000;DUR=49.0;N=int(SR*DUR);rng=np.random.default_rng(3)
raw=subprocess.run(['ffmpeg','-loglevel','error','-t','47.62','-i',B+'voz.mp3','-af','afade=t=out:st=47.5:d=0.12,highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
v=np.zeros(N);a=np.frombuffer(raw,'f4');v[:len(a)]=a[:N];v*=.9/np.abs(v).max()
fx=np.zeros((N,2));mu=np.zeros((N,2))
def put(b,t,s,g=1,p=0):
    i=int(t*SR);s=s[:max(0,N-i)];b[i:i+len(s),0]+=s*g*min(1,1-p);b[i:i+len(s),1]+=s*g*min(1,1+p)
T=lambda d:np.arange(int(d*SR))/SR
def lp(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(f/fc)**4),len(x))
def bp(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X[(f<lo)|(f>hi)]=0;return np.fft.irfft(X,len(x))
def whoosh(d=.5,lo=300,hi=5000):
    t=T(d);return bp(rng.normal(size=len(t)),lo,hi)*np.sin(np.pi*t/d)**3
def paper():
    t=T(.42);n=bp(rng.normal(size=len(t)),1200,9000);return n*np.exp(-t*9)*(.5+.5*np.abs(lp(rng.normal(size=len(t)),60))/.02).clip(0,2)
def tap():t=T(.09);return np.sin(2*np.pi*(900*t-2500*t*t))*np.exp(-t*60)+.3*bp(rng.normal(size=len(t)),2000,8000)*np.exp(-t*160)
def ding(f,d=.6):t=T(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*8)
def thud():t=T(.2);return np.sin(2*np.pi*(150*t-180*t*t))*np.exp(-t*26)+.25*bp(rng.normal(size=len(t)),400,2500)*np.exp(-t*70)
def tick():t=T(.03);return bp(rng.normal(size=len(t)),2500,9000)*np.exp(-t*190)
def ring():
    t=T(.62);s=(np.sin(2*np.pi*880*t)+np.sin(2*np.pi*1108*t))*(np.sin(2*np.pi*20*t)>0);return lp(s,5000)*np.minimum(1,np.minimum(t/.01,(.62-t)/.03))
for i in range(0,224,4):c,r=i%32,i//32;put(fx,2.42+c*.018+r*.07,tick(),.20,(c-16)/24)
put(fx,3.7,whoosh(.5),.3);put(fx,4.12,paper(),.55);put(fx,6.3,paper(),.4)
for t in(8.75,9.3,9.8):put(fx,t,bp(rng.normal(size=int(.3*SR)),1500,5000)*np.hanning(int(.3*SR)),.16)
for t in(12.1,12.35,13.1,13.3,13.45):put(fx,t,ding(330,.25),.16)
for t in(14.3,15.4,16.5):put(fx,t,ring()[:int(.5*SR)] if t>16 else ring(),.075)
put(fx,18.7,whoosh(.8,200,7000),.5);put(fx,19.35,ding(784,1.2),.16);put(fx,19.37,ding(1175,1.2),.10)
put(fx,20.0,whoosh(.6),.35)
for t in(25.2,25.7,26.1,26.5,26.85):put(fx,t,thud(),.42)
for t in(28.28,31.5,37.03,46.48):put(fx,t,tap(),.5)
for i,t in enumerate((34.75,35,35.25,35.5)):put(fx,t,ding([660,740,830,988][i],.3),.15)
put(fx,37.6,whoosh(.4),.28);put(fx,38.0,ding(1047,.7),.14)
put(fx,39.62,paper(),.45);put(fx,40.8,whoosh(.7),.38)
for t in(41.0,41.45,41.9,42.35,42.8,43.2):put(fx,t,thud(),.36)
for i in range(6):put(fx,45.5+i*.1,tick(),.4)
put(fx,46.95,ding(784,1.4),.14);put(fx,47.05,ding(988,1.4),.12)
# trilha: 104 bpm, entra so na virada
bt=60/104;t0=19.3-4*bt*1  # primeiro tempo forte cai na revelacao do 3D
CH=[[220,277.18,329.63,415.3],[184.99,220,277.18,329.63],[146.83,220,277.18,369.99],[164.81,246.94,329.63,369.99]]
def pad(fs,d):
    t=T(d);s=sum(np.sin(2*np.pi*f*t+k)+.4*np.sin(2*np.pi*f*1.004*t)+.18*np.sin(4*np.pi*f*t) for k,f in enumerate(fs));return s*np.minimum(1,np.minimum(t/.35,(d-t)/.5)).clip(0)
def pluck(f):t=T(.5);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*16))*np.exp(-t*7.5)*np.minimum(1,t/.004)
def kick():t=T(.26);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*32))/3.2))*np.exp(-t*13)
def hat():t=T(.05);return bp(rng.normal(size=len(t)),7000,15000)*np.exp(-t*95)
def clap():t=T(.16);return bp(rng.normal(size=len(t)),900,5000)*np.exp(-t*26)
R=19.3
put(mu,R-2.0,pad(CH[3],2.4),.035)
b=0
while R+b*4*bt<48:
    t=R+b*4*bt;c=CH[b%4];put(mu,t,pad(c,4*bt+.4),.045);bass=c[0]/2
    for q in(0,1.5,2.5):
        x=T(.42);put(mu,t+q*bt,(np.sin(2*np.pi*bass*x)+.25*np.sin(4*np.pi*bass*x))*np.exp(-x*5)*np.minimum(1,x/.006),.2)
    for q in range(8):
        put(mu,t+q*bt/2,pluck(c[[0,2,3,1,2,3,1,2][q]]*2),.085,[-.4,.3,-.2,.4][q%4]);put(mu,t+q*bt/2,hat(),.05 if q%2 else .025,.2)
    for q in range(4):
        if t+q*bt<47:put(mu,t+q*bt,kick(),.34)
    for q in(1,3):put(mu,t+q*bt,clap(),.075)
    b+=1
e=np.ones(N);x=np.arange(N)/SR;e*=np.clip((49-x)/1.6,0,1);mu*=e[:,None]
env=lp(np.abs(v),6);env=np.clip(env/np.percentile(env,90),0,1);duck=1-.45*env
mix=np.stack([v,v],1)+fx*.5+mu*.52*duck[:,None]
rms=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);i,j=int(21*SR),int(46*SR);print('voz',rms(v[i:j]),'trilha',rms((mu*.52*duck[:,None])[i:j]))
mix/=max(1,np.abs(mix).max()/.95);w=wave.open(B+'mix.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes())
