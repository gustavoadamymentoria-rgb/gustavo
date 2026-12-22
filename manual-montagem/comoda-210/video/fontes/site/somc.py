import numpy as np,wave,subprocess
B='/tmp/claude-0/s/768570697043/scratchpad/vid/';SR=48000;DUR=128.5;N=int(SR*DUR);rng=np.random.default_rng(3)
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

S={'hero':0,'pdf':6.4,'disp':13.2,'conf':20.6,'lat':32,'volta':43.6,'gav':58,'gira':66,'des':81.6,'full':91,'cont':100,'corpo':106.2,'fim':118.4,'logo':123}
for t in(6.0,20.0,57.9,65.6,106.2,118.0):put(fx,t,whoosh(.7,250,4000),.22)
for t in(6.6,8.3,10.1):put(fx,t,paper(),.4)
put(fx,14.7,whoosh(.6),.2)
for k,l in{'conf':[9.4],'volta':[7,10.2],'gira':[6.3,9.4],'des':[1.9,8],'full':[1.5,4.4],'cont':[2.7]}.items():
    for x in l:put(fx,S[k]+x,tap(),.42)
for i in range(13):put(fx,S['conf']+2.95+i*.33,tick(),.22)
put(fx,S['conf']+9.45,ding(1047,.7),.10)
for k in('lat','volta','des','full'):put(fx,S[k]-.35,whoosh(.4,400,4000),.14)
for x in(1.9,8.0):put(fx,S['des']+x,whoosh(.7,500,7000),.22)
put(fx,S['full']+4.5,ding(784,.8),.09);put(fx,S['full']+4.62,ding(988,.8),.08)
put(fx,S['cont']+2.75,ding(880,.8),.09)
put(fx,123,whoosh(.8,200,6000),.34);put(fx,123.5,ding(784,1.8),.12);put(fx,123.65,ding(988,1.8),.10);put(fx,123.8,ding(1175,1.8),.08)
bt=60/92;CH=[[196,246.94,293.66,369.99],[164.81,246.94,293.66,392],[130.81,196,329.63,392],[146.83,220,293.66,440]]
def pad(fs,d):
    t=T(d);s=sum(np.sin(2*np.pi*f*t+k)+.4*np.sin(2*np.pi*f*1.004*t)+.18*np.sin(4*np.pi*f*t) for k,f in enumerate(fs));return s*np.minimum(1,np.minimum(t/.35,(d-t)/.5)).clip(0)
def pluck(f):t=T(.5);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*16))*np.exp(-t*7.5)*np.minimum(1,t/.004)
def kick():t=T(.26);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*32))/3.2))*np.exp(-t*13)
def hat():t=T(.05);return bp(rng.normal(size=len(t)),7000,15000)*np.exp(-t*95)
def clap():t=T(.16);return bp(rng.normal(size=len(t)),900,5000)*np.exp(-t*26)

b=0;R=.0
while R+b*4*bt<123.5:
    t=R+b*4*bt;c=CH[b%4];lv=0 if t<6 else 1 if t<20 else 2 if t<99 else 1 if t<106 else 2
    put(mu,t,pad(c,4*bt+.5),.05);bass=c[0]/2
    if lv:
        for q in(0,2.5):
            x=T(.6);put(mu,t+q*bt,(np.sin(2*np.pi*bass*x)+.25*np.sin(4*np.pi*bass*x))*np.exp(-x*3.6)*np.minimum(1,x/.008),.17)
    pt=[[0,2,3,1,2,3,1,2],[3,2,1,2,0,2,1,3]][(b//4)%2]
    for q in range(8):
        if lv==0 and q%2:continue
        put(mu,t+q*bt/2,pluck(c[pt[q]]*2),.075,[-.4,.3,-.2,.4][q%4])
        if lv==2:put(mu,t+q*bt/2,hat(),.028 if q%2 else .014,.2)
    if lv==2:
        for q in(0,2):put(mu,t+q*bt,kick(),.24)
        if (b//8)%2:
            for q in(1,3):put(mu,t+q*bt,clap(),.035)
    b+=1
put(mu,123.5,pad(CH[0],4.8),.07)
x=np.arange(N)/SR;mu*=(np.clip(x/1.2,0,1)*np.clip((128.4-x)/2.2,0,1))[:,None]
mix=fx*.6+mu*.8;mix/=np.abs(mix).max()/.9
w=wave.open(B+'c/mix.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes())
