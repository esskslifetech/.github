"""Usage: python receiver_test.py path/to/ufsamples.mp3 in a fresh directory."""
import csv
import hashlib
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import soundfile as sf
from jpe.pattern.analyzer import PatternAnalyzer

source = Path(sys.argv[1])
expected = "a23e58a54ef14526c85a5b0ba05d88106a2bfe4a95d436bb5bfe8f967612f38f"
if hashlib.sha256(source.read_bytes()).hexdigest() != expected:
    raise ValueError("Expected the University of Florida sample sequence from Radio JOVE")
rows = []
with TemporaryDirectory() as tmp, sf.SoundFile(source) as audio:
    sr = audio.samplerate
    path = Path(tmp) / "excerpt.wav"
    for start in range(0, 421, 60):
        audio.seek(start * sr)
        mono = audio.read(6 * sr, always_2d=True).mean(axis=1)
        if len(mono) != 6 * sr:
            raise ValueError("Short excerpt")
        sf.write(path, mono, sr, subtype="FLOAT")
        events = PatternAnalyzer().analyze_file(str(path))
        kept = 0
        for p in events:
            keep = int(p.time_end - p.time_start >= .2)
            kept += keep
            rows.append([start, round(start+p.time_start, 6), round(start+p.time_end, 6), keep])
        print(start, len(events), kept)
with open("receiver-results.csv", "x", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["excerpt_start_s", "candidate_start_s", "candidate_end_s", "kept_200ms"])
    writer.writerows(rows)
print("Total", len(rows), sum(row[-1] for row in rows))
