# Three finite checks for a growth rule

**Lean 4.24.0 passed** for the six printed theorems in [NoGo.lean](NoGo.lean).
Only Init is imported. Three theorems have no axiom dependencies. The remaining
three use only propositional extensionality (`propext`). See the [log extract](lean-log.txt)
and [GitHub run](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/50536955002/job/155935901296).
The Python-only command reports the checks actually run in that invocation.
The formal results concern exact algebra over natural-number weights after
clearing denominators and a symmetry argument over abstract types.

Run from this directory with Python 3.9 or later.

```sh
python3 check_nogo.py
python3 check_nogo.py --lean
```

The second command additionally requires Lean on PATH. It prints the version,
treats Lean warnings as errors and requests an axiom report for every theorem.
It exits with status 2 when the executable is absent. For a Lean-only check run
`lean -DwarningAsError=true NoGo.lean`. Inspect the axiom reports before citing
the result. No external Lean package is needed.

## 1. Does removing spectators change the odds of the same two births?

Identify two transitions from one parent, their down-closed precursor sets and
their union. Remove exactly the events outside that union. Match the two births
again in this reduced parent. Use the same conventions for labels and
multiplicities. Check the four weights are positive and have a common
normalizer within each parent. Compare the cross-products exactly. One
mismatch refutes the positive ratio condition for this rule. A single match
does not prove global consistency. Transitions of zero weight require a
separate analysis under [Varadarajan and Rideout, section II](https://arxiv.org/pdf/gr-qc/0504066).

The example uses 0 < 1 and an isolated spectator 2. The precursor sets are
{0,1} and {0}. All possible labelled down-sets receive positive weight. For a
down-set P the base weight is 2^|P|. Multiplying all weights by N+1 gives odds
2 in both parents. Multiplying only size-two weights by N+1 gives odds 8 in
the full parent and 6 after removal. The examples test ratios only.

See [Rideout and Sorkin, Eq. (2) and §4.4](https://arxiv.org/pdf/gr-qc/9904062).

## 2. Can a deterministic rule choose one arm equivariantly?

Specify the entire input including the history, marks and boundary conditions.
Exhibit a relabelling that fixes that input. If it moves every allowed output,
equivariance would require the chosen output to be fixed, a contradiction.
A mark established earlier may remove the symmetry. A tie, an orbit or a
symmetric probability distribution may be a valid fixed output.

In the finite control, swapping two input bits fixes 00 and 11 and interchanges
01 with 10. There are zero equivariant selectors into the two arms, three
selectors when abstaining is allowed, and two selectors into the arms when
the input domain contains only 01 and 10.

## 3. Does retaining only certain runs change a target proportion?

Specify the target population before filtering. For two positive class
masses a,b and retention probabilities r/D,s/D with common D > 0, compare
a/(a+b) with ar/(ar+bs). If any mass survives, equality holds precisely
when r=s. If no mass survives the second quantity is undefined. This argument
concerns the two class shares. Other observables can behave differently.
Deliberate conditioning changes the estimand. A Markov chain with rejected
moves also requires the correct treatment of holding times.

See [Rosenthal et al., Prop. 5](https://arxiv.org/pdf/1910.13316) for the
distinct jump-chain result.

No test here infers the hypotheses from third-party code, establishes a
defect in an external package or certifies a physical model.
