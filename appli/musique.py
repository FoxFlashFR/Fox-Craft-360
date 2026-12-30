# Musique d'ambiance originale de Fox Craft 360 : piano doux, nappes, clochettes. Boucle parfaite.
import numpy as np, wave
R=44100; T=60/66; rng=np.random.default_rng(7)      # 66 battements par minute
N=lambda n:440*2**((n-69)/12)
mes=32; L=int(mes*4*T*R); g=np.zeros(L); d=np.zeros(L)
def pose(x,t,vol,pan):
    i=int(t*R)%L; n=len(x); idx=(i+np.arange(n))%L
    np.add.at(g,idx,x*vol*np.cos((pan+1)*np.pi/4)); np.add.at(d,idx,x*vol*np.sin((pan+1)*np.pi/4))
def piano(n,dur,dure=1.0):
    f=N(n); t=np.arange(int(dur*R))/R; x=np.zeros_like(t)
    for k,a in enumerate([1,.42,.2,.09,.05,.025],1):
        if f*k<9000: x+=a*np.sin(2*np.pi*f*k*(1+.00022*k*k)*t+k*.7)*np.exp(-t*(1.1+.75*k)*(f/330)**.45/dure)
    m=np.exp(-t*70)*rng.normal(0,.05,len(t)); a=np.minimum(1,t/.006); r=np.minimum(1,(dur-t)/.25)
    return (x+m)*a*np.clip(r,0,1)
def nappe(n,dur):
    f=N(n); t=np.arange(int(dur*R))/R; x=sum(np.sin(2*np.pi*f*(1+e)*t+p)+.28*np.sin(4*np.pi*f*(1+e)*t+p) for e,p in((-.0016,0),(.0013,1.3),(.0002,2.1)))
    return x*np.sin(np.pi*np.minimum(t/dur,1))**.8
def cloche(n,dur=2.6):
    f=N(n); t=np.arange(int(dur*R))/R
    return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*5)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*9))*np.exp(-t*2.1)*np.minimum(1,t/.004)
# accords : re majeur, avec des couleurs (9e, 7e majeures)
acc=[[50,57,61,66],[47,54,57,62],[43,50,54,59],[45,52,57,59],[50,57,64,66],[42,54,57,61],[43,55,59,66],[45,55,59,64]]
suite=[0,1,2,3, 4,5,6,7, 0,1,2,3, 6,5,1,7,  2,3,1,5, 2,3,0,0, 6,5,1,7, 2,3,4,4]
mel={0:[(0,74),(1.5,73),(2,69)],1:[(1,66),(2.5,69)],2:[(0,71),(1.5,69),(3,66)],3:[(.5,64),(2,69)],4:[(0,78),(1.5,76),(2.5,74)],5:[(0,73),(2,69)],6:[(.5,71),(1.5,74),(3,76)],7:[(1,73),(2.5,69)],
 9:[(2,74)],11:[(0,76),(2,73)],12:[(0,74),(1,78),(2.5,79)],13:[(0,78),(2,73)],14:[(.5,74),(2,71)],15:[(0,69),(2,67)],
 16:[(0,66),(1,71),(2,74),(3,73)],17:[(0,69),(1.5,64)],18:[(0,66),(1,69),(2,74)],19:[(0,73),(2,69)],20:[(0,71),(1,74),(2,79),(3,78)],21:[(0,76),(2,73)],22:[(0,74)],24:[(.5,79),(2,78)],25:[(0,76),(1.5,73)],26:[(0,74),(2,69)],27:[(1,67),(2.5,64)],28:[(0,66),(2,71)],29:[(0,69),(2,73)],30:[(0,74)]}
for m,a in enumerate(suite):
    t0=m*4*T; c=acc[a]
    for i,n in enumerate(c): pose(nappe(n+(12 if i==0 else 0),5.2*T),t0-.5*T,.026,(-.5,.45,-.2,.3)[i])
    pose(piano(c[0]-(12 if c[0]>45 else 0),4.5*T,1.6),t0,.17,-.1)
    motif=[1,2,3,2] if m%4!=3 else [1,3]
    for i,k in enumerate(motif): pose(piano(c[k],3*T),t0+(.5+i)*T+rng.normal(0,.008),.075+.02*rng.random(),-.25+.15*i)
    for b,n in mel.get(m,[]): pose(piano(n,3.6*T,1.3),t0+b*T+rng.normal(0,.01),.15+.03*rng.random(),.18)
    if m%4==1: pose(cloche(c[2]+24),t0+2.5*T,.03,.6)
    if m%8==6: pose(cloche(c[3]+24),t0+1.5*T,.028,-.6); pose(cloche(c[1]+24),t0+2*T,.022,.5)
# reverberation circulaire (garde la boucle parfaite)
def reverb(x,s):
    r=np.random.default_rng(s); n=int(3.2*R); h=r.normal(0,1,n)*np.exp(-np.arange(n)/R*2.1); h=np.convolve(h,np.ones(9)/9,'same'); H=np.zeros(L); H[:n]=h/np.sqrt((h**2).sum())
    return np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(H),L)
G=g+.34*reverb(g,1); D=d+.34*reverb(d,2); p=max(abs(G).max(),abs(D).max()); o=np.stack([G,D],1)/p*.72
w=wave.open('/tmp/theme.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close(); print(L/R,'s')
