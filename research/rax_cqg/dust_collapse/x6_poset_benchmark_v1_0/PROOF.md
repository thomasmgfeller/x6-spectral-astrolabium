# Exact specification and certificate

## Two fixed boundary problems

Let $n$ be 25 or 26 and $T=n-1$. Coordinates $0,\ldots,n-1$ are the times $t_i$ in **archive order**. Coordinate $n+i$ is the target weight $w_i$. Entries of a strict order matrix refer to **topological order**. Convert both indices with the Index CSV. A one in row $i$, column $j$ means that the row event precedes the column event. The checker reconstructs the transitive closure of L and the transitive reduction of C. It compares the result with the archived pair list.

For $i\prec j$ let $m$ count the strictly intermediate events. Use the coefficient with index $\min(m,4)$ in $(1,-9,16,-8,0)$, starting at zero, then add the following corrections.

| Ordered pairs | Additive term |
|---|---:|
| $(15,16),(16,18),(17,18),(18,7)$ | $-10^{-11}$ |
| $(22,7)$ | $-89/8$ |
| $(22,21)$ | $19969/256$ |

Set other, unrelated entries to zero. Define

$$
F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2,\qquad
f_{ij}=c_{ij}w_j(t_j-t_i),\qquad
J_i=\sum_{i\prec j}f_{ij}-\sum_{h\prec i}f_{hi}.
$$

The flow uses the weight of the destination. The interval histogram for the BDG check is computed on the bare order before adding any X6 corrections.

Both cases use H, $k=32$, $W=2048$, $K=S=2^{21}$ and $Z=(15,17,20,22)$, with $p=(0,-10^{-14},10^{-14},0)$. Set $t_0=0$, $t_1=1$, $t_2=2+32/S$ and $t_i=\tau_i+(p_i+\sum_{j\in Z}p_j)/S$ on $Z$. The archived H row at 32 has entries $196609/65536$, $39/8$, $39/8$, $3103509814784168160466873/604462909807314587353088$. Fix $w_0,\dots,w_3$ to $1/8$, $w_7=786361718748578919257229775609/(2\cdot10^{32})$, $w_T=2^{-20}$ and all weights on $Z$ to zero.

* Impose $F_j=0$ on $4,5,6,11,12,13,14,16,18,19,21,23$ and also on 24 for N26.
* Impose $J_i=p_i$ on $Z$, $J_3=S(t_3-19/6)$ and $J_7=S(t_7-7)$.
* Impose the three values in the table. Other imposed currents vanish.
* The four exits $8,9,10,T$ have no F or J equation. Every time difference on a relation must be positive. Each nonzero weight must be strictly between 0 and 1.

| Order | $J_0$ | $J_1$ | $J_2$ | Free coordinates |
|---|---:|---:|---:|---:|
| N25 | −0.15303505 | 3.40154929 | 0.44458061 | 33 |
| N26 | −0.15129794 | 3.39691264 | 0.46230185 | 35 |

These are two prescribed triples. Their maximum distance is exactly 0.01772124. The two examples alone say nothing about the existence of a different common triple.

## Exact local proof and rounding guarantee

After removing the 17 held coordinates, form $R(x)$ from the F rows and the J rows minus their targets, in the order given by the input files. Read the integer centres as multiples of $10^{-72}$. For each centre $x_0$ let $D=R'(x_0)$. The checker forms D analytically, computes a rational matrix B by integer elimination, and verifies every entry of $BD=I$. Thus B is invertible.

Each quadratic term is a product $a u v$ of affine forms. The sum of absolute Hessian entries is bounded by $2|a|\,\|\nabla u\|_1\|\nabla v\|_1$. For a time difference the gradient norm counts its free endpoints. For a weight it is zero or one. Add these bounds within residual row $l$ to obtain $H_l$. The spring terms are affine.

On the closed maximum-norm cube of radius $r=10^{-28}$ define $G(x)=x-BR(x)$. Since $G'(x_0)=0$, the mean value bound for the derivative gives

