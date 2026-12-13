"""Orientierungsfreie Kappenprüfung aus sechs räumlichen Sehnenquadraten."""
from fractions import Fraction as F
from itertools import combinations


def det(m):
    a, b, c = m
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def innenkugel(quadrate):
    """Zentrierte Innenkugel des Tetraeders relativ zur Umkugel, Radiusverhältnis quadriert."""
    edges = list(combinations(range(4), 2))
    if len(quadrate) != 6 or any(q <= 0 for q in quadrate):
        raise ValueError("Sechs positive Sehnenquadrate erforderlich")
    s = dict(zip(edges, map(F, quadrate)))
    def dist(i, j):
        return F(0) if i == j else s[tuple(sorted((i,j)))]

    gram = [[(dist(0,i)+dist(0,j)-dist(i,j))/2 for j in (1,2,3)] for i in (1,2,3)]
    determinant = det(gram)
    if gram[0][0]*gram[1][1] <= gram[0][1]**2 or determinant <= 0:
        raise ValueError("Keine nichtentartete räumliche Konfiguration")
    rhs = [dist(0,i)/2 for i in (1,2,3)]
    weights = []
    for col in range(3):
        m = [row.copy() for row in gram]
        for i, value in enumerate(rhs):
            m[i][col] = value
        weights.append(det(m)/determinant)
    radius2 = sum(x*y for x,y in zip(weights,rhs))
    if min([1-sum(weights), *weights]) <= 0:
        raise ValueError("Umzentrum nicht strikt im Tetraeder")
    facet_ratios = []
    for i,j,k in combinations(range(4), 3):
        a,b,c = dist(i,j),dist(j,k),dist(i,k)
        face_radius2 = a*b*c/(2*(a*b+b*c+c*a)-a*a-b*b-c*c)
        facet_ratios.append(1-face_radius2/radius2)
    return min(facet_ratios)


def sicht_trennbar(quadrate, anteil):
    if not F(1,2) <= anteil < 1:
        raise ValueError("Kappenanteil ausserhalb des Prüfvertrags")
    return innenkugel(quadrate) > (2*anteil-1)**2
