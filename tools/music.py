import numpy as np, wave
SR=44100; BAR=3.2; DUR=12.6
t_total=int(SR*(DUR+1)); out=np.zeros((t_total,2))
def note(f,start,length,vol,kind='keys',pan=0.0):
    n=int(SR*length); t=np.arange(n)/SR
    if kind=='keys':
        w=(np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*6)+0.12*np.sin(2*np.pi*3*f*t)*np.exp(-t*9))
        env=np.exp(-t*2.2)*(1-np.exp(-t*400))
    elif kind=='pad':
        w=sum(np.sin(2*np.pi*f*d*t+ph) for d,ph in [(1,0),(1.003,1),(0.997,2),(2.0,0.5)])/4
        env=np.minimum(1,t/0.8)*np.minimum(1,(length-t)/0.8)
    elif kind=='bass':
        w=np.sin(2*np.pi*f*t)+0.2*np.sin(2*np.pi*2*f*t)
        env=np.exp(-t*1.2)*(1-np.exp(-t*200))
    s=int(SR*start); seg=w*env*vol
    e=min(s+n,t_total); seg=seg[:e-s]
    out[s:e,0]+=seg*(1-pan)/2*2*0.5+seg*0.5*(1-max(pan,0)); out[s:e,1]+=seg*0.5*(1+min(pan,0))+seg*(1+pan)/2*0.5
def hz(m): return 440*2**((m-69)/12)
# Cmaj7, G/B, Am7, Fmaj7  (MIDI)
chords=[[60,64,67,71],[59,62,67,74],[57,60,64,67],[53,57,60,64]]
bass=[36,35,33,29]
for b,(ch,bs) in enumerate(zip(chords,bass)):
    st=b*BAR
    note(hz(bs),st,BAR,0.22,'bass')
    for m in ch: note(hz(m),st,BAR,0.035,'pad')
    arp=[ch[0],ch[1],ch[2],ch[3]+12 if b%2 else ch[3],ch[2],ch[1],ch[3],ch[2]]
    for i,m in enumerate(arp):
        note(hz(m+12),st+i*BAR/8,1.4,0.075+(0.03 if i==0 else 0),'keys',pan=(-.3 if i%2 else .3))
# final chime
note(hz(84),12.0,1.4,0.06,'keys'); note(hz(79),12.0,1.4,0.05,'keys')
# soft shaker on off-beats (filtered noise)
rng=np.random.default_rng(1)
for k in range(int(DUR/(BAR/8))):
    if k%2==1:
        s=int(SR*k*BAR/8); n=int(SR*0.06); nz=rng.standard_normal(n); nz=np.diff(nz,prepend=0)*np.exp(-np.arange(n)/SR*60)*0.02
        out[s:s+n,0]+=nz; out[s:s+n,1]+=nz
# simple reverb
ir_n=int(SR*1.6); ir=rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/SR*3.5); ir/=np.abs(ir).sum()/6
for c in range(2):
    wet=np.convolve(out[:,c],ir)[:t_total]; out[:,c]=out[:,c]*0.8+wet*0.35
# gentle lowpass
from numpy.fft import rfft,irfft
for c in range(2):
    F=rfft(out[:,c]); fr=np.fft.rfftfreq(t_total,1/SR); F*=1/np.sqrt(1+(fr/6000)**4); out[:,c]=irfft(F,t_total)
out=out[:int(SR*DUR)]
fade=int(SR*1.2); out[-fade:]*=np.linspace(1,0,fade)[:,None]; out[:int(SR*0.05)]*=np.linspace(0,1,int(SR*0.05))[:,None]
out/=np.abs(out).max()/0.7
with wave.open('music.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok')
