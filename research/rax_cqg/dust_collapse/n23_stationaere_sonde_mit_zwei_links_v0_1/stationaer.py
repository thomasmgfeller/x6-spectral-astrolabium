"""Rationaler Kontraktionsnachweis für das vollständige System mit zwei geänderten Links."""
from fractions import Fraction as Q
from brueche import I, inverse_seed
from modell import FREE, POS, ZERO, DEVICE, WINDOW, evaluate

def outward(v,digits=12):
    grid=10**digits
    return [str(Q(v.l*grid//1,grid)),str(Q(-(-v.h*grid//1),grid))]

def fill(y,w,vector):
    Y,W=y.copy(),w.copy()
    for j,x in zip(FREE,vector[:len(FREE)],strict=True):
        Y[j]=x
    for j,x in zip(POS,vector[len(FREE):],strict=True):
        W[j]=x
    return Y,W

def product(row,values):
    return sum((coeff*values[i] for i,coeff in row),I())

def causal_image(coords,clocks,old):
    """Chronologischer Vergleich im ursprünglichen flachen Koordinatenmodell."""
    different=[];uncertain=[];same=0
    for i in range(22):
        for j in range(i+1,22):
            length=sum((a-b)**2 for a,b in zip(coords[i],coords[j],strict=True))
            dt=clocks[j]-clocks[i]
            if dt.l>0 or dt.h<0:
                interval=dt*dt-length
            else:
                interval=I(-length,dt.mag()**2-length)
            if interval.h<0:
                predicted=None
            elif interval.l>0 and (dt.l>0 or dt.h<0):
                predicted=(i,j) if dt.l>0 else (j,i)
            else:
                uncertain.append((i,j))
                continue
            actual=(i,j) if (i,j) in old else (j,i) if (j,i) in old else None
            if actual!=predicted:
                different.append({'Paar':[i,j],'abstrakt':actual,'flach':predicted})
            else:
                same+=1
    assert same+len(different)+len(uncertain)==231
    return {'gleich':same,'abweichend':different,'offen':uncertain}

def direct(Y,W,edges):
    densities=[19+sum((k*(Y[j]-Y[i])*(Y[j]-Y[i]) for (i,b),k in edges.items() if b==j),I()) for j in POS]
    clocks=[]
    for j in FREE:
        out=sum((k*W[b]*(Y[b]-Y[j]) for (i,b),k in edges.items() if i==j),I())
        inc=sum((k*W[j]*(Y[j]-Y[i]) for (i,b),k in edges.items() if b==j),I())
        clocks.append(out-inc)
    return densities+clocks

def certify(field,initial,rel,base,coords,side,robust=False):
    # The narrow certificate bounds the reported clocks. The larger proof covers a common parameter box.
    delta=Q(1,10**7) if robust else Q(0)
    edges=dict(base)
    edges[22,21]+=I(100-delta,100+delta)
    edges[22,7]+=I(-Q(89,8)-delta,-Q(89,8)+delta)
    y,w=([I(*ab) for ab in field[k]]+[I()] for k in ('clock_box','weight_box'))
    center=[I(s) for s in initial['Y']+initial['w']]
    r_y=Q(1,10**5 if robust else 10**9)
    r_w=r_y/(100 if side=='heavy' else 1600)
    radii=[r_y]*len(FREE)+[r_w]*len(POS)
    full=[v+I(-r,r) for v,r in zip(center,radii,strict=True)]
    z,jac,_=evaluate(*fill(y,w,center),edges,I())
    matrix=inverse_seed(jac)
    _,hull,_=evaluate(*fill(y,w,full),edges,I())
    columns=list(zip(*hull))
    ratios=[];images=[]
    for i,row in enumerate(matrix):
        n=sum((int(i==j)-product(row,col)).mag()*r for j,(col,r) in enumerate(zip(columns,radii,strict=True)))/radii[i]
        ratios.append(n)
        images.append(n+product(row,z).mag()/radii[i])
    q=max(ratios);image=max(images)
    if max(q,image)>=1:
        raise ValueError('Kontraktion unentschieden',side,robust,float(q),float(image))
    Y,W=fill(y,w,[v+I(-r*b,r*b) for v,r,b in zip(center,radii,images,strict=True)])
    direct_rows=direct(Y,W,edges)
    assert len(direct_rows)==26 and all(v.l<=0<=v.h for v in direct_rows)
    assert len(rel)==161 and all(Y[i].h<Y[j].l for i,j in rel)
    assert all(0<W[j].l<=W[j].h<1 for j in range(23) if j not in ZERO)
    assert all(W[j].l==W[j].h==0 for j in ZERO)
    assert all((Y[j]-Y[i]).mag()<8 for i,j in DEVICE+((15,18),))
    x=[(v-Y[3])/(Y[7]-Y[3]) for v in Y]
    inside=[j for j,v in enumerate(x) if WINDOW[0]<=v.l<=v.h<=WINDOW[1]]
    possibly=[j for j,v in enumerate(x) if v.h>=WINDOW[0] and v.l<=WINDOW[1]]
    assert inside==possibly==[21,22] and (22,21) in rel
    delays=[x[22]-x[i] for i in (17,20)]
    assert all(d.l>Q(7,1024) for d in delays)
    assert max(x[i].h for i in (17,20,18,19))<x[22].l
    flat=causal_image(coords,x,{(i,j) for i,j in rel if i!=22 and j!=22})
    return {'Kontraktion_oberhalb_gerundet':outward(I(q))[-1],
            'Bildnorm_oberhalb_gerundet':outward(I(image))[-1],
            'Gebiet_plus_minus':str(delta),'Uhrfenster_Ereignisse':inside,
            'normierte_Uhren':[outward(v) for v in x], 'Uhrabstand_zu_17_20':[outward(d) for d in delays],
            'Gewichte':[outward(v,15) for v in W],'rohe_Uhren':[outward(v) for v in Y],
            'kleinster_kausaler_Uhrabstand_unten':outward(I(min(Y[j].l-Y[i].h for i,j in rel)))[0],
            'flacher_Ordnungsvergleich':flat}
