# Reproducing the dust-clock and order checks

[Methodenpapier auf Deutsch](../staubball-methoden.md) · [Methods paper in English](../dust-ball-methods.md) · [Poisson uncertainty, echo records and shell coverage (DE)](../collar_measurement/README.md)

The nine archival N28 witnesses and the original 58 cases × two rational bounds are in the [frozen input package](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/a787b81491b7f6b5c759d37b8d21b97c5ecf954f/research/rax_cqg/dust_collapse/n28_gemeinsame_uhrbilanz_v0_1). The present revision adds the three integer vectors N00, N02 and N03 and the complete case-level coverage audit. Run the following commands from the root of this checkout with Python 3.10 or newer. The exact checks use the standard library. Run Python without optimisation so that the archived assertions execute.

```sh
dust=research/rax_cqg/dust_collapse
checks="$dust/methods/checks"
(cd "$dust/n28_gemeinsame_uhrbilanz_v0_1" && sha256sum -c SHA256SUMS && python3 -B pruefen.py --mit-vorlauf)
python3 -B "$checks/witness_cover.py" "$dust/n28_gemeinsame_uhrbilanz_v0_1"
python3 -I -S -B "$checks/witness_search.py"
python3 -B "$checks/zero_weight_lift.py" .
python3 -B "$checks/bd_identity.py" .
python3 -B "$checks/thinning_identity.py"
python3 -B "$checks/receiver_orders.py" .
```

| Check | Result and scope |
|---|---|
| Original N28 replay | 1,142 prior exclusions plus 58 residual cases, each evaluated along two paths with shared inputs. |
| [Witness coverage](witness_cover.py) | Recomputes the [coverage register](witness_cover.json) byte for byte. Each accepted pair meets the tests on both paths. The register contains all positive paired floors found, not just the chosen assignment. Under the original floor, 121 of 522 pairs pass for the original nine. For the twelve supplied vectors, 172 of 696 pass. |
| [Independent per-case search](witness_search.py) | Replays the [separate integer register](witness_search.json) exactly. A fresh search across the 58 cases produced 44 distinct vectors without using the original witness catalogue. The weakest guaranteed floor was approximately 0.000252228003750224. |
| [Zero-weight extension](zero_weight_lift.py) | Reconstructs the strict order and checks the old open intervals and the zero-current extension hypotheses on all 58 excluded cases at each of N = 100 and 1,000. |
| [N23 operator identity](bd_identity.py) | Uses rational midpoints of two clock boxes as test fields. Reconstructs all layer weights and six marked pair corrections at their nominal values. The 46 product values and 22 varied positive density rows agree exactly. |
| [Random thinning](thinning_identity.py) | Exhaustive weighted sum over all 128 subsets of seven sampled events and one fixed probe for each of three retention probabilities. Checks the conditional-mean identity below for a linear observable and the centred quadratic clock observable. |
| [Receiver order statistics](receiver_orders.py) | Reconstructs the stationary extension family directly from the N22 and N23 relation data and checks the pair counts, height and interval histogram. |

The coverage calculation reuses the archived preprocessing for each case. It reconstructs the row form and also contracts the edge form. For the new vectors meeting the original checker's threshold it reruns that checker, including its rational test-point control. Among the twelve supplied vectors, the only minimum cover of all 58 cases at the archival floor is Z01, Z05, Z09, N00, N02 and N03. The global minimum over all integer vectors is open. Their 74 nonzero multipliers contain 1,119 magnitude bits, compared with 1,312 for the 145 original multipliers. These counts omit signs, indices, shared inputs and case assignments. Every floor is a fraction in model units.

The optional command `python3 -B "$checks/witness_search.py" --search /tmp/n28-search.json` proposes new vectors with SciPy/HiGHS and accepts each only after both rational checks. The search recorded Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Solver versions may change the proposals. The result concerns one search per prepared case. It does not certify the optimum or give the bit complexity of the numerical solver.

## A variance bound at fixed Poisson smoothing length

Consider a fixed causal diamond of finite four-volume with a prescribed background metric, a bounded deterministic clock field $T$ and an inserted probe $x$. Let $C_\rho$ consist of a Poisson sprinkling of intensity $\rho$ per unit four-volume. All operators below use the order induced on the sampled points and the same fixed probe. Set $\lambda=\ell_k^{-4}$, $0<\lambda\leq\rho$, $p=\lambda/\rho$, and $g_x(y)=(T(y)-T(x))^2$. Thus $g_x(x)=0$ and $\Gamma=\tfrac12 B g_x(x)$. We compare at a **fixed physical smoothing length** $\ell_k$.

