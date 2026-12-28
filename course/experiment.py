"""Replay controlled XY traces through SatNav's actual Success measure."""
import json
from math import dist, cos, sin, tau
from types import SimpleNamespace as Obj
from pathlib import Path
import numpy as np
from satnav.task.measures import Success
from course.orbit import certify


def original(points, stop=True):
    start = points[0][1:]
    ep = Obj(start_position=start,goals=[Obj(position=start)])
    sim = Obj(geodesic_distance=dist)
    sim.get_agent_state = lambda: Obj(position=sim.xy)
    m = Success(success_distance=10.)
    m.set_distance_to_goal_measure(Obj(get_metric=lambda:dist(start,sim.xy)))
    m.reset(ep,sim)
    for _,x,y in points:
        sim.xy = np.array([x,y])
        m.update(sim,"MOVE_FORWARD")
    if stop:
        m.update(sim,"STOP")
    return int(m.get_metric())


def cases(radius):
    def ring(r,sign=1,offset=0):
        return [(i,offset+r*cos(sign*tau*i/36),r*sin(sign*tau*i/36)) for i in range(37)]
    full = ring(radius)
    yield "full",full
    yield "return",full[:10]+[(i,*full[18-i][1:]) for i in range(10,19)]
    yield "reverse",ring(radius,-1)
    yield "partial",ring(18+(radius-35)/5,offset=12)
    yield "gap",full[:4]+full[17:]


def main():
    results=[]
    for radius in range(35,56):
        anchors = [(-14,0),(14,0)]
        for name,path in cases(radius):
            old=original(path)
            state,turns,gaps=certify(path,anchors,old)
            results.append(dict(radius=radius,case=name,original=old,
                center=certify(path,[(0,0)],old)[0],chords=all(w==1 for w in turns),
                verdict=state,turns=turns,gaps=gaps))
    print("case       n   original   center   chords    pass   fail   review")
    for name,_ in cases(35):
        group=[r for r in results if r["case"]==name]
        scores=[sum(r["original"] for r in group),sum(r["center"]=="PASS" for r in group),
                sum(r["chords"] for r in group)]
        scores.extend(sum(r["verdict"]==s for r in group) for s in ["PASS","FAIL","REVIEW"])
        print(f"{name:9} {len(group):2}",*(f"{x:7}" for x in scores))
    dest=Path("output/orbit.json")
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(results,indent=2),encoding="utf8")
    print("gap example:",results[4])


if __name__=="__main__":
    main()
