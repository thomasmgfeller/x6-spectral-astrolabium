"""Certified two-sided stationary action response to a separately addressable link offset."""
from fractions import Fraction as F
from brueche import I, inverse_seed

H=F(1,2**24)
FREE=(4,5,6,*range(11,23))
POS=(4,5,6,11,12,13,14,16,18,19,21)

def dot(row,column):
    return sum((a*column[i] for i,a in row),I())

def system(y,w,edges,clocks,positive,eta):
    ci={i:p for p,i in enumerate(clocks)}; wi={i:p for p,i in enumerate(positive)}
    n=len(ci)+len(wi); f=[I(19) for _ in wi]+[I() for _ in ci]
    jac=[[I() for _ in range(n)] for _ in range(n)]
    for (a,b),k in edges.items():
        dy=y[b]-y[a]
        v=dy+eta if (a,b)==(19,21) else dy
        t=k*v
        if b in wi:
            row=wi[b];f[row]+=t*v
            for i,sign in ((a,-1),(b,1)):
                if i in ci:jac[row][ci[i]]+=sign*2*t
        for site,sign in ((a,1),(b,-1)):
            if site not in ci:continue
            row=len(wi)+ci[site];f[row]+=sign*t*w[b]
            if b in wi:jac[row][len(ci)+wi[b]]+=sign*t
            for i,d in ((a,-1),(b,1)):
                if i in ci:jac[row][ci[i]]+=sign*d*k*w[b]
    return f,jac

def solve(y0,w0,edges,clocks,pos,drive,proposed,uniform=False):
    def fill(z):
        y,w=y0.copy(),w0.copy()
        for i,v in zip(clocks,z[:len(clocks)],strict=True):y[i]=v
        for i,v in zip(pos,z[len(clocks):],strict=True):w[i]=v
        return y,w
    def evaluate(z,u):
        return system(*fill(z),edges,clocks,pos,u)
    def roundcentre(v):
        return I(F(round(v*10**26),10**26))
    z=[I(v.mid()) for v in proposed]
    f,j=evaluate(z,I(drive.mid()));A=inverse_seed(j)
    for _ in range(5):
        f,_=evaluate(z,I(drive.mid()))
        z=[roundcentre(v.mid()-dot(row,f).mid()) for v,row in zip(z,A)]
    tiny=[F(1,10**12)]*len(clocks)+[F(1,10**15)]*len(pos)
    f,j=evaluate(z,drive)
    A=inverse_seed(j)
    if uniform:
        # Compute the parameter contribution with its sign correlations before taking magnitudes.
        u=drive.mag();fzero,_=evaluate(z,I())
        plus,_=evaluate(z,I(u));minus,_=evaluate(z,I(-u))
        # Only the receiver density row carries a quadratic offset. G is affine in the offset.
        curv=[I(int(i==pos.index(21))) for i in range(len(z))]
        slope=[(p-m)/(2*u) for p,m in zip(plus,minus)]
        sizes=[dot(row,fzero).mag()+dot(row,slope).mag()*u+dot(row,curv).mag()*u*u for row in A]
        # Preserve reasonable relative scales even on nearly offset-insensitive coordinates.
        radius=[8*(s+floor) for s,floor in zip(sizes,[F(1,10**8)]*len(clocks)+[F(1,10**11)]*len(pos))]
    else:
        sizes=[dot(row,f).mag() for row in A]
        radius=tiny
    box=[v+I(-r,r) for v,r in zip(z,radius)]
    _,J=evaluate(box,drive)
    q=[];image=[]
    for i,row in enumerate(A):
        k=sum((I(int(i==j))-dot(row,col)).mag()*radius[j] for j,col in enumerate(zip(*J)))/radius[i]
        q.append(k);image.append(k+sizes[i]/radius[i])
    assert max(q)<1 and max(image)<1, (uniform,float(max(q)),float(max(image)))
    tight=[v+I(-r*t,r*t) for v,r,t in zip(z,radius,image)]
    return fill(tight),box,max(q),max(image)

def action(y,w,edges,clock_offset):
    # At a stationary solution free positive density rows vanish exactly.
    # Sum only clamped targets for a sharper inclusion, cross-check against the complete action.
    n=len(y); fixed={0,1,2,3,7,8,9,10}
    if n>23:fixed.add(n-1)
    density=[I(19) for _ in y]
    for (a,b),k in edges.items():
        v=y[b]-y[a]+(clock_offset if (a,b)==(19,21) else 0)
        density[b]+=k*v*v
    reduced=sum((w[i]*density[i] for i in fixed),I())
    full=sum((v*d for v,d in zip(w,density)),I())
    assert max(reduced.l,full.l)<=min(reduced.h,full.h)
    return reduced

def response(y0,w0,edges,order,local_current,show,extension_check):
    n=len(y0);extra=tuple(range(23,n-1)) if n>23 else ()
    clocks=(*FREE,*extra);pos=(*POS,*extra)
    seed=[y0[i] for i in clocks]+[w0[i] for i in pos]
    (yu,wu),region,q,im=solve(y0,w0,edges,clocks,pos,I(-H,H),seed,True)
    assert all(yu[j].l>yu[i].h for i,j in order)
    assert all(0<wu[i].l<=wu[i].h<1 for i in pos)
    assert all((yu[j]-yu[i]).mag()<8 for i,j in ((15,16),(16,18),(17,18),(18,7),(15,18)))
    assert extension_check(yu)
    actions=[];endnorms=[]
    for sign in (-1,1):
        (y,w),_,qe,ie=solve(y0,w0,edges,clocks,pos,I(sign*H),seed)
        values=[y[i] for i in clocks]+[w[i] for i in pos]
        assert all(v.l>=r.l and v.h<=r.h for v,r in zip(values,region))
        actions.append(action(y,w,edges,sign*H))
        endnorms.append(ie)
    j=(actions[1]-actions[0])/(4*H)
    distance=(j-local_current).mag()
    assert j.l>F(1,4096) and distance<F(1,10**7), (show(j),float(distance))
    return j,{"h":str(H),"Wirkung_minus":show(actions[0],21),"Wirkung_plus":show(actions[1],21),
              "Strom_aus_zwei_Wirkungen":show(j),"Differenz_zum_direkten_Strom_oben":show(I(distance))[1],
              "uniforme_Kontraktion_oben":show(I(q))[1],"uniforme_Bildnorm_oben":show(I(im))[1],
              "groesste_Bildnorm_der_Endpunkte":show(I(max(endnorms)))[1]}
