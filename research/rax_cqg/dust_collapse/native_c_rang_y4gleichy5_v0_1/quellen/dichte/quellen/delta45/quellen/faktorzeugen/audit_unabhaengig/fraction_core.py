"""Independent exact arithmetic and source checks; imports no main implementation."""
from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import re
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required; Python -O is unsupported.')
sys.dont_write_bytecode = True

MAX_MONOMIALS = 200000
SOURCE_COMMIT = '199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf'
SOURCE_MANIFEST_PIN = 'f3d5503342a20fd9d961d5ac8090b3b065d48ced05fef3b87ca22aa197cbed4a'
SOURCE_PINS = {
    'Abhaengigkeitsregister.json': '6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938',
    'Eingabenregister.json': '7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5',
    'Zeugen_Intervallregister.json': '0829ea43a735416f78ece70f4324d03328da9198ff008af9e2532a721a5fa952',
    'Anschlussvertrag.md': '1f6e9b0186ab8caf7ad16a0c4950e1597ef929d224b9ade44c16914c065afd81',
}
WITNESS_PINS = {
    'N25': '913daf17fa59293b2a7759697debbd933b466588b59b3cfc184abd00173d33fe',
    'N26': 'e53eaaafe8ab467d3f36a385631f48d72b17063955639a81d5bbb3e520a912be',
}
VARIABLES = ['W', 'y10', 'y11', 'y12', 'y14', 'y4', 'y5', 'y6', 'y7', 'y8', 'y9']
CASE_ORDER = [f'N{n}_{side}_{m}' for n in (25, 26) for side in ('heavy', 'light') for m in range(20, 28)]


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def relpath(name):
    assert isinstance(name, str) and name
    p = Path(name)
    assert not p.is_absolute() and '..' not in p.parts and p.as_posix() == name
    assert not any(c in name for c in '\r\n\\')
    return p


def rational(value):
    assert isinstance(value, str), value
    v = Fraction(value)
    assert str(v) == value, ('Noncanonical rational', value)
    return v


def source_check(root):
    source = root / 'quellen' / 'vorstudie'
    manifest = source / 'SHA256SUMS'
    assert digest(manifest) == SOURCE_MANIFEST_PIN, 'Source manifest differs from the published sealed study'
    lines = manifest.read_text().splitlines()
    entries = {}
    for line in lines:
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert match, line
        value, name = match.groups()
        relpath(name)
        assert name not in entries
        entries[name] = value
    files = {}
    for path in source.rglob('*'):
        assert not path.is_symlink()
        if path.is_file():
            name = path.relative_to(source).as_posix()
            assert '__pycache__' not in path.parts and path.suffix not in ('.pyc', '.pyo')
            files[name] = path
    assert len(files) == 252 and len(entries) == 251
    assert set(files) == set(entries) | {'SHA256SUMS'}
    for name, expected in entries.items():
        assert digest(files[name]) == expected, name
    for name, expected in SOURCE_PINS.items():
        assert digest(source / name) == expected, name
    return source, {'source_files': 252, 'source_manifest_entries': 251,
                    'source_manifest_sha256': digest(manifest),
                    'pinned_input_files': dict(SOURCE_PINS), 'execution_status': 'PASS'}


def seal_check(root, name, required=()):
    seal = read_json(root / name)
    assert isinstance(seal.get('files'), dict) and seal['files']
    assert set(required) <= set(seal['files']), ('Unbound required files', sorted(set(required) - set(seal['files'])))
    for rel, expected in seal['files'].items():
        path = root / relpath(rel)
        assert path.is_file() and not path.is_symlink(), rel
        assert digest(path) == expected, ('Broken seal', name, rel)
    assert seal['plan_sha256'] == digest(root / 'Pruefplan.md')
    return seal


def from_terms(terms, variables, *, integral=False):
    assert variables == sorted(set(variables)) and variables == VARIABLES
    assert isinstance(terms, list) and 0 < len(terms) <= MAX_MONOMIALS
    result = {}
    previous = None
    for term in terms:
        assert set(term) == {'coefficient', 'exponents'}
        powers = term['exponents']
        assert isinstance(powers, list) and len(powers) == len(variables)
        assert all(type(p) is int and p >= 0 for p in powers)
        exponent = tuple(powers)
        assert previous is None or previous < exponent, 'Term order must be full-vector lexicographic'
        previous = exponent
        coefficient = rational(term['coefficient'])
        assert coefficient and (not integral or coefficient.denominator == 1)
        result[exponent] = coefficient
    return result