$$
\eta=\|B R(x_0)\|_\infty,\qquad
\sup_x\|G'(x)\|_\infty\le q=r\max_i\sum_l|B_{il}|H_l .
$$

The matrix norm here is the maximum absolute row sum. The checker verifies $q<1$ and $\eta+qr<r$. The cube is complete and convex, so the contraction theorem gives exactly one fixed point in it. Invertibility of B makes this equivalent to a zero of R. Even allowing the whole cube, each time gap exceeds 0.09 and each nonzero weight stays more than $9\cdot10^{-8}$ from either endpoint. The earliest permissible $t_{21}$ in the N26 cube exceeds the latest in N25 by more than 0.000127.

| Order | Approximate $\eta$ | Approximate $q$ | Strict rational upper bound on $\eta/(1-q)$ |
|---|---:|---:|---:|
| N25 | $4.734021916\cdot10^{-73}$ | $1.533912685\cdot10^{-6}$ | $474/10^{75}$ |
| N26 | $4.896998673\cdot10^{-73}$ | $2.309486128\cdot10^{-6}$ | $490/10^{75}$ |

For the fixed point $x_*$ the triangle inequality gives $\|x_*-x_0\|_\infty\le\eta+q\|x_*-x_0\|_\infty$. Both resulting upper bounds are **strictly below half of $10^{-72}$**. Hence every free coordinate rounds to its stored centre at 72 decimal places, without a tie. All comparisons use exact fractions. The displayed approximations are for orientation. The residual at each centre is nonzero. The argument leaves other roots outside the cubes open.

## Why an exact rational solution is impossible here

At event 16 only $i=0,1,2,15$ enter. Their coefficients are $(-8,16,-9,1-10^{-11})$ and their times are $(0,1,2+1/65536,3+1/65536)$. Put $A=\sum_i c_{i,16}$, $B=\sum_i c_{i,16}t_i$ and $C=19+\sum_i c_{i,16}t_i^2$. Here B is a scalar. Completing the square in $F_{16}=0$ yields

$$
(At_{16}-B)^2=B^2-AC=\frac{53673984801073872897}{53687091200000000000}.
$$

The reduced denominator is prime to 7. The right side reduces to 3 modulo 7. A rational square in lowest terms with this property would reduce to one of 0, 1, 2, 4. Thus $t_{16}$ is irrational. This conclusion uses the held times and corrected coefficients of these cases.

Since $A<0$, $B>0$ and $C>0$, only the positive root can meet the order constraints. The formula $(B-\sqrt{B^2-AC})/A$ loses precision by subtracting nearly equal terms. The equivalent $C/(B+\sqrt{B^2-AC})$ avoids that subtraction. The optional demonstration rounds each exact coefficient once to binary64. On the test platform the absolute errors were about $3.75\cdot10^{-6}$ and $3.74\cdot10^{-16}$ respectively. Results on other floating-point implementations can vary.

## Which equalities should a solver preserve?

An order automorphism preserves the pair of strict predecessor and successor counts. The only repeated classes are {4,5}, {6,16}, {17,20} and, for N26, {23,24}. Event 3 is fixed and precedes 6 but does not precede 16. The remaining disjoint swaps each preserve the order, giving group orders 4 and 8. Swapping 17 with 20 changes a coefficient into event 18, the held times and the source currents. The other swaps preserve all coefficients, roles, held data, equations and the centre. Thus the marked groups have orders 2 and 4.

The marked swaps preserve the cube and take solutions to solutions. Local uniqueness forces $t_4=t_5$ and $w_4=w_5$ in both cases, plus $t_{23}=t_{24}$ and $w_{23}=w_{24}$ in N26. By contrast, $t_{20}-t_{17}=2\cdot10^{-14}/2^{21}>0$. The two held times round to the same binary64 value. Solvers that infer a symmetry solely from numerical equality can erase this distinction.
