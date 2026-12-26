import argparse
import ast
import json
import math
import operator
import random
import re
import time
import tomllib
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

import z3
from mpmath.ctx_iv import MPIntervalContext


ROOT = Path(__file__).resolve().parents[2]
MODELS = ("deepseek_v3_2", "deepseek_v4_1_flash")
CONFIGS = ("0000", "1000", "0100", "0010", "0001", "1111")
PARAMETER = re.compile(r"_[NS]_THRESHOLD_\d+")


@dataclass(frozen=True)
class PredicateEvidence:
    """Truth values known to be reachable or unreachable on defined schema inputs."""

    reachable: frozenset[bool] = frozenset()
    unreachable: frozenset[bool] = frozenset()

    def __post_init__(self):
        if self.reachable & self.unreachable:
            raise ValueError("A truth value cannot be both reachable and unreachable")

    def outcome(self) -> str:
        if len(self.reachable) == 2:
            return "sensitive"
        if self.reachable and self.unreachable:
            return "insensitive"
        if len(self.unreachable) == 2:
            return "no_defined_input"
        return "undetermined"


class PredicateEvaluator:
    """Evaluate a predicate on one concrete input with outward-rounded interval arithmetic."""

    class UnverifiedInput(Exception):
        """This input could not establish a definite truth value."""

    def __init__(self):
        self.iv = MPIntervalContext()
        self.iv.dps = 50

    def evaluate(self, tree: ast.expr, field_value) -> bool | None:
        iv = self.iv

        @cache
        def read(context, name):
            value = field_value(context, name)
            if isinstance(value, str):
                return value
            return iv.mpf(value.numerator) / iv.mpf(value.denominator)

        def require(condition):
            if condition is not True:
                raise self.UnverifiedInput

        def evaluate(node):
            match node:
                case ast.Constant(value=str() as value):
                    return value
                case ast.Constant(value=bool() as value):
                    return value
                case ast.Constant(value=value):
                    return iv.mpf(str(value))
                case ast.Subscript(value=ast.Subscript(slice=ast.Constant(value=ctx)),
                                   slice=ast.Constant(value=key)):
                    return read(ctx, key)
                case ast.BoolOp(op=ast.And(), values=items):
                    return all(evaluate(item) for item in items)
                case ast.BoolOp(op=ast.Or(), values=items):
                    return any(evaluate(item) for item in items)
                case ast.UnaryOp(op=op, operand=operand):
                    value = evaluate(operand)
                    if isinstance(op, ast.Not):
                        return not value
                    return -value if isinstance(op, ast.USub) else value
                case ast.Compare(left=left, ops=[op], comparators=[right]):
                    a, b = evaluate(left), evaluate(right)
                    if isinstance(a, str):
                        return a == b if isinstance(op, ast.Eq) else a != b
                    if isinstance(op, (ast.Eq, ast.NotEq)):
                        if a.b < b.a or b.b < a.a:
                            return isinstance(op, ast.NotEq)
                        require(a.a == a.b and b.a == b.b and a == b)
                        return isinstance(op, ast.Eq)
                    compare = {ast.Lt: operator.lt, ast.LtE: operator.le,
                               ast.Gt: operator.gt, ast.GtE: operator.ge}
                    result = compare[type(op)](a, b)
                    require(result is not None)
                    return result
                case ast.BinOp(left=left, op=op, right=right):
                    a, b = evaluate(left), evaluate(right)
                    if isinstance(op, (ast.Div, ast.Mod)):
                        require(0 not in b)
                        q = a / b
                        if isinstance(op, ast.Div):
                            return q
                        # Python's remainder uses floor, including with negative divisors.
                        n = int(q.a)
                        if q.a < n:
                            n -= 1
                        require(q.b < n + 1)
                        return a - b * n
                    return {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul}[type(op)](a, b)
                case ast.Call(func=ast.Name(id=name), args=args):
                    values = [evaluate(arg) for arg in args]
                    a = values[0]
                    if name == "abs":
                        return abs(a)
                    if name in {"min", "max"}:
                        b = values[1]
                        choose = min if name == "min" else max
                        return iv.mpf([choose(a.a, b.a), choose(a.b, b.b)])
                    if name == "sqrt":
                        require(a >= 0)
                        return iv.sqrt(a)
                    if name == "cbrt":
                        require(a >= 0 or a <= 0)
                        magnitude = iv.power(abs(a), iv.mpf(1) / 3)
                        return magnitude if a >= 0 else -magnitude
                    if name == "pow":
                        exponent = values[1]
                        if not (a >= 0):
                            require(exponent.a == exponent.b and exponent.a == int(exponent.a))
                        if 0 in a:
                            require(exponent >= 0)
                        return iv.power(a, exponent)
                    if name in {"sin", "cos", "exp"}:
                        return getattr(iv, name)(a)
                    if name == "tan":
                        cosine = iv.cos(a)
                        require(0 not in cosine)
                        return iv.sin(a) / cosine
                    if name == "atan2":
                        require(0 not in a or 0 not in values[1])
                        return iv.atan2(a, values[1])
                    if name == "atan":
                        return iv.atan2(a, iv.mpf(1))
                    if name in {"acos", "asin"}:
                        require(a >= -1 and a <= 1)
                        radicand = 1 - a ** 2
                        require(radicand >= 0)
                        root = iv.sqrt(radicand)
                        return iv.atan2(root, a) if name == "acos" else iv.atan2(a, root)
                    if name == "radians":
                        return a * iv.pi / 180
                    if name == "degrees":
                        return a * 180 / iv.pi
                    if name in {"log", "log10", "log1p"}:
                        arg = 1 + a if name == "log1p" else a
                        require(arg > 0)
                        return iv.log10(arg) if name == "log10" else iv.ln(arg)
            raise ValueError(f"Unsupported witness expression: {ast.unparse(node)}")

        try:
            return evaluate(tree)
        except self.UnverifiedInput:
            return None


