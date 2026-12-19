#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Audit the N-minus-links term in a pinned calcAction. No network access."""
import argparse
import csv
import hashlib
import itertools
import os
from pathlib import Path
import subprocess
import tempfile

PIN = "013d7b7a19e8b39aee96051209ed67ad94a083be0fe44447278b37449d2c3e97"
# The helper takes the difference of ordered unsigned magnitudes. Conversion
# before unary minus is essential. Existing subsequent arithmetic uses double.
FIX = """
        const double n_minus_links = cardinalities[0] >= cardinalities[1]
            ? static_cast<double>(cardinalities[0] - cardinalities[1])
            : -static_cast<double>(cardinalities[1] - cardinalities[0]);
"""


def corrected(source):
    if hashlib.sha256(source).hexdigest() != PIN:
        raise ValueError("Header differs from the pinned upstream file. Refusing to compile or edit.")
    lines = source.splitlines(keepends=True)
    # Verify line anchors against the exact bytes and change just the local block.
    lhs = b"cardinalities[0] - cardinalities[1]"
    for index in (1206, 1208):
        if lines[index].count(lhs) != 1:
            raise ValueError("Unexpected local term")
        lines[index] = lines[index].replace(lhs, b"n_minus_links")
    lines[1203] = FIX.encode() + lines[1203]
    return lines


