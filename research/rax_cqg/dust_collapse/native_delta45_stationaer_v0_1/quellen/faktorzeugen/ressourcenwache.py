"""Conservative monitor of Python-visible polynomial containers.

This does not inspect the Python operand stack or C-internal temporaries.
It must not be described as a formal bound on unobserved temporaries.
No factorization is performed by this module or its synthetic controls.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import sys
import threading
import types


class MonomialBudgetExceeded(RuntimeError):
    """A monitored container exceeded the fixed conservative leaf budget."""


class PolynomialCoverageError(RuntimeError):
    """The fixed monitor cannot cover an encountered representation."""


class PolynomialBudget:
    """Monitor explicit sympy.polys Python checkpoint containers.

    Current frames and return values are checked at function boundaries.
    Active polynomial ancestors are additionally checked at the outermost
    Poly.factor_list return/exception boundary. Line tracing is disabled.
    Peaks inside function bodies are not a formally proven global bound.

    A complete frame-locals mapping is counted conservatively. Its nonzero
    scalar-leaf count bounds every contained explicit dense/sparse polynomial.
    Shared containers count once PER OCCURRENCE, not once per object, so aliases
    cannot hide monomial multiplicity. Cyclic containers and opaque polynomial
    representations cause a coverage error. For own explicit intermediate
    containers call observe(value, label) from the caller's implementation.
    """

    def __init__(self, limit=200000):
        if type(limit) is not int or limit <= 0:
            raise ValueError('Positive integer limit required')
        self.limit = limit
        self.maximum = 0
        self.maximum_label = None
        self.events = Counter()
        self.modules = set()
        self.explicit_observations = 0
        self.uninitialized_polynomial_observations = 0
        self.scalar_only_domain_events = Counter()
        self.active = False
        self.failure = None
        self.owner_thread = None
        self._old_thread_trace = None
        # Imports take place BEFORE installing tracing.
        from sympy import Basic, Poly, Rational
        from sympy.external.gmpy import GROUND_TYPES
        from sympy.external.pythonmpq import PythonMPQ
        from sympy.polys.polyclasses import DMP_Python
        from sympy.polys.domains.integerring import IntegerRing
        from sympy.polys.domains.rationalfield import RationalField
        self._Basic = Basic
        self._Poly = Poly
        self._Rational = Rational
        self._PythonMPQ = PythonMPQ
        self._DMP_Python = DMP_Python
        self._scalar_domains = (IntegerRing, RationalField)
        self.ground_types = GROUND_TYPES
        if GROUND_TYPES != 'python':
            raise PolynomialCoverageError('Only GROUND_TYPES=python is covered')

    @staticmethod
    def _watched(frame):
        module = frame.f_globals.get('__name__', '')
        return module == 'sympy.polys' or module.startswith('sympy.polys.')

    @staticmethod
    def _label(frame, suffix='locals'):
        return ':'.join((frame.f_globals.get('__name__', ''),
                         frame.f_code.co_name, str(frame.f_lineno), suffix))

    def _overflow(self, count, label):
        if count > self.maximum:
            self.maximum = count
            self.maximum_label = label
        if count > self.limit:
            self.failure = 'MONOMIAL_BUDGET_EXCEEDED'
            raise MonomialBudgetExceeded(
                f'Conservative nonzero-leaf budget {self.limit} exceeded '
                f'at {label}; at least {count} leaves observed')

    def _count(self, obj, memo, active, label):
        # Numeric leaves: zeros do not represent nonzero monomials.
        if obj is None:
            return 0
        if type(obj) is int or type(obj) is bool:
            return int(bool(obj))
        if isinstance(obj, (bool, int, Fraction, self._PythonMPQ)):
            return int(bool(obj))
        if isinstance(obj, self._Rational):
            return int(obj.p != 0)
        if isinstance(obj, (types.ModuleType, types.FunctionType,
                            types.BuiltinFunctionType, types.MethodType,
                            type, types.CodeType, types.FrameType)):
            return 0

        # Take only stored representations; do not call Poly.args/as_expr,
        # to_dict, degree or other methods which construct new polynomials.
        if type(obj) is list or type(obj) is tuple:
            children = obj
        elif isinstance(obj, dict):
            children = obj.values()
        elif isinstance(obj, self._Poly):
            try:
                rep = object.__getattribute__(obj, 'rep')
            except AttributeError:
                # A constructor may already expose its newly allocated object
                # before assigning rep. It contains no stored polynomial yet;
                # the constructor's rep argument remains separately monitored.
                self.uninitialized_polynomial_observations += 1
                return 0
            children = (rep,)
        elif isinstance(obj, self._DMP_Python):
            try:
                rep = object.__getattribute__(obj, '_rep')
            except AttributeError:
                self.uninitialized_polynomial_observations += 1
                return 0
            children = (rep,)
        elif isinstance(obj, (list, tuple, set, frozenset)):
            children = obj
        elif isinstance(obj, self._Basic):
            args = object.__getattribute__(obj, '_args')
            if not args:
                return 1  # Nonzero symbolic/opaque scalar atom: conservative.
            children = args
        elif type(obj).__module__ == 'sympy.polys.fields' and type(obj).__name__ == 'FracElement':
            children = (object.__getattribute__(obj, 'numer'),
                        object.__getattribute__(obj, 'denom'))
        elif type(obj).__module__ == 'sympy.polys.polyclasses':
            self.failure = 'UNSUPPORTED_POLYNOMIAL_REPRESENTATION'
            raise PolynomialCoverageError(
                'Opaque polynomial representation: '+type(obj).__name__)
        elif type(obj).__module__.startswith(('flint', 'gmpy', 'numpy')):
            self.failure = 'UNSUPPORTED_NONPYTHON_CONTAINER'
            raise PolynomialCoverageError(
                'Non-Python numeric/container representation: '+str(type(obj)))
        else:
            # Domain and ring metadata, strings, symbols and ordinary opaque
            # scalars do not hide one of the permitted polynomial classes.
            return 1

        identity = id(obj)
        if identity in active:
            self.failure = 'CYCLIC_CONTAINER'
            raise PolynomialCoverageError('Cyclic monitored container at '+label)
        if identity in memo:
            return memo[identity]
        active.add(identity)
        count = 0
        try:
            for child in children:
                count += self._count(child, memo, active, label)
                if count > self.limit:
                    self._overflow(count, label)
        finally:
            active.remove(identity)
        memo[identity] = count
        return count

    def observe(self, value, label='explicit'):
        """Check an own explicit intermediate outside sympy.polys frames."""
        self.explicit_observations += 1
        count = self._count(value, {}, set(), label)
        self._overflow(count, label)
        return count

    def _trace(self, frame, event, arg):
        if threading.get_ident() != self.owner_thread:
            self.failure = 'UNSUPPORTED_ADDITIONAL_THREAD'
            raise PolynomialCoverageError('Additional Python thread is unsupported')
        if not self._watched(frame):
            return None
        frame.f_trace_lines = False
        if event not in ('call', 'return', 'exception'):
            return self._trace
        self.events[event] += 1
        self.modules.add(frame.f_globals.get('__name__', ''))
        # Integer/rational domain routines with exclusively immutable scalar
        # arguments/locals cannot mutate an ancestor's polynomial container.
        # If a container appears at a function boundary (including as the
        # return value), scanning resumes. This is not a blanket module skip.
        if frame.f_globals.get('__name__', '').startswith('sympy.polys.domains.'):
            if all(self._immutable_scalar(x) for x in frame.f_locals.values()) and (
                    event != 'return' or self._immutable_scalar(arg)):
                self.scalar_only_domain_events[event] += 1
                return self._trace
        # One memo per event; values cannot mutate while tracing is suspended
        # inside this callback. Repeated references add the cached count again.
        memo = {}
        aggregate_ancestors = (
            event in ('return', 'exception')
            and frame.f_globals.get('__name__') == 'sympy.polys.polytools'
            and frame.f_code.co_name == 'factor_list')
        if aggregate_ancestors:
            parent = frame.f_back
            while parent is not None:
                if (parent.f_globals.get('__name__') == 'sympy.polys.polytools'
                        and parent.f_code.co_name == 'factor_list'):
                    aggregate_ancestors = False
                    break
                parent = parent.f_back
        ancestor = frame
        while ancestor is not None:
            if self._watched(ancestor):
                label = self._label(ancestor)
                count = self._count(ancestor.f_locals, memo, set(), label)
                self._overflow(count, label)
            if not aggregate_ancestors:
                break
            ancestor = ancestor.f_back
        if event == 'return':
            label = self._label(frame, 'return')
            count = self._count(arg, memo, set(), label)
            self._overflow(count, label)
        return self._trace

    def _immutable_scalar(self, value):
        if value is None or isinstance(value, (bool, int, str, bytes, Fraction,
                                               self._PythonMPQ, self._Rational,
                                               *self._scalar_domains, type)):
            return True
        if type(value) is tuple:
            return all(self._immutable_scalar(x) for x in value)
        return False

    def __enter__(self):
        if self.active or sys.gettrace() is not None:
            raise PolynomialCoverageError('Existing/nested Python trace unsupported')
        if threading.active_count() != 1:
            raise PolynomialCoverageError('Single Python thread required')
        self.owner_thread = threading.get_ident()
        self._old_thread_trace = threading.gettrace()
        if self._old_thread_trace is not None:
            raise PolynomialCoverageError('Existing thread trace unsupported')
        self.active = True
        threading.settrace(self._trace)
        sys.settrace(self._trace)
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        sys.settrace(None)
        threading.settrace(self._old_thread_trace)
        self.active = False
        if self.failure and exc_type is None:
            raise PolynomialCoverageError('Monitor previously failed: '+self.failure)
        return False

    def summary(self):
        return {
            'schema': 'polynomial_python_container_budget_v0_1',
            'limit': self.limit,
            'ground_types': self.ground_types,
            'maximum_conservative_nonzero_scalar_leaves': self.maximum,
            'maximum_label': self.maximum_label,
            'events': dict(sorted(self.events.items())),
            'modules': sorted(self.modules),
            'explicit_observations': self.explicit_observations,
            'uninitialized_polynomial_observations': self.uninitialized_polynomial_observations,
            'scalar_only_domain_events': dict(sorted(self.scalar_only_domain_events.items())),
            'monitor_result': 'FAIL' if self.failure else 'PASS_OBSERVED_CONTAINERS',
            'failure': self.failure,
            'scope': 'Current sympy.polys Python frame at call/return/exception, plus return values; active polynomial ancestors additionally at the outermost Poly.factor_list return/exception boundary; explicit observe calls. Line tracing is disabled.',
            'counting': 'Conservative nonzero or opaque scalar leaves; shared containers counted per occurrence; frame metadata may overcount.',
            'unobserved_scope': 'Temporary peaks within function bodies, Python operand-stack-only values, C-internal temporaries and alias-only ancestor peaks between function boundaries have no formally proven global bound.',
            'formal_global_peak_proof': False,
            'scalar_only_optimization': 'ZZ/QQ domain frames with only immutable scalar locals and scalar returns cannot mutate ancestor polynomial containers; container appearances at function boundaries resume scanning.',
        }


def synthetic_controls():
    """Positive and negative controls only; zero factorization calls."""
    p = PolynomialBudget(limit=200000)
    assert p.observe([0]*1000+[1, 2, 0], 'zero_padding') == 2
    shared = [1, 2]
    assert p.observe([shared]*10, 'shared_occurrences') == 20
    assert p.observe({(0,): 0, (1,): Fraction(2, 3), (2,): -1}, 'sparse') == 2
    from sympy import Poly, symbols
    x, y = symbols('x y')
    assert p.observe(Poly(x+y, x, y, domain='QQ'), 'poly') == 2
    square_input = Poly(x*x+2*x*y+y*y, x, y, domain='QQ')
    with PolynomialBudget(limit=200000) as multiplication_monitor:
        square_output = square_input*square_input
    assert square_output == Poly(x**4+4*x**3*y+6*x*x*y*y+4*x*y**3+y**4,
                                 x, y, domain='QQ')
    assert multiplication_monitor.events['return'] > 0
    rejected = False
    try:
        PolynomialBudget(limit=3).observe([1]*4, 'overflow')
    except MonomialBudgetExceeded:
        rejected = True
    assert rejected
    cyclic = []
    cyclic.append(cyclic)
    rejected = False
    try:
        PolynomialBudget().observe(cyclic, 'cycle')
    except PolynomialCoverageError:
        rejected = True
    assert rejected
    namespace = {'__name__': 'sympy.polys.synthetic_budget_control'}
    exec(compile('def create(n):\n    a = [1]*n\n    return a\n',
                 '<synthetic-polynomial-budget-control>', 'exec'), namespace)
    rejected = False
    try:
        with PolynomialBudget(limit=16):
            namespace['create'](17)
    except MonomialBudgetExceeded:
        rejected = True
    assert rejected
    assert sys.gettrace() is None and threading.gettrace() is None
    return {'execution_status': 'PASS', 'synthetic_controls': 8,
            'scientific_factorizations': 0, 'stationary_evaluations': 0}


if __name__ == '__main__':
    import json
    print(json.dumps(synthetic_controls(), sort_keys=True))