class SolverDetector:
    """Encode instantiated predicates and check their possible truth values with Z3."""

    @dataclass(frozen=True)
    class SolverInput:
        """When abstraction is used, a satisfying assignment needs to be verified."""

        predicate: z3.BoolRef
        domain: z3.BoolRef
        uses_abstraction: bool

    def __init__(self, fields: dict, timeout_seconds: int = 2):
        self.fields = fields
        self.timeout_seconds = timeout_seconds  # Per solver query.
        self._evaluator = PredicateEvaluator()

    def _field_variable(self, context: str, name: str) -> z3.ExprRef:
        make_var = {"int": z3.Int, "float": z3.Real, "str": z3.String}
        return make_var[self.fields[name]["type"]](f"{context}.{name}")

    @staticmethod
    def _string_literal(value: str) -> z3.SeqRef:
        # Preserve literal backslashes when Z3 reads Unicode escapes.
        return z3.StringVal(value.replace("\\", r"\u{5c}"))

    def _encode_predicate(self, expression: str) -> SolverInput:
        """Translate one instantiated predicate over its real-valued mathematical domain."""
        schema_bounds = {}
        uses_abstraction = False
        always = z3.BoolVal(True)

        def field(context: str, name: str) -> z3.ExprRef:
            definition = self.fields[name]
            variable = self._field_variable(context, name)
            key = (context, name)
            if "range" in definition and key not in schema_bounds:
                interval = definition["range"].strip()
                if interval[0] not in "[(" or interval[-1] not in "])":
                    raise ValueError(f"Invalid schema range for {name}: {interval}")
                lower, upper = (s.strip() for s in interval[1:-1].split(","))
                bounds = []
                if lower != "-oo":
                    lo = z3.RealVal(lower)
                    bounds.append(variable >= lo if interval[0] == "[" else variable > lo)
                if upper != "+oo":
                    hi = z3.RealVal(upper)
                    bounds.append(variable <= hi if interval[-1] == "]" else variable < hi)
                schema_bounds[key] = bounds
            return variable

        def encode(node: ast.expr) -> tuple[z3.ExprRef, z3.BoolRef]:
            nonlocal uses_abstraction
            match node:
                case ast.Constant(value=value):
                    if type(value) is bool:
                        return z3.BoolVal(value), always
                    if type(value) is int:
                        return z3.IntVal(value), always
                    if type(value) is float:
                        return z3.RealVal(str(value)), always
                    if isinstance(value, str):
                        return self._string_literal(value), always
                case ast.Subscript(value=ast.Subscript(value=ast.Name(id="var_bindings"),
                                   slice=ast.Constant(value=str() as ctx)), slice=ast.Constant(value=str() as key)):
                    return field(ctx, key), always
                case ast.UnaryOp(op=op, operand=operand):
                    value, guard = encode(operand)
                    if isinstance(op, ast.Not):
                        return z3.Not(value), guard
                    if isinstance(op, ast.USub):
                        return -value, guard
                    if isinstance(op, ast.UAdd):
                        return value, guard
                case ast.BoolOp(op=op, values=items):
                    value, guard = encode(items[0])
                    for item in items[1:]:
                        right, right_guard = encode(item)
                        # The right operand needs to be defined only when evaluated.
                        if isinstance(op, ast.And):
                            guard = z3.And(guard, z3.Implies(value, right_guard))
                            value = z3.And(value, right)
                        else:
                            guard = z3.And(guard, z3.Implies(z3.Not(value), right_guard))
                            value = z3.Or(value, right)
                    return value, guard
                case ast.Compare(left=left, ops=[op], comparators=[right]):
                    a, da = encode(left)
                    b, db = encode(right)
                    compare = {ast.Lt: operator.lt, ast.LtE: operator.le, ast.Gt: operator.gt,
                               ast.GtE: operator.ge, ast.Eq: operator.eq, ast.NotEq: operator.ne}
                    if type(op) in compare:
                        return compare[type(op)](a, b), z3.And(da, db)
                case ast.BinOp(left=left, op=op, right=right):
                    a, da = encode(left)
                    b, db = encode(right)
                    guard = z3.And(da, db)
                    if isinstance(op, ast.Div):
                        return self._real(a) / b, z3.And(guard, b != 0)
                    if isinstance(op, ast.Mod):
                        quotient = self._real(a) / b
                        return a - b * z3.ToInt(quotient), z3.And(guard, b != 0)
                    arithmetic = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul}
                    if type(op) in arithmetic:
                        return arithmetic[type(op)](a, b), guard
                case ast.Call(func=ast.Name(id=name), args=args, keywords=[]):
                    operands = [encode(arg) for arg in args]
                    value, call_guard, abstract = self._math_call(name, [val for val, _ in operands])
                    uses_abstraction |= abstract
                    return value, z3.And(call_guard, *(guard for _, guard in operands))
            raise ValueError(f"Unsupported predicate syntax: {ast.unparse(node)}")

        predicate, defined = encode(ast.parse(expression, mode="eval").body)
        if not z3.is_bool(predicate):
            raise ValueError(f"Expected a Boolean predicate: {expression}")
        bounds = [condition for conditions in schema_bounds.values() for condition in conditions]
        return self.SolverInput(predicate, z3.simplify(z3.And(defined, *bounds)), uses_abstraction)

    @staticmethod
    def _real(value: z3.ArithRef) -> z3.ArithRef:
        return z3.ToReal(value) if z3.is_int(value) else value

    @staticmethod
    def _math_function(name: str, *args: z3.ArithRef) -> z3.ArithRef:
        """The same mathematical function at equal arguments has the same value."""
        real = z3.RealSort()
        function = z3.Function(f"math.{name}", *([real] * len(args)), real)
        return function(*args)

    def _math_call(self, name: str, args: list[z3.ArithRef]) -> tuple[z3.ArithRef, z3.BoolRef, bool]:
        """Return the value, conditions for this call, and whether the encoding is approximate."""
        arity = 2 if name in {"min", "max", "pow", "atan2"} else 1
        if len(args) != arity or not all(z3.is_arith(arg) for arg in args):
            raise ValueError(f"Expected {arity} numeric argument(s) for {name}")
        a = args[0]
        defined = z3.BoolVal(True)

        if name == "abs":
            return z3.Abs(a), defined, False
        if name in {"min", "max"}:
            b = args[1]
            return z3.If(a <= b if name == "min" else a >= b, a, b), defined, False
        if name in {"sqrt", "cbrt"}:
            root = self._math_function(name, a)
            if name == "sqrt":
                return root, z3.And(a >= 0, root >= 0, root * root == a), False
            return root, root * root * root == a, False
        if name == "pow":
            exponent = z3.simplify(self._real(args[1]))
            if not z3.is_rational_value(exponent):
                raise ValueError("pow requires a numeric literal exponent")
            if exponent.denominator_as_long() == 1:
                n = exponent.numerator_as_long()
                if n == 0:
                    return z3.RealVal(1), defined, False
                if n < 0:
                    return 1 / (self._real(a) ** (-n)), a != 0, False
                return self._real(a) ** n, defined, False
            # With a noninteger exponent, zero is allowed only for a positive exponent.
            value = self._math_function(name, a, exponent)
            positive_exponent = exponent.numerator_as_long() > 0
            guard = a >= 0 if positive_exponent else a > 0
            return value, z3.And(guard, z3.If(a == 0, value == 0, value > 0)), True

        if name in {"sin", "cos"}:
            value = self._math_function(name, a)
            return value, z3.And(value >= -1, value <= 1), True
        if name == "tan":
            sine, sine_bounds, _ = self._math_call("sin", [a])
            cosine, cosine_bounds, _ = self._math_call("cos", [a])
            return sine / cosine, z3.And(sine_bounds, cosine_bounds, cosine != 0), True

        # pi is irrational. The same symbolic pi is used in all angular functions.
        pi = z3.Real("math.pi")
        pi_bounds = z3.And(pi > z3.RealVal("3.141592653589793"), pi < z3.RealVal("3.141592653589794"))
        if name == "degrees":
            return a * 180 / pi, pi_bounds, True
        if name == "radians":
            return a * pi / 180, pi_bounds, True
        if name in {"asin", "acos", "atan", "atan2"}:
            angle = self._math_function(name, *args)
            if name == "asin":
                guard = z3.And(a >= -1, a <= 1, angle >= -pi / 2, angle <= pi / 2)
            elif name == "acos":
                guard = z3.And(a >= -1, a <= 1, angle >= 0, angle <= pi)
            elif name == "atan":
                guard = z3.And(angle > -pi / 2, angle < pi / 2)
            else:
                # atan2(y, x) is defined off the origin in real arithmetic.
                guard = z3.And(z3.Or(a != 0, args[1] != 0), angle >= -pi, angle <= pi,
                               z3.Implies(a >= 0, angle >= 0), z3.Implies(a < 0, angle < 0))
            return angle, z3.And(pi_bounds, guard), True

        value = self._math_function(name, *args)
        if name == "exp":
            return value, value > 0, True
        if name in {"log", "log10"}:
            return value, a > 0, True
        if name == "log1p":
            return value, a > -1, True
        raise ValueError(f"Unsupported math function: {name}")

    def _verify_model(self, expression: str, model: z3.ModelRef) -> bool | None:
        def field_value(context, name):
            value = model.eval(self._field_variable(context, name), model_completion=True)
            if z3.is_int_value(value):
                return value.as_long()
            if z3.is_rational_value(value):
                return value.as_fraction()
            if z3.is_string_value(value):
                length = z3.simplify(z3.Length(value)).as_long()
                return "".join(chr(z3.simplify(z3.StrToCode(z3.SubString(value, i, 1))).as_long())
                               for i in range(length))
            raise PredicateEvaluator.UnverifiedInput

        return self._evaluator.evaluate(ast.parse(expression, mode="eval").body, field_value)

    def check(self, expression: str) -> PredicateEvidence:
        """Check for a false input and a true input, preserving evidence from either query."""
        encoded = self._encode_predicate(expression)
        reachable, unreachable = set(), set()
        for truth in (False, True):
            solver = z3.Solver()
            solver.set(timeout=self.timeout_seconds * 1000)
            solver.add(encoded.domain, encoded.predicate if truth else z3.Not(encoded.predicate))
            result = solver.check()
            if result == z3.unsat:
                unreachable.add(truth)
            elif result == z3.sat:
                observed = self._verify_model(expression, solver.model()) if encoded.uses_abstraction else truth
                if observed is not None:
                    reachable.add(observed)
            # On timeout or unknown, keep this query open for the test detector.
        return PredicateEvidence(frozenset(reachable), frozenset(unreachable))


