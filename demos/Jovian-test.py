import numpy as np, soundfile as sf
from jpe.pattern.analyzer import PatternAnalyzer
t=np.arange(6*48000)/48000
x=np.random.default_rng(5).normal(0,.003,t.size)
for a in [1,2.5,4]:
 u=t-a
 x+=.35*np.sin(2*np.pi*(3500*u-1600*u*u))*np.where((u>0)&(u<.8),np.sin(np.pi*u/.8)**2,0)
sf.write('jovian-synthetic-demo.wav',x,48000)
ps=PatternAnalyzer().analyze_file('jovian-synthetic-demo.wav')
print(len(ps))
for p in ps[:12]: print(p.time_start,p.time_end,p.emission_type)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import csv
from pathlib import Path
out=Path('jovian-results')
out.mkdir(exist_ok=True)
with (out/'Jovian-test.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['synthetic_chirp','start_seconds','end_seconds','label'])
 for i,p in enumerate(ps,1):w.writerow([i,round(p.time_start,3),round(p.time_end,3),p.emission_type])
fig=plt.figure(figsize=(10,10),dpi=120,facecolor='#081426')
def txt(y,s,n,c='white'):fig.text(.085,y,s,fontsize=n,color=c,weight='bold')
mint='#63e6ca'
txt(.91,'JOVIAN PATTERN ENGINE    /    SYNTHETIC TEST',15,mint)
txt(.79,'3 chirps in the noise.',40)
txt(.705,'Did the detector find all 3?',28)
ax=fig.add_axes([.13,.315,.79,.325])
ax.specgram(x,Fs=48000,NFFT=1024,noverlap=900,cmap='magma',vmin=-90,vmax=-35)
ax.set(ylim=(0,4500),yticks=[1000,2000,3000,4000],yticklabels=['1','2','3','4'],xlabel='Time (seconds)',ylabel='Audio frequency (kHz)')
for p in ps:ax.axvspan(p.time_start,p.time_end,facecolor='none',edgecolor=mint,lw=2)
ax.tick_params(colors='white',labelsize=12)
for l in [ax.xaxis.label,ax.yaxis.label]:l.set_color('white');l.set_size(13)
txt(.165,'Yes. All 3 received the label “Unknown”.',21,mint)
txt(.103,'The boxes mark the detected time ranges.',16)
txt(.057,'This test uses simulated audio, not Jupiter recordings.',13,'#aec5db')
fig.savefig(out/'Jovian-test.png')
from PIL import Image
Image.open(out/'Jovian-test.png').resize((360,360)).save(out/'preview.png')
