"""Optional Full-loop evaluator. XY metres, seconds, CCW positive."""
from math import atan2, dist, isfinite, tau


def certify(samples, anchors, success, direction=1, speed=12., error=1.):
    """Each sample is (time, x, y). Anchors are required interior points.
    Return a verdict, signed turns and intervals needing denser telemetry.
    No assumption about flight between samples other than the speed bound.
    """
    if not success:
        return "FAIL", [], []
    if (len(samples)<3 or not anchors or direction not in (-1,1)
            or not isfinite(speed) or not isfinite(error) or speed<=0 or error<0
            or any(len(s)!=3 or not all(map(isfinite,s)) for s in samples)
            or any(len(a)!=2 or not all(map(isfinite,a)) for a in anchors)):
        raise ValueError("Invalid orbit data or bounds")
    gaps = set()
    turns = []
    for x,y in anchors:
        angle = 0.
        for i,(a,b) in enumerate(zip(samples, samples[1:]+samples[:1])):
            u,v = a[1:],b[1:]
            if i == len(samples)-1:
                # Virtual closing chord only. Its error tube has radius error.
                limit = dist(u,v)+2*error
            else:
                dt = b[0]-a[0]
                if dt<=0:
                    raise ValueError("Timestamps must increase")
                limit = speed*dt+2*error
                if dist(u,v)>limit+1e-9:
                    gaps.add(i)
            # All feasible arcs lie in a convex ellipse. If the anchor
            # is outside, replacing the arc by its chord preserves winding.
            if dist(u,(x,y))+dist(v,(x,y)) <= limit+1e-9:
                gaps.add(i)
            ax,ay = u[0]-x,u[1]-y
            bx,by = v[0]-x,v[1]-y
            angle += atan2(ax*by-ay*bx, ax*bx+ay*by)
        turns.append(round(angle/tau))
    if gaps:
        return "REVIEW",turns,sorted(gaps)
    return ("PASS" if all(w==direction for w in turns) else "FAIL"),turns,[]
