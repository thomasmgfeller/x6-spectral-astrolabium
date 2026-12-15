# SPDX-License-Identifier: Apache-2.0
"""Volle gegen separat auf den beiden induzierten Ordnungen ausgewertete Wirkung."""
from input_x6 import row, ADJ, Z, layer, Q, rad
from randantwort import box

def run(n):
    x,c,mid,_=row(n)
    E=set(c)
    V=set(range(n))
    def separate(A):
        # Vom Gesamtintervall unabhängige Neubildung aus der induzierten Relation.
        R={(i,j) for i,j in E if i in A and j in A}
        b={(i,j):layer(sum((i,k) in R and (k,j) in R for k in A)) for i,j in R}
        a={p:v+ADJ.get(p,0) for p,v in b.items()}
        D=len(A)-sum(b.values())
        dust=-sum(x[n+j]*(19+sum(a[i,j]*(x[j]-x[i])**2 for i in A if (i,j) in a)) for j in A)/Q(2)
        return D,dust,b,a
    D,I,b,a=separate(V)
    assert a==c
    def cut(A):
        B=V-A
        DP,IP,bp,ap=separate(A)
        DQ,IQ,bq,aq=separate(B)
        geom=[0,0]
        dust=[Q(0),Q(0)]
        err=[Q(0),Q(0)]
        pairs=[0,0]
        for i,j in sorted(E):
            idx=int((i in A)==(j in A))
            k=len(mid[i,j])
            l=len(mid[i,j] & (A if i in A else B))
            h=layer(k)-idx*layer(l)
            g=h+(1-idx)*ADJ.get((i,j),0)
            assert h==b[i,j]-(bp|bq).get((i,j),0)
            assert g==c[i,j]-(ap|aq).get((i,j),0)
            geom[idx]-=h
            pairs[idx]+=int(h!=0)
            w=x[n+j]
            d=x[j]-x[i]
            dust[idx]-=g*w*d*d/2
            err[idx]+=abs(g)*(rad*(d+2*rad)**2+abs(w)*4*rad*(d+rad))/2
        assert sum(geom)==D-DP-DQ and sum(dust)==I-IP-IQ
        return dict(left=sorted(A),D_left=DP,D_right=DQ,D_full=D,
                    changed_pairs_cross_internal=pairs,geom_cross_internal=geom,
                    geom_total=sum(geom),dust_cross_internal=[box(v,e) for v,e in zip(dust,err)],
                    dust_total=box(sum(dust),sum(err)))
    out=cut({8,9,10,n-1})
    assert out['geom_cross_internal'][1]==0 and out['changed_pairs_cross_internal'][1]==0
    zero=cut(set(Z))
    single=[cut({i}) for i in V]
    return dict(N=n,outputs=out,zero=zero,
                singletons_internal_change=sum(r['changed_pairs_cross_internal'][1]>0 for r in single),
                singletons_internal_net_effect=sum(r['geom_cross_internal'][1]!=0 for r in single),
                singleton_cuts=single)

if __name__=='__main__':
    for n in (25,26):
        print({k:v for k,v in run(n).items() if k!='singleton_cuts'})
