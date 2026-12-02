"""Independent algebraic necessary condition for the two new positive densities."""
from brueche import I
from terminal import square


def resultant_audit(sets, edges, states):
    # Rows built directly from the extended strict relation, independent of the
    # two coefficient constructors used in the enumeration.
    results={}
    for name,clocks in states.items():
        nonzero=0
        ambiguous=[]
        for ip,p in enumerate(sets):
            for iq,q in enumerate(sets):
                if not p<=q:
                    continue
                graph=edges|{(i,23) for i in p}|{(i,24) for i in q}|{(23,24)}
                def polynomial(j,past):
                    constant,linear,leading=I(19),I(),0
                    for i in past:
                        count=sum((i,k) in graph and (k,j) in graph for k in range(25))
                        weight={0:1,1:-9,2:16,3:-8}.get(count,0)
                        leading+=weight
                        linear-=2*weight*clocks[i]
                        constant+=weight*square(clocks[i])
                    return leading,linear,constant
                a,b,c=polynomial(23,p)
                n,lin,constant=polynomial(24,q)
                # Time u of event 23 enters both moments of the terminal event.
                # H(u)=(n+1)*(constant+u²)−(u−lin/2)².
                d,e,f=n,lin,(n+1)*constant-square(lin/2)
                z=square(a*f-d*c)-(a*e-d*b)*(b*f-c*e)
                if z.l>0 or z.h<0:
                    nonzero+=1
                else:
                    ambiguous.append([ip,iq])
        results[name]=dict(Resultante_sicher_ungleich_null=nonzero,Intervall_offen=ambiguous)
    return results