**Lemma.** Write $X_\lambda$ for the unsmeared clock observable on a fresh Poisson sample of intensity $\lambda$, using its own prefactor $4\sqrt{\lambda}/\sqrt6$. Write $Y_{\rho,p}$ for the smeared observable on the fine sample, with the same prefactor. Then

$$
\mathbb E Y_{\rho,p}=\mathbb E X_\lambda,\qquad
\operatorname{Var}(Y_{\rho,p})\leq
\frac{\operatorname{Var}(X_\lambda)}{\lfloor\rho/\lambda\rfloor}.
$$

**Proof.** Independently mark each Poisson point with one of $m=\lfloor\rho/\lambda\rfloor$ colours, each with probability $p$. Give it a residual colour with probability $1-mp$. Unconditionally the $m$ colour classes are independent Poisson samples of intensity $\lambda$. Insert the same deterministic probe in each. Given the fine sample, a predecessor $y$ survives in any chosen colour class with probability $p$. Conditional on its retention, the number of points in its open interval to $x$ is binomial with parameters $n=|(y,x)|$ and $p$. With $b=(1,-9,16,-8,0,\ldots)$ this gives the mean off-diagonal weight

$$
p\sum_{k=0}^{\min(n,3)} b_k\binom nk p^k(1-p)^{n-k}.
$$

The diagonal retains coefficient $-1$ in units of the common prefactor. This is exactly the smeared four-dimensional BD kernel, including its unsmeared endpoint $p=1$. Hence the conditional expectation of the mean of the $m$ single-colour observables given $C_\rho$ equals $Y_{\rho,p}$. Taking expectations gives the first identity. The variance of a conditional expectation is at most the variance of the unconditioned variable. The independent colours give the displayed bound. Bounded $T$, finite volume and the finite second moment of the Poisson count guarantee square integrability. [BD kernel, Eqs. (8)–(9)](https://arxiv.org/pdf/1001.2725) · [Last and Penrose, Theorem 5.8](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf)

This bound controls fluctuations around the **finite smoothing-scale mean**, with the specified geometry and boundary. It gives no error estimate for replacing that mean by the local gradient norm, no rate along a simultaneous limit without further hypotheses and no transfer to dynamically solved clocks on the marked dust orders. For $K$ independent realisations at fixed parameters, averaging reduces variance by a further factor $K$. The finite subset check above tests the kernel identity. A calibrated 4D experiment for the dust clock is still outstanding. [Continuum result for the mean of the scalar operator](https://arxiv.org/abs/1510.04656)

## A counting check on the stationary receiver family

Here zero weight denotes dust occupancy. Event sampling for the geometric diagnostic assigns each event equal probability. On the image of the certified N23 states, forgetting receivers recovers the original state, so its inverse limit is canonically the original state set. With $N=23+r$, the number of strict pairs is $161+10r$ and the height is twelve. Each new receiver adds $(1,2,3,1)$ to the counts of open intervals with zero through three interior points. The dimensionless BDG interval combination $B_4=N-n_0+9n_1-16n_2+8n_3$ is therefore $35-22r$ in the [project's counting convention](../../../benchmark-v0.2.0/MODEL_CONTRACT.md). This is a geometric count on each order. Its interpretation as a dimensionful action requires additional normalisation and boundary control.

| N | Strict pairs | Fraction of comparable pairs | Height | Dimensionless $B_4$ |
|---:|---:|---:|---:|---:|
| 23 | 161 | 7/11 | 12 | 35 |
| 28 | 211 | 211/378 | 12 | −75 |
| 100 | 931 | 931/4950 | 12 | −1,659 |
| 1,000 | 9,931 | 9931/499500 | 12 | −21,459 |

At fixed sample size the induced order converges in distribution to an antichain. This concerns uniform event samples, not a probability law on histories or a dust-weighted area estimator. The proof and the positive-volume continuum comparison are in the methods paper. [Bombelli, statistical Lorentzian geometry](https://arxiv.org/abs/gr-qc/0002053)