class TestDetector:
    """Search for concrete witnesses inside the context schema's field domains."""

    @dataclass(frozen=True)
    class NumericDomain:
        integer: bool
        lower: Fraction | None
        upper: Fraction | None
        include_lower: bool
        include_upper: bool

        @classmethod
        def from_field(cls, field):
            bounds = field.get("range", "(-oo, +oo)").strip()
            left, right = (part.strip() for part in bounds[1:-1].split(","))
            lo = None if left == "-oo" else Fraction(left)
            hi = None if right == "+oo" else Fraction(right)
            inc_lo, inc_hi = bounds.startswith("["), bounds.endswith("]")
            integer = field["type"] == "int"
            if integer:
                if lo is not None:
                    lo = math.ceil(lo) if inc_lo else math.floor(lo) + 1
                if hi is not None:
                    hi = math.floor(hi) if inc_hi else math.ceil(hi) - 1
                inc_lo = inc_hi = True
            if lo is not None and hi is not None and (lo > hi or (lo == hi and not (inc_lo and inc_hi))):
                raise ValueError(f"Empty field domain: {bounds}")
            return cls(integer, lo, hi, inc_lo, inc_hi)

        def contains(self, val):
            if self.integer and val.denominator != 1:
                return False
            if self.lower is not None and (val < self.lower or (val == self.lower and not self.include_lower)):
                return False
            return self.upper is None or val < self.upper or (self.include_upper and val == self.upper)

        def window(self, scale):
            lo = self.lower
            hi = self.upper
            if lo is None:
                lo = (hi if hi is not None else 0) - scale
            if hi is None:
                hi = (self.lower if self.lower is not None else 0) + scale
            return Fraction(lo), Fraction(hi)

        def landmarks(self, thresholds):
            lo, hi = self.window(1)
            width = hi - lo
            mid = (lo + hi) / 2
            if self.integer:
                mid = math.floor(mid)
            step = 1 if self.integer else min(Fraction(1), width / 4)
            points = [mid, 0, lo, hi, lo + step, hi - step, lo + width / 4, hi - width / 4]
            for value in thresholds:
                points.extend([value, value - step, value + step])
                if self.integer:
                    points.extend([math.floor(value), math.ceil(value)])
            return list(dict.fromkeys(v for v in points if self.contains(v)))

        def sample(self, rng, scale):
            lo, hi = self.window(scale)
            if self.integer:
                return rng.randint(int(lo), int(hi))
            return lo + (hi - lo) * Fraction(rng.randrange(1, 2**24), 2**24)

    def __init__(self, fields: dict, timeout_seconds: float = 5, seed: int = 42):
        self.domains = {name: self.NumericDomain.from_field(field)
                        for name, field in fields.items() if field["type"] in ("int", "float")}
        self.seed = seed
        self.timeout_seconds = timeout_seconds
        self._evaluator = PredicateEvaluator()

    @staticmethod
    def _field_key(node):
        match node:
            case ast.Subscript(value=ast.Subscript(value=ast.Name(id="var_bindings"),
                               slice=ast.Constant(value=str() as ctx)), slice=ast.Constant(value=str() as name)):
                return ctx, name
        return None

    @classmethod
    def _constant(cls, node):
        """Read numeric thresholds, including the rational literals in instantiated predicates."""
        match node:
            case ast.Constant(value=v) if type(v) in (int, float):
                return Fraction(str(v))
            case ast.UnaryOp(op=ast.USub(), operand=operand):
                val = cls._constant(operand)
                return -val if val is not None else None
            case ast.BinOp(left=a, op=ast.Div(), right=b):
                left, right = cls._constant(a), cls._constant(b)
                if left is not None and right:
                    return left / right
        return None

    def _inputs(self, tree, rng):
        keys = sorted({key for node in ast.walk(tree) if (key := self._field_key(node)) is not None})
        thresholds = {key: [] for key in keys}
        differences = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.Compare):
                continue
            rhs = node.comparators[0]
            for term, limit in ((node.left, rhs), (rhs, node.left)):
                key = self._field_key(term)
                if key and isinstance(limit, ast.Constant) and isinstance(limit.value, str):
                    thresholds[key].append(limit.value)
                    continue
                threshold = self._constant(limit)
                if threshold is None:
                    continue
                if key:
                    thresholds[key].append(threshold)
                absolute = isinstance(term, ast.Call) and isinstance(term.func, ast.Name) and term.func.id == "abs"
                if absolute:
                    term = term.args[0]
                if isinstance(term, ast.BinOp) and isinstance(term.op, ast.Sub):
                    a, b = self._field_key(term.left), self._field_key(term.right)
                    if a and b and a != b:
                        differences.append((a, b, threshold))
                        if absolute:
                            differences.append((a, b, -threshold))

        points = {}
        for key in keys:
            name = key[1]
            if name in self.domains:
                points[key] = self.domains[name].landmarks(thresholds[key])
            else:
                points[key] = list(dict.fromkeys(["", "a", "b", *thresholds[key]]))
        center = {key: values[0] for key, values in points.items()}
        yield center
        if not keys:
            return
        for key in keys:
            for value in points[key][1:]:
                yield {**center, key: value}

        # Exercise both sides of a difference threshold, with the other fields fixed.
        for a, b, threshold in differences:
            domain = self.domains[a[1]]
            for anchor in points[b]:
                for offset in (threshold, threshold - 1, threshold + 1):
                    value = anchor + offset
                    if domain.contains(value):
                        yield {**center, a: value, b: anchor}

        iteration = 0
        while True:
            iteration += 1
            scale = 10 ** rng.randrange(iteration.bit_length() + 1)
            inputs, previous = {}, {}
            for key in keys:
                name = key[1]
                domain = self.domains.get(name)
                if rng.randrange(2) == 0:
                    value = rng.choice(points[key])
                elif domain is None:
                    value = str(rng.randrange(scale + 1))
                else:
                    value = domain.sample(rng, scale)
                # Sample equal and nearby values for the same field in different contexts.
                if name in previous:
                    mode = rng.randrange(4)
                    if mode == 0:
                        value = previous[name]
                    elif mode == 1 and domain is not None:
                        exponent = rng.randrange(0 if domain.integer else -6, iteration.bit_length() + 1)
                        nearby = previous[name] + rng.choice((-1, 1)) * Fraction(10) ** exponent
                        if domain.contains(nearby):
                            value = nearby
                inputs[key] = previous[name] = value
            if differences and rng.randrange(2) == 0:
                a, b, threshold = rng.choice(differences)
                value = inputs[b] + threshold + rng.choice((-1, 0, 1))
                if self.domains[a[1]].contains(value):
                    inputs[a] = value
            yield inputs

    def check(self, expression: str, evidence: PredicateEvidence) -> frozenset[bool]:
        """Return only the truth values witnessed on defined inputs within the time budget."""
        deadline = time.monotonic() + self.timeout_seconds
        missing = {True, False} - evidence.reachable - evidence.unreachable
        if not missing:
            return frozenset()
        tree = ast.parse(expression, mode="eval").body
        rng = random.Random(f"{self.seed}:{expression}")
        candidates = self._inputs(tree, rng)
        observed = set()
        while time.monotonic() < deadline:
            candidate = next(candidates, None)
            if candidate is None or time.monotonic() >= deadline:
                break
            truth = self._evaluator.evaluate(tree, lambda ctx, name: candidate[ctx, name])
            if time.monotonic() >= deadline:
                break
            if truth is not None:
                observed.add(truth)
                if truth in evidence.unreachable:
                    raise ValueError(f"A test input contradicts the solver evidence for {expression}")
                if missing <= observed:
                    break
        return frozenset(observed)


