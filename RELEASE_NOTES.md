# X6 Poset Benchmark 1.0 — Certified local solutions for N25 and N26

**Thomas Gfeller · X6 Spectral Astrolabium · 19 December 2026**

Two finite causal orders with 25 and 26 events serve as reproducible boundary-value problems for numerical solvers. Exact rational bounds establish one real solution in each specified cube of radius 10⁻²⁸ and certify all 68 free coordinates to 72 decimal places. The time at event 16 is irrational in both cases. The two problems have different prescribed initial reaction triples. Uniqueness is local to the respective cubes. The benchmark also tests symmetries, floating-point cancellation and signed interval-count arithmetic.

This compact release contains the original reproduction ZIP, the German report, strict order and link matrices, machine-readable solver inputs and reference values, a Python verifier, a C++ regression test with a proposed correction, and six conditional Lean 4 lemmas. It contains no third-party causets source file. The optional isolated-function comparison requires the user’s own copy of the specified header. The numerical certificates and the Lean lemmas are separate checks. No physical validation or independent external replication is claimed.

## Reproduce the benchmark

Unpack `X6_Poset_Benchmark_v1_0.zip` and run `python3 -IBS verify.py` inside the extracted folder using Python 3.10 or later. The standard run works offline. The compact GitHub and Zenodo source archives also carry the unpacked files, the German report and the release metadata. This tag contains only the benchmark and its documentation, exported from the [verified source revision](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/f9fad49b0fa7ad65976c23894b9201fdbd86d568/research/rax_cqg/dust_collapse/x6_poset_benchmark_v1_0).

* [Research report in German](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_poset_benchmark_v1_0/X6_Poset_Pruefbericht.html)
* [Equations and exact bounds](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/f9fad49b0fa7ad65976c23894b9201fdbd86d568/research/rax_cqg/dust_collapse/x6_poset_benchmark_v1_0/PROOF.md)
* [Signed subtraction and regression tests](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/f9fad49b0fa7ad65976c23894b9201fdbd86d568/research/rax_cqg/dust_collapse/x6_poset_benchmark_v1_0/cpp)
* [Growth-rule checklist and Lean proofs](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/f9fad49b0fa7ad65976c23894b9201fdbd86d568/research/rax_cqg/dust_collapse/x6_poset_benchmark_v1_0/formal)
* [Reproduction and browser checks](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/50538479647)

The file `ARCHIVE_SHA256SUMS` covers all files in this version apart from itself. The original ZIP has SHA-256 `4d506d568fd172ffa0d045edcc6b93b952b0e64fb0dc9df6a24485ad755164f2`. Project material is available under Apache-2.0. P3 remains on hold.
