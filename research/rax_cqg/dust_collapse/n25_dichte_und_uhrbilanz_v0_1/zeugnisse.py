"""Certificates from old density and clock rows, checked over entire rational boxes."""
from system_n25 import A, B, COLLAR, POS25, FREE25, I, F, square, clock_columns


def density_combination(y,edges,multipliers,terminal=B):
    """Mean-value enclosure in the clock variables, uniform in the couplings.

    At B eliminate the terminal clock using G_b=0. At a generic old site j
    retain its clock variable. The derivative with respect to the eliminated
    clock vanishes identically at its stationary value.
    """
    centre=[I(v.mid()) for v in y]
    value=I()
    gradient=[I() for _ in y]
    for j,weight in multipliers.items():
        terms=[(i,k) for (i,b),k in edges.items() if b==j]
        if j==terminal:
            K=sum((k for i,k in terms),I())
            if K.l<=0<=K.h:
                return None
            t=sum((k*y[i] for i,k in terms),I())/K
            t0=sum((k*centre[i] for i,k in terms),I())/K
        else:
            t,t0=y[j],centre[j]
        value+=weight*(19+sum((k*square(t0-centre[i]) for i,k in terms),I()))
        for i,k in terms:
            z=(2*weight)*k*(y[i]-t)
            gradient[i]+=z
            if j!=terminal:
                gradient[j]-=z
    spread=sum((v.mag()*(x.h-x.l)/2 for v,x in zip(gradient,y)),F(0))
    return value+I(-spread,spread)


def currents_by_links(y,edges,phi):
    """Group the identity sum phi_i G_i by receiver weight; shared Y_j once."""
    columns=[I() for _ in y]
    for j in range(len(y)):
        terms=[(i,(phi.get(i,0)-phi.get(j,0))*k)
               for (i,b),k in edges.items() if b==j and phi.get(i,0)!=phi.get(j,0)]
        origin=y[j].mid()
        columns[j]=sum((c for _,c in terms),I())*(y[j]-origin)-sum(
            (c*(y[i]-origin) for i,c in terms),I())
    return columns


def current_lower(y,edges,phi,boundary):
    assert set(phi)<=set(FREE25)
    # Independent expressions: the graph identity and the explicit free rows.
    link_cols=currents_by_links(y,edges,phi)
    rows=clock_columns(edges,y)
    row_cols=[sum((w*rows[i][j] for i,w in phi.items()),I()) for j in range(25)]
    cols=[I(max(a.l,b.l),min(a.h,b.h)) for a,b in zip(link_cols,row_cols)]
    const=sum((cols[j]*boundary[j] for j in COLLAR),I())
    return const.l, min(cols[j].l for j in POS25), cols


def grouped_current(y,edges,phi,boundary):
    """One joint bound for the collar term, one per unknown positive weight."""
    assert set(phi)<=set(FREE25)
    lower=[]
    for group in (*POS25,None):
        centre=F(0)
        grad=[F(0) for _ in y]
        error=F(0)
        for (i,j),k in edges.items():
            belongs=j in COLLAR if group is None else j==group
            if not belongs:
                continue
            f=(phi.get(i,0)-phi.get(j,0))*k
            if group is None:
                f*=boundary[j]
            a=f.mid()
            centre+=a*(y[j].mid()-y[i].mid())
            grad[j]+=a
            grad[i]-=a
            error+=(f.h-f.l)/2*(y[j]-y[i]).mag()
        error+=sum(abs(a)*(z.h-z.l)/2 for a,z in zip(grad,y))
        lower.append(centre-error)
    return lower
