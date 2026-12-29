"""Run in an empty folder with JPE's python folder on PYTHONPATH."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import numpy as np
import soundfile as sf
from jpe.pattern.analyzer import PatternAnalyzer

sr = 48000
t = np.arange(6*sr)/sr
starts = [1, 2.5, 4]
signal = np.zeros_like(t)
for start in starts:
    u = t-start
    signal += .35*np.sin(2*np.pi*(3500*u-1600*u*u))*np.where((u>0)&(u<.8),np.sin(np.pi*u/.8)**2,0)
rows = []
with TemporaryDirectory() as tmp:
    path = str(Path(tmp)/'input.wav')
    for sigma in [.03, .1, .3]:
        for seed in range(100,110):
            noise = np.random.default_rng(seed).normal(0,sigma,t.size)
            for kind,x in [('tones',noise+signal),('control',noise)]:
                sf.write(path,x,sr,subtype='FLOAT')
                patterns = PatternAnalyzer().analyze_file(path)
                for minimum in [0, .2]:
                    kept = [p for p in patterns if p.time_end-p.time_start >= minimum]
                    hits = set()
                    for p in kept:
                        mid = (p.time_start+p.time_end)/2
                        if kind == 'tones':
                            hits.update(a for a in starts if a <= mid < a+.8)
                    rows.append([sigma,seed,kind,minimum,len(kept),len(hits),len(kept)-len(hits)])
        for minimum in [0,.2]:
            for kind in ['tones','control']:
                print(sigma, minimum, kind, np.sum([r[4:] for r in rows if r[0]==sigma and r[2]==kind and r[3]==minimum],axis=0))
with open('duration-results.csv','x',newline='') as f:
    w=csv.writer(f)
    w.writerow(['noise_std','seed','input','minimum_seconds','detections','windows_hit','unmatched'])
    w.writerows(rows)
