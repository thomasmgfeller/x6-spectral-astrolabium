# When can a stationary dust field be extended?

**Exclusion certificates and a constructive counterexample on finite causal orders**

## Abstract

In two finite preparations of a causal-set dust model, the only occupied event in an early clock window has no successor. Can the order be extended so that dust continues past that event while the field equations still hold? We examine two precisely specified classes of extensions. For each of two preparations with 23 events, all 42,114 labelled attachments of a positive side event and a positive terminal receiver are excluded within the prescribed boundary and clock intervals. For four selected heavy configurations, all 1,200 tested extensions by a mixed three-event chain are also excluded. Exact current-balance certificates settle the final 58 chains. Conversely, either starting preparation admits arbitrarily many mutually incomparable empty receivers. We give the equations, the scope of each exclusion and a procedure for reproducing the certificates. Identifying and measuring the moving material surface remains the separate physical test.

## How does classical, dynamical spacetime with matter emerge from discrete events?

In a smooth spacetime where both causal pasts and causal futures distinguish events, the causal order fixes the light cones. The local volume measure supplies the missing scale of the metric. If events are sampled at a known uniform density, the expected count in a region measures its spacetime volume. Whether the joint dynamics of discrete events and matter produces such a geometry is a separate physical question. A dust ball gives us a concrete way to ask it. What radii does the same dynamics predict for two balls of different mass that start at the same radius, after the same proper time measured by clocks moving with the dust? [Causal order and volume measure][surya]

## Exploring the classical reference

The Staubball Lab lets the reader inspect a prescribed classical collapse. Move **Explore a time slice** to follow the contracting material surface and the causal envelope. Then choose **Back to cut** and select one of the twelve independent orders. Each row reports a local and a smoothed estimate of mass from that order at the fixed measurement cut. The slider changes the displayed geometry. The estimates stay attached to the cut at which they were calculated. Compare the two estimates in a row against the prescribed reference mass $M=1$. The extension tests below use separate, deliberately prepared orders. The historical continuum reference is the gravitational collapse of a pressureless sphere studied by Oppenheimer and Snyder. [Open the Staubball Lab in English][lab] · [Oppenheimer and Snyder, *Physical Review* 56, 455 (1939)][os]

## The question at the dust surface

A freely falling clock tells an observer *when* to measure the surface of a dust ball. To interpret the measurement, the observer must also know *which matter* is at the surface. In the two preparations studied here, event 21 is the only occupied site in the chosen measurement window. It is maximal, so there is no later event to which it can send a signal. Adding a receiver gives the signal a possible destination. Giving the receiver a positive dust weight also changes the current balance at earlier sites. The resulting existence question can be answered before a geometry is assigned to the surface.

We write N23 for an order with 23 events, and likewise for N25 and N28. “Heavy” and “light” name two archived choices of boundary clocks and weights on the same N23 order. They identify the inputs of a field calculation. An independent mass measurement on these states is still required. [N23 model and boundary preparations][n23]

## Preparation and field equations

A preparation $P$ specifies a finite partially ordered set, marked boundary sites, allowed clock intervals, an occupation sector and the couplings of the action and apparatus. Each site carries a real clock $Y_i$ and a nonnegative weight $w_i$. Comparable clocks obey $Y_i<Y_j$ for $i\prec j$. The admissible assignments form $A(P)$. A rational interval encloses an entire set of real assignments, including points between its endpoints.

Let $U$ denote the free clocks, $V_+$ the freely varied positive weights and $V_0$ the zero weights at which the protocol permits an inward variation. A site may carry both a free clock and a varied weight. In the sign convention of the receiver test, its stationary solution set is

$$
S(P)=\{s\in A(P)\mid G_i(s)=0\ (i\in U),\quad D_j(s)=0\ (j\in V_+),\quad D_j(s)\ge0\ (j\in V_0)\}.
$$

Here $G_i$ is outgoing minus incoming current, and $D_j$ is the derivative of the discrete dust action with respect to $w_j$ in its archived normalization. At N23 probe 22 the weight is clamped to zero, so there is no density equation there. The new empty receivers constructed below do require the one-sided inequality.

For an ordered pair $i\prec j$ the current is $J_{ij}=k_{ij}w_j(Y_j-Y_i)$. The unmodified coefficient $k_{ij}$ is $1,-9,16,-8$ for respectively zero, one, two and three intermediate events, and zero for four or more. Four marked apparatus pairs carry a correction of $-10^{-11}$. Two further marked links, $22\to21$ and $22\to7$, have additive couplings with nominal values $100$ and $-89/8$. The archived rectangle extends $10^{-7}$ either side of each nominal coupling. These choices specify the model being tested. [Layer coefficients and density normalization][n25a] · [Marked apparatus pairs][device] · [Two-link action][n23]

For a simple example, let $b$ be a positive terminal receiver and write $Y_b=s$. On the attachments considered here its two necessary equations are

$$
G_b=-w_b\sum_{i\prec b}k_{ib}(s-Y_i)=0,\qquad
D_b=19+\sum_{i\prec b}k_{ib}(s-Y_i)^2=0 .
$$