def histograms(n):
    """All strict transitive subsets of i<j, retaining linear labels."""
    pairs = tuple(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        edges = {(i, j) for b, (i, j) in enumerate(pairs) if mask & (1 << b)}
        if any((i, k) not in edges for i, j in edges for k in range(j+1, n)
               if (j, k) in edges):
            continue
        h = [n] + [0] * (n-1)
        for i, j in edges:
            inner = sum((i, k) in edges and (k, j) in edges for k in range(i+1, j))
            h[1+inner] += 1
        yield tuple(h)


X6 = (
    # Complete interval histograms from the strict X6 relations.
    (25, 40, 29, 27, 29, 16, 12, 8, 5, 4, 3, 2, 1, 1, 2, 3, 2, 1, 2, 1, 1, 1, 0, 0, 0),
    (26, 45, 27, 32, 30, 17, 14, 8, 5, 5, 2, 4, 0, 2, 3, 2, 3, 1, 2, 1, 1, 1, 0, 0, 0, 0),
)


def from_csv(path, n):
    """Count open intervals independently in a supplied strict order matrix."""
    with path.open(encoding="utf-8", newline="") as f:
        a = [[int(x) for x in row] for row in csv.reader(f)]
    if (len(a) != n or any(len(row) != n for row in a)
            or any(x not in (0, 1) for row in a for x in row)
            or any(a[i][i] for i in range(n))):
        raise ValueError("Expected a strict binary relation of the indicated size")
    h = [n] + [0] * (n-1)
    for i, j in itertools.product(range(n), repeat=2):
        m = sum(a[i][k] * a[k][j] for k in range(n))
        if a[i][j]:
            h[m+1] += 1
        elif m:
            raise ValueError("Relation is not transitive")
    return tuple(h)


def cases():
    yield from X6
    for n, count in [(5, 357), (6, 4824)]:
        all_h = list(histograms(n))
        if len(all_h) != count:
            raise ArithmeticError("Unexpected number of naturally labelled posets")
        print(f"N={n}: {count} labelled orders, {sum(h[1] > n for h in all_h)} with more links than events.")
        yield from all_h
    # Two antichains with every lower event below every upper event.
    yield (10, 25) + (0,)*8
    # Four layers 1,3,3,1. Positive 4D bracket despite the negative prefix.
    yield (8, 15, 0, 0, 6, 0, 0, 1)


PRELUDE = r"""
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;
#define DEBUG 1
#define GAMMA(x) std::tgamma(x)
#define POW2(x) ((x)*(x))
#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif
static_assert(numeric_limits<uint64_t>::digits == 64, "need 64-bit counters");
static_assert(numeric_limits<decltype(uint64_t{} - uint64_t{})>::is_signed == false,
              "this platform promotes counters to signed integers");
"""
CHECK = r"""
int main() {
    int n, wrong = 0, rows = 0;
    cout << setprecision(17);
    while (cin >> n) {
        vector<uint64_t> h(n);
        h[0] = n;
        for (int j = 1; j < n; ++j) if (!(cin >> h[j])) return 10;
        long long ref3, ref4;
        if (!(cin >> ref3 >> ref4)) return 11;
        auto cardinalities = h.data();
        const uint64_t legacy = h[0] - h[1];
        const long long exact = n - static_cast<long long>(h[1]);
        if (n_minus_links != exact || (legacy != n_minus_links) != (exact < 0)) return 12;
        ++rows;
        wrong += (exact < 0);
        if (n >= 10) {
            cout << "N=" << n << ", links=" << h[1] << ": unsigned=" << legacy << ", corrected=" << n_minus_links << '\n';
        }
#ifdef ORIGINAL
        for (int d = 2; d <= 5; ++d) {
            const double prev = pristine::calcAction(h.data(),d,1.);
            const double next = repaired::calcAction(h.data(),d,1.);
            if (pristine::calcAction(h.data(),d,.5) != repaired::calcAction(h.data(),d,.5))
                return 13;
            if (d == 2 || d == 5) {
                if (prev != next) return 14;
                continue;
            }
            const double f3 = pow(M_PI/(3*sqrt(2.)),2./3.)/tgamma(5./3.);
            const double expected = d == 3 ? f3 * (ref3 / 8.) : 4/sqrt(6.) * ref4;
            if (!(abs(next - expected) <= 1.e-12 * (1 + abs(expected)))) return 15;
            if ((prev != next) != (exact < 0)) return 16;
            if (n >= 10)
                cout << "N=" << n << ", d=" << d << ": before=" << prev << ", after=" << next << '\n';
        }
#endif
    }
    if (!cin.eof() || !rows || !wrong) return 17;
    cout << "PASS: " << rows << " histograms including multiplicities, " << wrong
         << " negative differences.\n";
}
"""


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--header", type=Path, help="existing inc/Operations.h at the pinned revision")
    parser.add_argument("--output", type=Path, help="write a NEW corrected local header after tests")
    parser.add_argument("--matrices", type=Path, help="directory containing N25_C.csv and N26_C.csv")
    args = parser.parse_args()
    if args.matrices:
        for h in X6:
            n = h[0]
            if from_csv(args.matrices / f"N{n}_C.csv", n) != h:
                raise ValueError(f"Histogram mismatch for N={n}")
            print(f"PASS: N={n} full interval histogram from CSV.")
    if args.output and not args.header:
        parser.error("--output requires --header")
    text = PRELUDE
    if args.header:
        source = args.header.read_bytes()
        modified = corrected(source)
        print(f"Pinned header verified: {PIN}")
        text += "#define ORIGINAL 1\n"
        for ns, lines in [("pristine", source.splitlines(keepends=True)), ("repaired", modified)]:
            # Extract only the original complete inline function, without its dependency tree.
            text += "namespace " + ns + " {\n" + b"".join(lines[1156:1217]).decode() + "\n}\n"
    else:
        print("Standalone arithmetic test. No third-party source compiled.")
    text += CHECK.replace("        const uint64_t legacy", FIX + "        const uint64_t legacy")
    rows = []
    for h in cases():
        if len(h) != h[0]:
            raise ValueError("Histogram length mismatch")
        n, links, one, two, three = h[:5]
        # Independent exact integer oracles before irrational normalization.
        b3_times_8 = 8*n - 8*links + 27*one - 18*two
        b4 = n - links + 9*one - 16*two + 8*three
        rows.append(" ".join(map(str, (*h, b3_times_8, b4))))
    with tempfile.TemporaryDirectory() as tmp:
        code = Path(tmp) / "test.cpp"
        exe = Path(tmp) / "test"
        code.write_text(text, encoding="utf-8")
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O2", "-Wall",
                        "-Wextra", "-pedantic", str(code), "-o", str(exe)], check=True)
        result = subprocess.run([str(exe)], input="\n".join(rows)+"\n",
                                text=True, stdout=subprocess.PIPE, check=True)
        print(result.stdout, end="")
    if args.header:
        print("PASS: isolated calcAction, local d=3,4 vs signed oracle, controls d=2,5 and epsilon=0.5.")
    if args.output:
        with args.output.open("xb") as out:
            out.write(b"".join(modified))
        print("New local header written. Input unchanged.")


if __name__ == "__main__":
    run()
