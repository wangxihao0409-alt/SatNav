"""Ablate sample location, retaining the SatNav extension's other assumptions."""
from collections import Counter
from math import dist
from pathlib import Path
import csv
from course.experiment import cases, original
from course.orbit import certify
from course.recover import recover

ANCHORS = [(-14, 0), (14, 0)]
SPEED, ERROR = 12, 1


def pick(left, right, anchors, method):
    start, end = left[0], right[0]
    # Baran 2004, Fig. 3-3, line 7, converted to seconds. Move from
    # one exact origin to the most ambiguous of several bounded-error anchors.
    offsets = []
    for c in anchors:
        a, b = dist(c,left[1:]), dist(c,right[1:])
        excess = SPEED*(end-start)+2*ERROR-a-b
        if excess >= -1e-9:
            offsets.append((excess,(a-b)/SPEED))
    if not offsets:
        return (start+end)//2
    if method == "baran_discrete":
        shift = max(offsets)[1]
    elif method == "joint":
        # Minimize the largest one-sided residual across all active anchors.
        # The new observation's unknown distance is conservatively bounded by zero.
        active = [c for c in anchors if dist(c,left[1:])+dist(c,right[1:]) <= SPEED*(end-start)+2*ERROR+1e-9]
        shift = (min(dist(c,left[1:]) for c in active)-min(dist(c,right[1:]) for c in active))/SPEED
    else:
        raise ValueError(method)
    return max(start+1,min(end-1,round((start+end+shift)/2)))


def simulate(trace, times, method):
    points = [p for p in trace if p[0] not in times]
    success = original(points)
    if method=="midpoint":
        return recover(points,ANCHORS,success,trace.__getitem__,budget=len(times))
    reads=[]
    while True:
        verdict,_,gaps=certify(points,ANCHORS,success,speed=SPEED,error=ERROR)
        choices=[(points[i+1][0]-points[i][0],i) for i in gaps
                 if i+1<len(points) and points[i+1][0]-points[i][0]>1]
        if verdict!="REVIEW" or not choices:
            return verdict,reads
        _,i=max(choices)
        t=pick(points[i],points[i+1],ANCHORS,method)
        assert t in times and t not in reads
        reads.append(t)
        points.insert(i+1,trace[t])


def run(folder):
    folder=Path(folder)
    folder.mkdir(parents=True,exist_ok=True)
    methods=("midpoint","baran_discrete","joint")
    masks={"original":set(range(4,17)), "early":set(range(1,14)),
           "late":set(range(18,31)), "split":set(range(2,9))|set(range(21,27))}
    totals={}
    with (folder/"traces.csv").open("x",newline="",encoding="utf8") as f:
        w=csv.writer(f)
        w.writerow(["group","case","radius","method","verdict","reads","timestamps"])
        for radius in range(35,56):
            data=dict(cases(radius))
            for label,mask in masks.items():
                for kind in (["full"] if label=="original" else ["full","reverse"]):
                    for method in methods:
                        verdict,reads=simulate(data[kind],mask,method)
                        group="original" if label=="original" else kind
                        stat=totals.setdefault((group,method),Counter())
                        stat[verdict]+=1
                        stat["reads"]+=len(reads)
                        w.writerow([label,kind,radius,method,verdict,len(reads)," ".join(map(str,reads))])
    with (folder/"summary.csv").open("x",newline="",encoding="utf8") as f:
        w=csv.writer(f)
        w.writerow(["group","method","reads","pass","fail","review"])
        for k,s in totals.items():
            w.writerow([*k,s["reads"],s["PASS"],s["FAIL"],s["REVIEW"]])
            print(*k,dict(s))


if __name__=="__main__":
    import sys
    run(sys.argv[1])
