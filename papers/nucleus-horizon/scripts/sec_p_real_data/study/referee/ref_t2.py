import sys, numpy as np, scipy.io as sio
m=sio.loadmat(sys.argv[1]); f=m['freq'].ravel(); d=m['detS']; print(d.shape,f[0],f[-1],(f[1]-f[0])*1e6,'kHz', m['Phase_Shift'].ravel()[[0,-1]])
df=f[1]-f[0]; cols=range(0,d.shape[1],30)
T=np.array([-np.angle(d[1:,c]*np.conj(d[:-1,c]))/(2*np.pi*df) for c in cols])
print('mean ns',T.mean(),'rms',T.std(),'ratio',abs(T.mean())/T.std(),'frac<0',(T<0).mean(),'mean*Df(45.4MHz)',T.mean()*0.0454)
print('|detS| mean, max',np.abs(d[:,::30]).mean(),np.abs(d[:,::30]).max())
# total phase winding per column -> mean delay independent of noise
ph=np.unwrap(np.angle(d[:,0])); print('winding col0 (cycles)',(ph[0]-ph[-1])/(2*np.pi),'=> mean tau ns',(ph[0]-ph[-1])/(2*np.pi)/(f[-1]-f[0]))
P=np.zeros(len(f))
for c in cols: z=d[:,c]; P+=np.abs(np.fft.ifft(z-z.mean()))**2
t=np.fft.fftfreq(len(f),df); pos=(t>0)&(t<80); tp=t[pos]; Pp=P[pos]; i=np.argmax(Pp)
print('t_peak',tp[i]); 
for tt in (5,10,15,20,25,30,40,50,60): j=np.argmin(abs(tp-tt)); print(tt,'ns  P/Ppk=%.2e'%(Pp[max(j-8,0):j+8].mean()/Pp[i]))
j2=np.nonzero(Pp>Pp[i]/1000)[0].max(); g=-np.polyfit(tp[i:j2+1],np.log(Pp[i:j2+1]),1)[0]; print('3-decade rate /ns',g,'Gamma_f MHz',g/2/np.pi*1e3,'kappa',g/2/np.pi/0.0454)
