# acorde final do cartão, com os mesmos instrumentos do filme
import numpy as np, soundfile as sf
from earshot import sounds as S
SR=48000; out=np.zeros((SR*3,2))
def n(t,i,p,g):
    y,_=S.render('note/'+i,seed=0,pitch=p); y=y if y.ndim==2 else np.stack([y,y],1); a=int(t*SR); y=y[:len(out)-a]; out[a:a+len(y)]+=y*10**(g/20)
for j,p in enumerate(['C5','E5','G5']): n(.12+j*.1,'marimba',p,-10)
n(.6,'upright_bass','C2',-8)
for j,p in enumerate(['C4','E4','G4','C5']): n(.6+j*.03,'nylon_guitar',p,-13)
n(1.05,'vibraphone','C6',-16)
out*=.42/np.abs(out).max(); out[-SR:]*=np.linspace(1,0,SR)[:,None]; sf.write('tmp/card.wav',out,SR)
