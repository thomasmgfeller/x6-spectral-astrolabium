"""Extension of the PR 454 rational contraction to both receiver counts and collar preparations."""
from fractions import Fraction as Q
from math import ceil
import mpmath as mp

def segment(native,pair,reference,refstate,rec,sites,old_module,geos,side,receivers,q0,q1,prior=None):
    I=native.I
    prep=native.Preparation(tuple(range(23,23+receivers)),23+receivers)
    order,edges=native.build_order(pair,reference,prep)
    cap=Q(1,2**27)
    def fields(z,q):
        y,w=native.fields(pair,side,27,z,prep)
        w[prep.terminal]=q
        return y,w
    def as_mp(v):
        return mp.mpf(v.numerator)/v.denominator
    def centre(q,start):
        with mp.workdps(65):
            z=list(map(Q,start))
            for _ in range(18):
                y,w=fields(list(map(I,z)),I(q))
                f,j=native.rows([I(v.mid()) for v in y],[I(v.mid()) for v in w],edges,prep)
                if max(v.mag() for v in f)<Q(1,10**42):return z
                h=mp.lu_solve(mp.matrix([[as_mp(v.mid()) for v in row] for row in j]),mp.matrix([-as_mp(v.mid()) for v in f]))
                z=[Q(mp.nstr(as_mp(v)+step,50)) for v,step in zip(z,h,strict=True)]
        raise ArithmeticError('Kein Mittelpunkt')
    mid=(q0+q1)/2
    z=centre(mid,rec['zentrum'])
    zero=centre(q0,z)
    # Scale all clock radii alike and all weight radii alike; tiny derivatives
    # of individual coordinates must not magnify irrelevant coordinate widths.
    end_c=list(map(Q,rec['zentrum'])) if q1==cap else centre(q1,z)
    nc=len(prep.clocks)
    rad=[]
    for group in (range(nc),range(nc,len(z))):
        largest=max(max(abs(z[i]-zero[i]),abs(z[i]-end_c[i])) for i in group)
        r=Q(ceil(largest*10**14)*3,10**14)
        rad.extend([max(r,Q(1,10**11))]*len(group))
    box=[v+I(-r,r) for v,r in zip(z,rad,strict=True)]
    mid_y,mid_w=fields(list(map(I,z)),I(mid))
    f,jm=native.rows(mid_y,mid_w,edges,prep)
    y,w=fields(box,I(q0,q1))
    _,jb=native.rows(y,w,edges,prep)
    pre=native.inverse_seed(jm)
    def forcing(y):
        # Only clock rows depend explicitly on terminal weight q.
        return [I(0) for _ in prep.weights]+[edges.get((i,prep.terminal),0)*(y[prep.terminal]-y[i]) for i in prep.clocks]
    fq=forcing(mid_y)
    # Independently compare the stated forcing to exact finite differences,
    # holding the fields (and one representative collar) fixed.
    ym=[I(v.mid()) for v in mid_y]; wm=[I(v.mid()) for v in mid_w]
    wm[-1]=I(0)
    first=native.rows(ym,wm,edges,prep)[0]
    wm[-1]=I(cap)
    last=native.rows(ym,wm,edges,prep)[0]
    assert all((b.l-a.l)/cap==v.l==v.h for a,b,v in zip(first,last,forcing(ym),strict=True))
    norm=[sum((I(int(i==j))-native.dot(row,col)).mag()*rad[j] for j,col in enumerate(zip(*jb)))/rad[i]
          for i,row in enumerate(pre)]
    image=[v+native.dot(row,f).mag()/r+native.dot(row,fq).mag()*(q1-q0)/(2*r) for v,row,r in zip(norm,pre,rad,strict=True)]
    assert max(norm)<1 and max(image)<1, (float(max(norm)),float(max(image)))
    # The previously certified p=27 root is in this same contraction domain.
    st=rec['zustand']
    def contained(box,v): return box.l<=Q(v[0])<=Q(v[1])<=box.h
    if q1==cap:
        assert all(contained(y[i],st['y'][i]) for i in prep.clocks)
        assert all(contained(w[i],st['w'][i]) for i in prep.weights)
    join=None
    if prior:
        # Enclose one root at the shared endpoint in both adjacent boxes.
        smaller=[r/16 for r in rad]
        common=[I(v-r,v+r) for v,r in zip(zero,smaller,strict=True)]
        assert all(a.l<=v.l<=v.h<=a.h and b.l<=v.l<=v.h<=b.h for v,a,b in zip(common,box,prior,strict=True))
        edge_residual=native.rows(*fields(list(map(I,zero)),I(q0)),edges,prep)[0]
        test=max(n+native.dot(row,edge_residual).mag()/r for n,r,row in zip(norm,smaller,pre,strict=True))
        assert test<1
        join={'q':str(q0),'zentrum':list(map(str,zero)),'radien':list(map(str,smaller)),'bildnorm':str(test)}
    # Build the q=0 root from the published N23-heavy solution.
    old=set(map(tuple,refstate['order']))
    assert {(a,b) for a,b in order if b<23}==old
    assert {(a,b):k for (a,b),k in edges.items() if b<23}=={(a,b):Q(k) for a,b,k in refstate['coeff']}
    assert not any(a>=23 and b<23 for a,b in order)
    ref_y=list(I(*v) for v in refstate['y'])
    if q0==0:
        for tag,boxfield in [('y',y),('w',w)]:
            for i,endpoints in enumerate(refstate[tag]):
                assert contained(boxfield[i],endpoints), (tag,i)
    brackets={}
    for b in prep.receivers:
        inc={a:k for (a,j),k in edges.items() if j==b}
        assert set(inc)<=set(range(23))
        def density(time):
            return 19+sum((k*(I(time)-ref_y[a])*(I(time)-ref_y[a]) for a,k in inc.items()),I())
        low,high=density(y[b].l),density(y[b].h)
        if q0==0:
            assert w[b].l<0<w[b].h and (low.h<0<high.l or high.h<0<low.l)
        assert [(j,k) for (a,j),k in edges.items() if a==b]==[(prep.terminal,Q(1))]
        S=sum((k*(y[b]-y[a]) for a,k in inc.items()),I())
        dt=y[prep.terminal]-y[b]
        assert S.l>0 and dt.l>0
        brackets[str(b)]=dict(dichte_links=low.data(),dichte_rechts=high.data(),gewicht_durch_q=(dt/S).data())
    assert all(w[i].l>0 for i in set(range(23))-set(native.ZERO))
    assert all(w[i].l==w[i].h==0 for i in native.ZERO)
    assert all((y[b]-y[a]).l>0 for a,b in order)
    for i in sites:
        assert i<23 and {a for a,b in order if b==i}=={a for a,b in old if b==i}
    # Uniform fixed-point sensitivity for fixed common collar data.
    beta=max(native.dot(row,forcing(y)).mag()/r for row,r in zip(pre,rad,strict=True))
    factor=beta/(1-max(norm))
    Y=[Q(0)]*len(y);W=Y.copy()
    for i,r in zip(prep.clocks,rad[:nc],strict=True):Y[i]=r*factor
    for i,r in zip(prep.weights,rad[nc:],strict=True):W[i]=r*factor
    Y[prep.terminal]=Y[7];W[prep.terminal]=1
    assert Y[0]==Y[1]==W[1]==0
    span=(y[1]-y[0]).l; unit=w[1].l
    assert span>0 and unit>0
    gain=Q(0);arg=None
    for i in sites:
        past={i}|{a for a,b in old if b==i}
        constants={**{'T'+str(b):(Y[0]+Y[b])/span for b in past},**{'w'+str(b):W[b]/unit for b in past}}
        for a,b in old:
            if {a,b}<=past:
                constants[f'j{a}_{b}']=abs(edges.get((a,b),0))*((y[b]-y[a]).mag()*W[b]+w[b].mag()*(Y[b]+Y[a]))/(unit*span)
        for k,value in constants.items():
            if value>gain:gain=value;arg=[i,k]
    assert gain>0
    from auswerten import extension
    tube=dict(side=side,order=sorted(order),coeff=[[a,b,str(v)] for (a,b),v in sorted(edges.items())],
              y=[v.data() for v in y],w=[v.data() for v in w])
    density=extension(old_module,geos,tube)
    source=old_module.dust_input(tube)
    assert source['raw']==old_module.dust_input(refstate)['raw']
    assert min(source['j01'])>0
    assert old_module.GAIN>0
    return box,dict(q_intervall=[str(q0),str(q1)],anschluss_links=join,q_max=str(cap),zentrum=list(map(str,z)),radien=list(map(str,rad)),kontraktion=str(max(norm)),bildnorm=str(max(image)),
                identische_alte_relationen=len(old),angeschlossene_serie=27,empfaenger=brackets,
                erweiterte_dichte=density,lipschitz_gesamt=str(gain),einfacher_faktor=ceil(gain),groesster_schaetzterm=arg,materialorte=sites)

def prove(native,pair,reference,refstate,rec,sites,old_module,geos,side,receivers):
    cap=Q(1,2**27)
    steps=1 if side=='heavy' else 32
    prior=None
    certificates=[]
    for j in range(steps):
        prior,cert=segment(native,pair,reference,refstate,rec,sites,old_module,geos,side,receivers,
                           cap*j/steps,cap*(j+1)/steps,prior)
        certificates.append(cert)
    return dict(teilintervalle=certificates,einfacher_faktor=max(c['einfacher_faktor'] for c in certificates),
                kontraktion=str(max(Q(c['kontraktion']) for c in certificates)))
