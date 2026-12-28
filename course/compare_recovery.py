"""Compare query counts and unresolved cases, including non-adaptive schedules."""
from course.experiment import cases, original
from course.recover import recover
from course.orbit import certify


def compare():
    for count in [0,1,2,3,4,13,None]:
        visits=passed=failed=review=0
        for r in range(35,56):
            data=dict(cases(r))
            gap=data["gap"]
            anchors=[(-14,0),(14,0)]
            old=original(gap)
            if count is None:
                result,reads=recover(gap,anchors,old,data["full"].__getitem__)
            else:
                reads=[3+round(14*i/(count+1)) for i in range(1,count+1)]
                points=sorted(gap+[data["full"][t] for t in reads])
                result=certify(points,anchors,old)[0]
            visits+=len(reads)
            passed+=result=="PASS"
            failed+=result=="FAIL"
            review+=result=="REVIEW"
        yield ("adaptive" if count is None else f"fixed-{count}",visits,passed,failed,review)


if __name__=="__main__":
    print("schedule,reads,pass,fail,review")
    for row in compare():
        print(*row,sep=",")
