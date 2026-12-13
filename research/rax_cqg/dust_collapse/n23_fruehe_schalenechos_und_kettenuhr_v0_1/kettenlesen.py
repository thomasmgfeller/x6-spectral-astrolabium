"""Schätzung allein aus Frühhöhen, flacher Kalibrierung und vereinbartem Uhrprogramm."""
from arithmetik import STAR

def forecast_from_heights(heights,scale):
    times=(0.,.5,1.)
    assert len(heights)==3
    measured=[scale*h for h in heights]
    best=None
    for step in range(201):
        k=step/1000
        distances=[]
        for s,y in zip(times,measured,strict=True):
            a=(1-k*s)**(1/3)
            b=(1-k*(s+y))**(1/3)
            distances.append(3*y/(a*a+a*b+b*b))
        length=min(.375,max(.0625,sum(distances)/3))
        score=sum((ell-length)**2 for ell in distances)
        candidate=(score,step,length)
        if best is None or candidate<best:best=candidate
    _,step,length=best
    k=step/1000
    a=(1-k*float(sum(STAR)/2))**(1/3)
    return length*(a*a-k*length*a/3+(k*length)**2/27),10*a*a,step
