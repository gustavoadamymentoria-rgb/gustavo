import numpy as np,wave,subprocess
B='/tmp/claude-0/s/768570697043/scratchpad/vid/';SR=48000;DUR=30.5;N=int(SR*DUR);rng=np.random.default_rng(3)
raw=subprocess.run(['ffmpeg','-loglevel','error','-i',B+'e/voz.mp3','-af','afade=t=out:st=28.6:d=0.14,highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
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
def boom():t=T(.7);return np.sin(2*np.pi*(44*t+14*(1-np.exp(-t*18))/2))*np.exp(-t*5.5)+.35*bp(rng.normal(size=len(t)),200,2500)*np.exp(-t*30)
def err():t=T(.42);return lp(np.sign(np.sin(2*np.pi*(150-60*t)*t)),1400)*np.exp(-t*6)
def riser(d):t=T(d);return bp(rng.normal(size=len(t)),500,7000)*(t/d)**3
put(fx,.0,whoosh(.36,150,2500),.4);put(fx,.34,boom(),.95);put(fx,.35,thud(),.9);put(fx,.50,thud(),.35)
put(fx,1.2,whoosh(.45,300,3000),.22);put(fx,2.6,boom(),.55);put(fx,2.62,err(),.14)
put(fx,3.38,whoosh(.35),.4)
def tabua(f):t=T(.16);return np.sin(2*np.pi*f*t*(1-.6*t))*np.exp(-t*34)+.5*bp(rng.normal(size=len(t)),500,3200)*np.exp(-t*55)
def metal(f):t=T(.12);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.51*t)+.4*np.sin(2*np.pi*f*2.27*t))*np.exp(-t*48)+.3*bp(rng.normal(size=len(t)),4000,14000)*np.exp(-t*140)
for n in range(61):
    if n%2==0:put(fx,3.28+n*.0195+.32,tabua(rng.uniform(170,330)),.24,rng.uniform(-.7,.7))
for n in range(80):put(fx,5.3+n*.75/80+rng.uniform(0,.05),metal(rng.uniform(3200,5600)),.075,rng.uniform(-.8,.8))
for n in range(224):
    if n%2==0:put(fx,7.0+n*1.3/224+rng.uniform(0,.05),metal(rng.uniform(4800,8200)),.05,rng.uniform(-.8,.8))
put(fx,8.98,whoosh(.7,200,2500),.3);put(fx,9.55,paper(),.6)
put(fx,10.2,riser(1.08),.28)
rt=T(.62);rasgo=bp(rng.normal(size=len(rt)),900,9000)*(.35+.65*(np.sin(2*np.pi*(38*rt+30*rt*rt))>0))*np.minimum(1,rt/.02)*np.exp(-rt*2.6);put(fx,11.26,rasgo,.85)
put(fx,11.3,boom(),.55);put(fx,11.84,ding(784,1.2),.16);put(fx,11.9,ding(1175,1.0),.12)
for t in(12.72,12.95):put(fx,t,thud(),.45)
put(fx,13.7,thud(),.5);put(fx,14.1,ding(988,.4),.13)
put(fx,14.92,whoosh(.35),.25);put(fx,15.14,whoosh(.8,200,2500),.28);put(fx,16.02,whoosh(.65,300,3000)[::-1],.4)
put(fx,16.78,whoosh(.25,600,8000),.35)
for t in np.arange(17.1,18.6,.09):put(fx,t,bp(rng.normal(size=1800),1800,6000)*np.hanning(1800),.13)
put(fx,18.65,ding(1175,.4),.12);put(fx,18.95,whoosh(.35),.3);put(fx,19.88,whoosh(.5,300,5000)[::-1],.3);put(fx,19.95,ding(659,.7),.15);put(fx,20.03,ding(988,.8),.13)
for t in(21.0,21.3,21.62,21.92,22.22,22.52,22.85,23.15,23.45,23.68):put(fx,t,thud(),.36)
put(fx,23.86,ding(784,1.2),.13);put(fx,23.96,ding(1175,1.2),.11);put(fx,24.7,whoosh(.35),.2)
for i in range(6):put(fx,27.1+i*.087,tick(),.4)
put(fx,27.95,tap(),.5);put(fx,28.32,whoosh(.45),.35);put(fx,28.6,ding(784,1.4),.14);put(fx,28.7,ding(988,1.4),.12)
# trilha: 104 bpm, entra so na virada
bt=60/104;t0=19.3-4*bt*1  # primeiro tempo forte cai na revelacao do 3D
CH=[[220,277.18,329.63,415.3],[184.99,220,277.18,329.63],[146.83,220,277.18,369.99],[164.81,246.94,329.63,369.99]]
def pad(fs,d):
    t=T(d);s=sum(np.sin(2*np.pi*f*t+k)+.4*np.sin(2*np.pi*f*1.004*t)+.18*np.sin(4*np.pi*f*t) for k,f in enumerate(fs));return s*np.minimum(1,np.minimum(t/.35,(d-t)/.5)).clip(0)
def pluck(f):t=T(.5);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*16))*np.exp(-t*7.5)*np.minimum(1,t/.004)
def kick():t=T(.26);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*32))/3.2))*np.exp(-t*13)
def hat():t=T(.05);return bp(rng.normal(size=len(t)),7000,15000)*np.exp(-t*95)
def clap():t=T(.16);return bp(rng.normal(size=len(t)),900,5000)*np.exp(-t*26)
R=11.28
put(mu,R-2.0,pad(CH[3],2.4),.035)
b=0
while R+b*4*bt<29.6:
    t=R+b*4*bt;c=CH[b%4];put(mu,t,pad(c,4*bt+.4),.045);bass=c[0]/2
    for q in(0,1.5,2.5):
        x=T(.42);put(mu,t+q*bt,(np.sin(2*np.pi*bass*x)+.25*np.sin(4*np.pi*bass*x))*np.exp(-x*5)*np.minimum(1,x/.006),.2)
    for q in range(8):
        put(mu,t+q*bt/2,pluck(c[[0,2,3,1,2,3,1,2][q]]*2),.085,[-.4,.3,-.2,.4][q%4]);put(mu,t+q*bt/2,hat(),.05 if q%2 else .025,.2)
    for q in range(4):
        if t+q*bt<28.6:put(mu,t+q*bt,kick(),.34)
    for q in(1,3):put(mu,t+q*bt,clap(),.075)
    b+=1
e=np.ones(N);x=np.arange(N)/SR;e*=np.clip((30.5-x)/1.6,0,1);mu*=e[:,None]
env=lp(np.abs(v),6);env=np.clip(env/np.percentile(env,90),0,1);duck=1-.45*env
mix=np.stack([v,v],1)+fx*.5+mu*.52*duck[:,None]
rms=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);i,j=int(12*SR),int(28*SR);print('voz',rms(v[i:j]),'trilha',rms((mu*.52*duck[:,None])[i:j]))
mix/=max(1,np.abs(mix).max()/.95);w=wave.open(B+'e/mix.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes())
