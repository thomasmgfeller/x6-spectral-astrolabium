"""Eliminate the two new weights using the clock of the empty predecessor."""
from fractions import Fraction
from system_n25 import A, B, I, square


def old_profile(row, clocks, origin):
    old = [(i,k) for i,k in row.items() if i <= B]
    return (sum(k for _,k in old),
            sum((k*(origin-clocks[i]) for i,k in old),I()),
            19+sum((k*square(origin-clocks[i]) for i,k in old),I()))


def endpoint_test(clocks, pasts, c, d, bounds):
    floors = [max(clocks[i].l for i in set(past) | {A,B}) for past in pasts]
    origin = floors[1]
    kc,hc,pc = old_profile(c,clocks,origin)
    kd,hd,pd = old_profile(d,clocks,origin)
    determinant = kd*hc-kc*hd

    def inspect(r):
        scale = r*(8+r)
        factor = 9*((kd+1)*r-(kd-8))
        den = scale*kd+factor*kc
        nc = -(scale*hd+factor*hc)
        nd = nc-9*(1-r)*determinant

        if den.l>0 or den.h<0:
            ratio = determinant/den
            if ratio.l >= 0:
                return "Vorzeichen_der_Abstaende"
            x = -9*r*ratio
            v = -9*(1-r)*ratio
            tc = origin+nc/den
            td = origin+nd/den
            te = tc-x
            for gap,(lo,hi) in zip((te-clocks[B],x,v),bounds,strict=True):
                if gap.h<=0 or gap.h<lo or (hi is not None and gap.l>hi):
                    return "Uhrbereich"
            if any(t.h<=limit for t,limit in zip((te,tc,td),floors,strict=True)):
                return "Alte_Uhrordnung"
            for site, terms, time, new in (
                    ("D_c",c,tc,square(x)), ("D_d",d,td,-9*square(-9*ratio)+square(v))):
                density = 19+sum((k*square(time-clocks[i]) for i,k in terms.items() if i<=B),I())+new
                if density.l>0 or density.h<0:
                    return site
        # Multiplication by den^2 preserves necessity even on singular intervals.
        fc = kc*square(nc)+2*hc*nc*den+pc*square(den)+81*square(r*determinant)
        fd = kd*square(nd)+2*hd*nd*den+pd*square(den)-729*square(determinant)+81*square((1-r)*determinant)
        if fc.l>0 or fc.h<0:
            return "D_c_nennerfrei"
        if fd.l>0 or fd.h<0:
            return "D_d_nennerfrei"
        return None

    def cover(lo, hi, depth):
        reason = inspect(I(lo,hi))
        if reason:
            return reason
        if depth == 8:
            return None
        mid = (lo+hi)/2
        left = cover(lo,mid,depth+1)
        if left is None:
            return None
        right = cover(mid,hi,depth+1)
        return None if right is None else [left,right]

    return cover(Fraction(0),Fraction(1),0)