def from_old_terms(terms, variables):
    assert variables == VARIABLES
    result = {}
    for term in terms:
        assert set(term) == {'coefficient', 'powers'}
        powers = term['powers']
        assert powers == sorted(powers)
        assert len({x[0] for x in powers}) == len(powers)
        vector = [0] * len(variables)
        for name, exponent in powers:
            assert name in variables and type(exponent) is int and exponent > 0
            vector[variables.index(name)] = exponent
        coefficient = rational(term['coefficient'])
        key = tuple(vector)
        assert coefficient and key not in result
        result[key] = coefficient
    assert 0 < len(result) <= MAX_MONOMIALS
    return result


def terms(poly):
    return [{'coefficient': str(poly[exp]), 'exponents': list(exp)} for exp in sorted(poly)]


def factor_key(poly):
    return tuple((exp, int(poly[exp])) for exp in sorted(poly))


def multiply(left, right):
    assert left and right
    result = {}
    peak = 0
    for ea in sorted(left):
        for eb in sorted(right):
            exponent = tuple(a + b for a, b in zip(ea, eb))
            coefficient = result.get(exponent, Fraction(0)) + left[ea] * right[eb]
            if coefficient:
                result[exponent] = coefficient
            else:
                result.pop(exponent, None)
            peak = max(peak, len(result))
            assert peak <= MAX_MONOMIALS, 'Explicit polynomial exceeded the fixed monomial budget'
    assert result, 'Nonzero polynomials over Q must have nonzero product'
    return result, peak


def primitive(poly):
    denominators = [x.denominator for x in poly.values()]
    lcm = 1
    for d in denominators:
        lcm = lcm // gcd(lcm, d) * d
    integers = {e: int(c * lcm) for e, c in poly.items()}
    content = 0
    for value in integers.values():
        content = gcd(content, abs(value))
    assert content > 0
    sign = 1 if integers[max(integers)] > 0 else -1
    canonical = {e: Fraction(sign * value // content) for e, value in integers.items()}
    scalar = Fraction(sign * content, lcm)
    assert {e: c * scalar for e, c in canonical.items()} == poly
    return canonical, scalar, lcm, content, sign


def interval(value):
    assert isinstance(value, list) and len(value) == 2
    lo, hi = (rational(v) for v in value)
    assert lo <= hi
    return lo, hi


def bounds(value):
    lo, hi = value
    assert lo <= hi
    return [str(lo), str(hi)]


def add_bounds(left, right):
    return left[0] + right[0], left[1] + right[1]


def mul_bounds(left, right):
    four = [a * b for a in left for b in right]
    return min(four), max(four)


def pow_bounds(value, exponent):
    assert type(exponent) is int and exponent >= 0
    lo, hi = value
    assert lo <= hi
    if exponent == 0:
        return Fraction(1), Fraction(1)
    if exponent % 2:
        return lo ** exponent, hi ** exponent
    upper = max(lo ** exponent, hi ** exponent)
    lower = Fraction(0) if lo <= 0 <= hi else min(lo ** exponent, hi ** exponent)
    return lower, upper


def interval_controls():
    checks = [
        (pow_bounds((Fraction(-2), Fraction(1)), 2), (Fraction(0), Fraction(4))),
        (pow_bounds((Fraction(-3), Fraction(-1)), 3), (Fraction(-27), Fraction(-1))),
        (pow_bounds((Fraction(-3), Fraction(-1)), 2), (Fraction(1), Fraction(9))),
        (pow_bounds((Fraction(0), Fraction(0)), 0), (Fraction(1), Fraction(1))),
        (mul_bounds((Fraction(-2), Fraction(3)), (Fraction(-5), Fraction(-4))), (Fraction(-15), Fraction(10))),
        (mul_bounds((Fraction(0), Fraction(0)), (Fraction(-9), Fraction(7))), (Fraction(0), Fraction(0))),
        (add_bounds((Fraction(-1, 3), Fraction(1, 7)), (Fraction(1, 6), Fraction(2, 7))), (Fraction(-1, 6), Fraction(3, 7))),
    ]
    assert all(actual == expected for actual, expected in checks)
    return {'execution_status': 'PASS', 'exact_rational_controls': len(checks)}


def emit_or_check(root, target, value, write):
    path = root / relpath(target)
    raw = encoded(value)
    if write:
        assert not (root / 'SHA256SUMS').exists(), 'A sealed package is read-only'
        assert not path.exists(), 'First output must not overwrite a prior result'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
    else:
        assert path.read_bytes() == raw, ('Independent replay differs', target)
    return sha256(raw).hexdigest()
