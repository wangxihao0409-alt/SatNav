"""Budgeted, midpoint-only retrieval from an independent 1 Hz onboard log."""
from course.orbit import certify
from course.experiment import cases, original
from collections import Counter


def recover(samples, anchors, success, read, budget=13):
    samples = list(samples)
    asked = []
    while True:
        result, _, gaps = certify(samples, anchors, success)
        if result != "REVIEW" or len(asked) >= budget:
            return result, asked
        # Only bisect flagged time gaps, never the virtual closing segment.
        candidates = [(samples[i+1][0]-samples[i][0],i)
                      for i in gaps if i+1<len(samples) and samples[i+1][0]-samples[i][0]>1]
        if not candidates:
            return result, asked
        dt,i = max(candidates)
        t = samples[i][0]+dt//2
        asked.append(t)
        point = read(t)
        if point is None or point[0]!=t:
            return "REVIEW", asked
        samples.insert(i+1, point)


if __name__=="__main__":
    counts = Counter()
    for r in range(35,56):
        data = dict(cases(r))
        gap = data["gap"]
        state, times = recover(gap,[(-14,0),(14,0)],original(gap),data["full"].__getitem__)
        counts[state,len(times)] += 1
        print(r,state,times)
    print(counts)
    print("requests",sum(n*k for (_,n),k in counts.items()),"vs",21*13)