If $b$ has just one predecessor joined by an unmodified link, strict clock order gives $G_b<0$ and $D_b>0$. With several predecessors, negative layer coefficients can allow cancellations. Both equations must then vanish for the *same* clocks. Once a successor is attached to $b$, outgoing terms enter $G_b$, and the terminal argument must be reconsidered. [Receiver equations][n25a]

## Two finite exclusions

**N25.** Starting from either N23 preparation, insert a positive side event $a$ incomparable with event 21 and a positive terminal receiver $b$ above both. The old order must be induced on the original events. An attachment is specified by the old past and future of $a$ and the old past of $b$. Past sets are downward closed, future sets are upward closed, and transitive closure must preserve every old relation. The side event has no old successor in 7,142 attachments and at least one in 34,972. Counting attachments to labelled sites gives 42,114 per preparation. Relabellings are retained in this count.

Every such solution set is empty when the eight boundary clocks and their weights stay within the archived intervals, the couplings stay in the prescribed rectangle, and the old interior clock intervals are enlarged by at most $1/128$ on either side in raw clock units. Old positive interior weights may vary within the occupation sector. At an additional radius of $1/1024$, a preliminary test left four heavy and three light cases. At $1/128$, 128 heavy and 86 light cases required further tests. Additional density and clock-balance equations excluded all of them. [Enumeration][n25a] · [Expanded clock intervals][n25b]

**N28.** Take the four heavy N25 configurations selected at $1/1024$. Extend each by a chain $b\prec e\prec c\prec d$, with $w_e=0$, $w_c,w_d>0$ and $d$ terminal. The old boundary intervals, link couplings and apparatus corrections are retained. The additional radius of the old interior clock intervals is $1/1024$. For each starting configuration, 300 nested triples of allowed old past sets determine the attachments. An initial calculation excluded 1,142 of the 1,200. The other 58 split as 15, 21, 22 and 0 across the four starts. Current-balance certificates exclude every one of these 58. [First N28 calculation][n27] · [Certificates for the remaining cases][n28]

![Two N28 extensions of the same heavy starting preparation. Only the labelled events are shown. Arrows indicate causal precedence and their lengths have no metric meaning. Filled circles carry positive weight, open circles zero weight. A shows the common pattern of the excluded chains, B the constructed stationary extension with five empty receivers.](extension-comparison.png)

## How a certificate excludes a continuum of assignments

Assign an integer multiplier $\phi_i$ to each free clock and set it to zero on the boundary. Collecting the two endpoint contributions of each ordered pair gives

$$
\sum_i\phi_i G_i=\sum_{i\prec j}(\phi_i-\phi_j)k_{ij}w_j(Y_j-Y_i).
$$

Each remaining case $z$ uses a multiplier vector $\phi_z$ from a register of nine witnesses. Necessary density, clock and order conditions give rational lower bounds for the three new time gaps. Subtract those bounds and call the nonnegative remainders $z_1,z_2,z_3$. In the resulting weighted balance, five products of gap remainders and positive end weights occur. Their coefficients and the coefficients of the variable weights have nonnegative lower bounds throughout the admissible region. The fixed boundary-weight contribution has a strictly positive lower bound $C_{0,z}$. Any assignment satisfying the necessary side conditions must therefore obey

$$
\max_{i\in U}|G_i|\ge C_{0,z}/\|\phi_z\|_1>0 .
$$

Stationarity requires every free $G_i$ to vanish. The checker evaluates the bound from the clock equations and from the ordered pairs, giving 116 exact rational bounds on the 58 cases. The smallest is approximately 0.000248646139 in raw current units. Its quantitative scope is the 58 residual cases under the stated side conditions. Numerical optimization helped find the witnesses. Verifying them requires only their archived integer entries and rational arithmetic. [Case register, derivation and checker][cert]

## A stationary extension and its restriction

Start from either certified N23 state. Append any finite number $r\ge1$ of mutually incomparable maximal receivers. Each has as its past event 21 and all strict predecessors of 21. Give each weight zero and clock $(7Y_3+9Y_7)/16$. No new receiver lies between two old sites, so each old interval retains its layer coefficient. Every new current ends at a zero weight. The one-sided density derivative at each receiver exceeds 12.4125 on the heavy branch and 11.1208 on the light branch throughout the checked parameter rectangle.

Five receivers thus give a stationary N28 state. Its 211 strict relations comprise the 161 old relations and ten new pairs per receiver. Write $E_r$ for this extension. On its image, forgetting the receivers defines a restriction $R_r$ with $R_rE_r=\mathrm{id}$. Removing them in stages recovers the same old fields regardless of the order of removal. This defines a compatible family of fields on growing orders. For an arbitrary refinement, old layer coefficients can change, so a field restriction needs its own proof. A four-dimensional Lorentzian limit and the Einstein–dust equations require additional geometric and dynamical arguments. [Extension and restriction proof][stat] · [Causal set theory review][surya]

## Reproducing the calculation