def check_predicate(expression: str, solver: SolverDetector, tester: TestDetector) -> str:
    evidence = solver.check(expression)
    if evidence.outcome() == "undetermined":
        observed = tester.check(expression, evidence)
        evidence = PredicateEvidence(evidence.reachable | observed, evidence.unreachable)
    return evidence.outcome()


def predicate_functions(path: Path) -> dict[str, ast.expr]:
    functions = {}
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.FunctionDef) and node.name.startswith("bfunc_"):
            body = list(node.body)
            if ast.get_docstring(node) is not None:
                body = body[1:]
            if len(body) != 1 or not isinstance(body[0], ast.Return) or body[0].value is None:
                raise ValueError(f"Expected a single return expression in {path}: {node.name}")
            functions[node.name.removeprefix("bfunc_")] = body[0].value
    return functions


def instantiated_predicates(template_dir: Path, xml_path: Path, py_path: Path) -> dict[str, str]:
    """Recover each originally parameterized predicate as one instantiated expression."""
    original = predicate_functions(template_dir / "bfuncs.py")
    concrete = predicate_functions(py_path)
    predicates = {}

    def rebuild(node: ET.Element, predicate_id: str) -> ast.expr:
        if node.tag == "bfunc":
            key = node.attrib["id"]
            if key.partition("_")[0] == predicate_id:
                return concrete[key]
        elif node.tag in ("and", "or") and len(node) >= 2:
            op = ast.And() if node.tag == "and" else ast.Or()
            return ast.BoolOp(op=op, values=[rebuild(child, predicate_id) for child in node])
        raise ValueError(f"Unexpected subtree for predicate {predicate_id} in {xml_path}")

    def visit(before: ET.Element, after: ET.Element) -> None:
        if before.tag == "bfunc":
            key = before.attrib["id"]
            if any(isinstance(n, ast.Name) and PARAMETER.fullmatch(n.id)
                   for n in ast.walk(original[key])):
                expression = ast.unparse(rebuild(after, key))
                if key in predicates and predicates[key] != expression:
                    raise ValueError(f"Inconsistent expressions for predicate {key} in {xml_path}")
                predicates[key] = expression
            return
        if (before.tag, before.attrib, len(before)) != (after.tag, after.attrib, len(after)):
            raise ValueError(f"Constraint structure differs from its template: {xml_path}")
        for left, right in zip(before, after):
            visit(left, right)

    visit(ET.parse(template_dir / "template.xml").getroot(), ET.parse(xml_path).getroot())
    return predicates


