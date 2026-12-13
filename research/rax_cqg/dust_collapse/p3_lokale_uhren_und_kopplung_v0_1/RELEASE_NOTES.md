# Local Clock Observables and Non-Uniqueness of Stationary Solutions in Finite Causal-Set Dust Models — A Reproducible Study of N25 and N26

**Thomas Gfeller · X6 Spectral Astrolabium · CST-DUST 2.4.1 and 2.4.2 · 11 December 2026**

Can a local observer determine the sign of the lateral current balance when the stationary solution is ambiguous? We study two finite causal orders with 25 and 26 events. A label-independent rule uses the order of ten events, eight clock readings and a specified coupling. We vary the coupling across ten settings for 32 configurations. Rational contraction bounds certify 480 admissible solutions across 256 of the 320 cases. In 224 cases, two distinct solutions share the same order, boundary data and coupling. Exactly one member of each certified pair lies inside the prescribed clock window. At λ = 0, an analytical argument excludes admissible solutions for all 32 configurations in the specified sector. Another 32 cases remain open. With matched calibration the local rule recovers the sign for all 480 solutions. The readings come from global boundary-value problems. Physical clock transmission, branch selection and independent mass calibration remain open.

## Evidence and limitations

The 320 rows describe a fixed grid of two orders, two preparations, eight terminal weights and ten coupling settings. The second search was exploratory. The certified solutions give a lower bound on multiplicity. The 32 remaining unresolved cases carry no exclusion claim. The clock window is a modelling choice. These internal, AI-assisted checks leave blind transfer and external replication outstanding.

**P3 remains on hold.** Eight pilot radii and 60 checkpoints remain untested.

## Reproduce the study

1. Download `X6_Uhren_und_Kopplung_Pruefpaket.zip` from the release assets. In a full source archive the same file is under `research/rax_cqg/dust_collapse/p3_lokale_uhren_und_kopplung_v0_1/`.
2. Check the ZIP against `SHA256SUMS` before extraction. Its SHA-256 is `e77b04283d0deb26ef50f2656149ac72e204c5a3b38bcc430962aba9fb111101`.
3. Extract the package and run `python3 -B verify.py --full` inside `X6_Uhren_und_Kopplung` with Python 3.12, using the standard library. Keep assertions enabled. The command checks 31 file hashes and repeats the numerical searches offline.

[Original German report](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5a82892510baa9da352eee1e07a9dd2397b0a31d/research/rax_cqg/dust_collapse/p3_lokale_uhren_und_kopplung_v0_1/X6_Uhren_und_Kopplung.html) · [320 cases](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5a82892510baa9da352eee1e07a9dd2397b0a31d/research/rax_cqg/dust_collapse/p3_lokale_uhren_und_kopplung_v0_1/X6_Kopplungsraster.csv) · [Proof for λ = 0](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5a82892510baa9da352eee1e07a9dd2397b0a31d/research/rax_cqg/dust_collapse/p3_lokale_uhren_und_kopplung_v0_1/ausschluss.md) · [Source revision](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/5a82892510baa9da352eee1e07a9dd2397b0a31d)

The previous eleven-study series has separate records for its [software](https://doi.org/10.5281/zenodo.25061313) and [data](https://doi.org/10.5281/zenodo.25063022). Those identifiers refer to the earlier work. This release contains the complete local clock package in the source tree.

Original contributions are covered by Apache-2.0 as described in LICENSE_SCOPE.md. Third-party terms remain in force.
