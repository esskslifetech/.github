"""Merge overlapping time spans for listening, ignoring frequency."""
import csv
from collections import defaultdict
data = defaultdict(list)
with open("receiver-results.csv") as f:
    for row in list(csv.reader(f))[1:]:
        s, a, b, k = map(float, row)
        assert s <= a <= b <= s+6
        data[int(s)].append((a, b, k))

def merge(events):
    spans = []
    for a, b, _ in sorted(events):
        if spans and a <= spans[-1][1]:
            spans[-1][1] = max(b, spans[-1][1])
        else:
            spans.append([a,b])
    return spans

with open("listening.csv", "x", newline="") as f:
    w = csv.writer(f)
    w.writerow(["excerpt_start_s","minimum_ms","start_s","end_s"])
    for cutoff in (0,200):
        total = 0
        count = 0
        for s, events in data.items():
            spans = merge([e for e in events if not cutoff or e[2]])
            w.writerows([[s,cutoff,a,b] for a,b in spans])
            duration = sum(b-a for a,b in spans)
            print(cutoff,s,len(spans),round(duration,4))
            total += duration
            count += len(spans)
        print("Total",count,total)
