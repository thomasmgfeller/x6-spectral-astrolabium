# X6 Poset Benchmark 1.0

**Two finite orders, two boundary problems, 68 coordinates certified to 72 decimal places.** This offline benchmark lets a solver author test interval counts, signed action arithmetic, preservation of marked symmetries and loss of floating-point accuracy. The two verified roots are real. One time in each is provably irrational.

| Case | Relations | Links | 4D BDG bracket | Unknowns | Bare / marked group orders |
|---|---:|---:|---:|---:|---:|
| [N25](inputs/N25.json) | 190 | 40 | 46 | 33 | 4 / 2 |
| [N26](inputs/N26.json) | 205 | 45 | −48 | 35 | 8 / 4 |

## Reproduce

Run in this directory after extracting the ZIP. The default needs just Python 3.10+ and no network.

```sh
python3 -IBS verify.py
python3 -IBS compare.py --example 25 > candidate.json
python3 -IBS compare.py candidate.json --atol 5e-73
```

The first command checks SHA-256, reconstructs both orders, proves the two local bounds with rational arithmetic, reproduces [reference.json](reference.json) byte for byte and runs Python controls. The second creates an example at the published centre. The third reports `WITHIN` for that example. [Use your own solver output](comparison.md) to get bounds on maximum absolute error. Overlapping bounds produce `UNRESOLVED`.

Optional checks can be combined.

```sh
python3 -IBS verify.py --binary64
python3 -IBS verify.py --cpp
python3 -IBS verify.py --header /path/to/causets/inc/Operations.h
python3 -IBS verify.py --lean
```

* [Numerical experiment](stability.py) compares equivalent formulas for event 16 on binary64.
* [C++ note and correction](cpp/README.md) covers the local 3D and 4D unsigned subtraction. The C++17 controls run standalone. A user-supplied, SHA-256-pinned header enables the before/after check. The upstream implementation is absent from this distribution.
* [Three questions for growth rules](formal/README.md) links six checked [Lean 4.24.0 lemmas](formal/NoGo.lean), the axiom report and finite controls. Lean is optional. `NOT_RUN` describes a skipped step in a particular invocation.

## Use the data

1. Start with [inputs](inputs) and [x6](x6). These directories contain the two solver tasks without the solutions. Each input refers to headerless strict relation and link matrices. The index file maps zero-based topological rows and columns to archive event IDs. See [equations and proof](PROOF.md).
2. Use exact parsing for quoted rational values. In the reference file, `center72` contains signed integer strings to multiply by 10⁻⁷² in `variables` order. The histogram starts at zero interior points. The field `radius` is the contraction cube radius. The tighter `error_upper_strict` bounds every distance from the centre.
3. Test the swaps of events 4 and 5 in each case and of 23 and 24 in N26. Events 17 and 20 are interchangeable in the bare order only. Their held times differ by less than one binary64 unit in the last place.

The two model-specific reaction triples differ. Local uniqueness applies inside a separate radius-10⁻²⁸ cube for each prescribed triple. Physical stability, a common initial state, a continuum limit and external replication remain open. The X6 P3 decision stays **HOLD**.

## Provenance and reuse

The [initial reaction study](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/425bf0c78bd2f9ba7f186e6c6b94879d673e3902/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung) supplies the two unchanged files in [p3](p3). Only the strict orders, the H row at 32 and the specified held weights are taken from the historical model. Its other legacy fixed entries belong to earlier problems. The present input exports specify all effective conditions. Never parse the archived centre integers as floats.

The [interface study](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/425bf0c78bd2f9ba7f186e6c6b94879d673e3902/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/pruefung/daten) supplies the six unchanged CSV files. The independent calculation here uses an analytic Jacobian and exact matrix inverse. The original implementation used central differences and a rounded rational test matrix. The two checks share the same data and model assumptions.

For the four-dimensional bracket convention see [Machet and Wang, Eq. (1.4)](https://arxiv.org/pdf/2007.13192). Existing [finite order catalogues](https://public.websites.umich.edu/jrs/archive.html) serve broader enumeration tasks. This release pairs two particular orders with field equations, solver inputs, precision bounds and executable checks. No priority or prevalence claim is made.

Project material is distributed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for attribution. For reproducible citation, record **Thomas Gfeller, X6 Spectral Astrolabium, X6 Poset Benchmark 1.0, 19 December 2026**, the Git revision and the SHA-256 of the downloaded ZIP. Compare with a trusted repository revision before running local code. The internal manifest detects changed files and provides no signature of authorship.