Download the offline N28 package pinned to the source revision and extract it. Python 3.10 or later and its standard library suffice. In the extracted directory, the first command checks the included file manifest. The second recomputes the certificates, including their archived precursor calculations. An internal replay on 3 December 2026 reproduced the archived registers byte for byte. The two forms of the current balance share input data and provide an internal cross-check. [Offline package][zip]

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py --mit-vorlauf
```

## Boundary response and a further test

A separate calculation changes the coupling at the boundary clock of event 2. A clock-only boundary law calibrated on the heavy preparation predicts a current of 0.757196 for the light preparation. The fields of the light preparation give 2.172304. With the heavy clocks clamped, scaling all four late boundary weights to one quarter instead gives a prediction of 1.8924545211. A fresh solution of all 26 stationary equations agrees within $2\times10^{-9}$ raw current units. After the change to the boundary drive, two necessary density equations exclude all 300 chains from the fourth heavy start within the tested interior clock ranges. [Boundary current and weight scaling][rand]

One further test would distinguish proportional scaling from redistribution. Fix the clocks, early boundary weights, couplings and total late weight. Specify two different positive profiles for the four late weights in advance. On the same continued solution branch, enclose the current for each profile and compute a certified interval for their difference. Exclusion of zero would rule out a response depending only on that total under the fixed conditions. An interval containing zero leaves this comparison inconclusive. This is a proposed experiment within the finite model.

## The physical collapse comparison

**Classical targets.** At a common initial radius $R_0=10$ in units with $G=c=1$ and dust proper time $T^*=5\sqrt{5}/6$, the marginally bound collapse solution gives a radius of 9.578868 for $M=1/4$ and 8.254818 for $M=4$. The constraint for this branch fixes the initial velocity for each mass. The difference $\Delta R=R_4-R_{1/4}$ is approximately −1.324050. The nearest edges of the two 5% tolerance bands are about 0.432365 radius units apart. A single radius shared by both masses must miss at least one target. [Classical calculation and tolerance bands][p3contrast]

**What the discrete data determine.** Fix the tested history weights and the same positive norm form. Two algebraic assignments of the radius are positive and decrease monotonically. For each mass, both match the classical initial radius and its first two time derivatives. At the target time, however, the first gives $\Delta R=-505/384$ and the second gives $\Delta R=+95/384$. This sign reversal proves that the tested structural and initial data leave even the sign of the radius difference undetermined. The assignments are mathematical counterexamples. A physical prediction requires a radius observable justified by the coupled dynamics. [Exact counterexamples, section 4][p3contrast]

**Physical test.** On each independently mass-calibrated preparation, the outermost comoving dust shell must be identified at the calibrated proper-time cut $T^*$. Its intrinsic area $A$ gives the areal radius $R_A=\sqrt{A/(4\pi)}$. The pilot compares the two masses at four sampling-density levels, 1, 2, 4 and 8, with an error budget over the admissible weights. P3 is on **HOLD**. The eight physical pilot radii and all 60 checkpoints are **NOT_RUN**. [Two-mass pilot][pilot] · [Mass calibration][mass] · [Comoving surface and clock calibration][area]

## Sources and verification

CST-DUST, X6 Spectral Astrolabium. Methods paper dated 3 December 2026. AI-assisted drafting and internal verification. External replication and peer review of this manuscript remain open.

- J. R. Oppenheimer & H. Snyder (1939). [On Continued Gravitational Contraction][os]. *Physical Review* **56**, 455–459.
- S. Surya (2019). [The causal set approach to quantum gravity][surya]. *Living Reviews in Relativity* **22**, 5.
- CST-DUST. [Versioned research data and checkers](https://github.com/thomasmgfeller/x6-spectral-astrolabium/releases/tag/cst-dust-research-2026-12-02-v0.2). Examined source revision [`e82b46fd1e33`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e82b46fd1e33053133456be1708a47a1e685fcd8).

[n25a]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/n25_seitliche_anbindung_v0_1/Herleitung.md
[n25b]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/n25_dichte_und_uhrbilanz_v0_1/README.md
[n27]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/439
[n28]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/n28_gemeinsame_uhrbilanz_v0_1/Herleitung.md
[cert]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/n28_gemeinsame_uhrbilanz_v0_1
[stat]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/reports/CST-DUST-Stationaritaet.md
[surya]: https://doi.org/10.1007/s41114-019-0023-1
[zip]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/packages/CST-DUST-N28-Gemeinsame-Uhrbilanz-Pruefpaket.zip
[rand]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/y2_randantwort_v0_1/README.md
[mass]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/434
[area]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/435
[pilot]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/leitartikel_arealradius_und_zwei_massen_pilot_v0_1/README.md
[lab]: https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/staubball/index.html?lang=en
[os]: https://doi.org/10.1103/PhysRev.56.455
[n23]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/n23_stationaere_sonde_mit_zwei_links_v0_1/README.md
[device]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e82b46fd1e33053133456be1708a47a1e685fcd8/research/rax_cqg/dust_collapse/y2_randantwort_v0_1/original/modell.py

[p3contrast]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9c5dcba726917f07427d002cc46b356f5948e01f/research/rax_cqg/dust_collapse/early_areal_radius_two_masses_v0_1/README.md
