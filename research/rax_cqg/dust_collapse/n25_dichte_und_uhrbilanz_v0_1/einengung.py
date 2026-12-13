"""Contract necessary equations on closed boxes via the multivariate mean value theorem."""
from system_n25 import A,B,I,F,POS25,square,intersection
from math import ceil,floor


def linearized(y,edges,j,terminal_clock=False):
    mid=[I(x.mid()) for x in y]
    grad={}
    value=I(0 if terminal_clock else 19)
    for (i,h),k in edges.items():
        if h!=j:
            continue
        v=mid[j]-mid[i]
        value+=k*(v if terminal_clock else square(v))
        diff=k if terminal_clock else 2*k*(y[j]-y[i])
        grad[j]=grad.get(j,I())+diff
        grad[i]=grad.get(i,I())-diff
    return value,grad


def tighten(box,edges,max_passes,order=False):
    y=list(box)
    grid=10**14
    for turn in range(max_passes):
        changed=False
        for j,clock in [(j,False) for j in POS25]+[(B,True)]:
            value,grad=linearized(y,edges,j,clock)
            radius={i:(y[i].h-y[i].l)/2 for i in grad}
            centres={i:y[i].mid() for i in grad}
            errors={i:d.mag()*radius[i] for i,d in grad.items()}
            total=sum(errors.values(),F(0))
            if value.l>total or value.h< -total:
                return None, [turn+1,'G' if clock else 'D',j,'Wert']
            for i,d in grad.items():
                if d.l<=0<=d.h:
                    continue
                rest=total-errors[i]
                v=centres[i]+(-value+I(-rest,rest))/d
                v=I(F(floor(v.l*grid),grid),F(ceil(v.h*grid),grid))
                new=intersection(v,y[i])
                if new is None:
                    return None,[turn+1,'G' if clock else 'D',j,i]
                changed |= new.l>y[i].l or new.h<y[i].h
                y[i]=new
        if order:
            for i,j in edges:
                if y[i].l>=y[j].h:
                    return None,[turn+1,'Ordnung',i,j]
                a,b=y[i],y[j]
                y[i]=I(a.l,min(a.h,b.h))
                y[j]=I(max(b.l,a.l),b.h)
                changed |= y[i].h<a.h or y[j].l>b.l
        if not changed:
            break
    return y,None