def check_constraint(predicates: dict[str, str], solver: SolverDetector, tester: TestDetector) -> str:
    result = "free_of_insensitive_predicates"
    for expression in predicates.values():
        outcome = check_predicate(expression, solver, tester)
        if outcome == "insensitive":
            return "contains_insensitive_predicates"
        if outcome in ("undetermined", "no_defined_input"):
            result = "undetermined"
    return result


def check_variant(directory: Path, converter: Path, solver: SolverDetector, tester: TestDetector) -> dict:
    mapping = json.loads((directory / "mapping.json").read_text(encoding="utf-8"))
    batch = converter / Path(mapping["metadata"]["source_dir"]).name
    ids = {"free_of_insensitive_predicates": [], "contains_insensitive_predicates": [], "undetermined": []}
    for row in mapping["constraints"]:
        if row["extracted"]:
            predicates = instantiated_predicates(
                batch / f"template_{row['source_template_id']}",
                directory / "xml" / row["files"]["xml"],
                directory / "py" / row["files"]["py"],
            )
            ids[check_constraint(predicates, solver, tester)].append(row["constraint_id"])
    total = sum(len(group) for group in ids.values())
    if total != mapping["metadata"]["total_extracted_constraints"]:
        raise ValueError(f"Unexpected extracted constraint count in {directory}")
    return {
        "total_constraints": total,
        "constraints_free_of_insensitive_predicates": len(ids["free_of_insensitive_predicates"]),
        "constraint_ids": ids,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-model", choices=MODELS, help="Select one input model (default: both).")
    parser.add_argument("--run", type=int, choices=(1, 2, 3), help="Select one run (default: all three).")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results/RQ2/quantity",
                        help="Root directory for the per-run reports.")
    args = parser.parse_args()
    with (ROOT / "inputs/taxi/context_schema.toml").open("rb") as stream:
        fields = tomllib.load(stream)["context_definitions"]["fields"]
    solver, tester = SolverDetector(fields), TestDetector(fields)
    for model in ([args.input_model] if args.input_model else MODELS):
        for run in ([args.run] if args.run else (1, 2, 3)):
            group = f"taxi_ablation_{model}_{run}"
            report = {}
            for config in CONFIGS:
                variant = f"C2S_{config}"
                report[variant] = check_variant(
                    ROOT / "constraints" / group / variant,
                    ROOT / "outputs/invention/converter" / group,
                    solver, tester,
                )
            destination = args.output_dir / model / "constraint_check/free_of_insensitive_predicate"
            destination.mkdir(parents=True, exist_ok=True)
            path = destination / f"run_{run}.json"
            with TemporaryDirectory(dir=destination) as tmp:
                draft = Path(tmp) / path.name
                draft.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
                draft.replace(path)
            print(path)


if __name__ == "__main__":
    main()

