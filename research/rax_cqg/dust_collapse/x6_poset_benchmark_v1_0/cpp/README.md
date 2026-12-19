# Unsigned subtraction in the local 3D and 4D action

In [`calcAction` at 25f6f09](https://github.com/wjcunningham7/causets/blob/25f6f090f12da79f59c44b93738d90c2b0217c22/inc/Operations.h#L1157-L1217), the local branches at lines 1207 and 1209 evaluate the difference between the event count and link count in unsigned 64-bit arithmetic. For valid inputs this concerns ε = 1, dimensions 3 and 4, and more links than events. Small size alone does not determine exposure.

## Reproduction and proposed change

Let H = (N, N₀, N₁, …), where Nₖ counts comparable pairs with exactly k elements strictly between them. N₀ counts links. The [histogram builder](https://github.com/wjcunningham7/causets/blob/25f6f090f12da79f59c44b93738d90c2b0217c22/src/Measurements.cu#L1928-L1968) and [Markov-chain routine](https://github.com/wjcunningham7/causets/blob/25f6f090f12da79f59c44b93738d90c2b0217c22/inc/MarkovChain.h#L53-L90) use this convention. The [option parser](https://github.com/wjcunningham7/causets/blob/25f6f090f12da79f59c44b93738d90c2b0217c22/src/Causet.cu#L426-L430) accepts ε = 1.

| Case | First five entries of H | Signed difference | 3D bracket | 4D bracket |
|---|---|---:|---:|---:|
| X6 N25 | 25, 40, 29, 27, 29 | −15 | 177/8 | 46 |
| X6 N26 | 26, 45, 27, 32, 30 | −19 | 1/8 | −48 |
| Two layers, sizes 2 and 3, all cross links | 5, 6, 0, 0, 0 | −1 | −1 | −1 |

The exact checks use 8B₃ = 8N − 8N₀ + 27N₁ − 18N₂ and B₄ = N − N₀ + 9N₁ − 16N₂ + 8N₃. The 4D function returns 4B₄/√6. On both X6 inputs the unmodified isolated function returned approximately 3.01234 × 10¹⁹ in 4D. After correction the respective results were 75.11768544535 and −78.38367176906.

By [C++ arithmetic rules](https://eel.is/c++draft/expr.add) the first subtraction already yields a [modular result](https://eel.is/c++draft/basic.fundamental), 2⁶⁴ − 15 or 2⁶⁴ − 19. Later floating-point operations can round both to the same value. Casting the result afterwards is too late.

Compute the unsigned magnitude in descending order, convert to the working floating-point type, then restore the sign. For example, with `uint64_t n, links` use

```cpp
const double delta = n >= links
    ? static_cast<double>(n - links)
    : -static_cast<double>(links - n);
```

Use this value for the first difference in both local branches. This avoids unsigned wraparound and a narrowing signed-integer cast. Large integer magnitudes can still round in `double`. For independent verification keep the brackets in exact integer or rational arithmetic until normalization.

## Running the tests

Use Python 3.9+ and a C++17 compiler named `c++` or specified in `CXX`. The script uses the Python standard library and makes no network requests.

```sh
python3 check_action.py
python3 check_action.py --header /path/to/causets/inc/Operations.h --matrices ../x6
python3 check_action.py --header /path/to/causets/inc/Operations.h --output Operations.fixed.h
```

Run these commands from the cpp directory. The first command tests the unsigned difference and its replacement independently. The second recompiles the isolated function twice, with and without the correction. The optional `--matrices` flag reconstructs both full histograms from headerless strict relation matrices `N25_C.csv` and `N26_C.csv`. The last command writes a **new local file** only after successful tests. Existing paths are never overwritten. The input header must have SHA-256 `013d7b7a19e8b39aee96051209ed67ad94a083be0fe44447278b37449d2c3e97`. No upstream header is distributed here. See the [upstream licence](https://github.com/wjcunningham7/causets/blob/25f6f090f12da79f59c44b93738d90c2b0217c22/doc/LICENSE.md).

The test enumerates all transitive subsets of i < j on five and six events, giving 357 and 4,824 naturally labelled orders. With the two X6 cases and two additional layered orders there are 5,185 cases. In 396 cases N₀ > N. These counts retain repeated histograms and isomorphic orders. They do not estimate prevalence in simulations.

In the isolated function test, the two local outputs changed exactly on those 396 cases. The corrected outputs matched signed integer brackets after normalization to absolute error at most 10⁻¹² × (1 + |expected|). The corresponding values in dimensions 2 and 5 and at ε = 0.5 in all four dimensions were unchanged. Those controls test regression only. The harness supplies standard math substitutes for gamma and squaring. It does not build the full application, establish physical validity, identify affected published results or establish usage by other groups. See [test-log.txt](test-log.txt) for the recorded run.
