"""Checks a student's math answer against a KB «Svar» line. Pure Python, standard library only.

Student input never reaches eval, sympy or a subprocess. A whitelist tokenizer and a recursive-descent parser build
a small AST of tuples, and expressions are compared numerically at seeded random points (complex arithmetic, so
sqrt and ln of negatives still give a value). Input the checker cannot read, or that would cost too much, comes back
as «unchecked», never as «wrong».
"""

from __future__ import annotations

import cmath
import math
import random
import re
from dataclasses import dataclass
from typing import Literal

Status = Literal["correct", "wrong", "unchecked"]

MAX_INPUT_CHARS = 200
MAX_NODES = 150
MAX_DEPTH = 40  # nesting of parentheses, signs and powers; keeps recursion far below Python's limit
MAX_EXPONENT = 1000  # largest |b| in a^b
MAX_OPS = 20_000  # evaluated AST nodes per check, all sample points together
SAMPLE_POINTS = 10
MIN_VALID_POINTS = 6
SAMPLE_RANGE = (0.5, 3.5)  # positive, so ln(x^2) = 2ln(x) holds; equal on an interval means equal for these functions
SEED = 20261223
EXPRESSION_REL_TOL = 1e-7
NUMBER_REL_TOL = 1e-9  # `tall` and `løsninger` without an explicit tolerance
NEAR_REL_TOL = 0.01  # «Nesten» feedback for a rounded answer

VARIABLES = frozenset("xynabt")
FUNCTIONS = {
    "sqrt": cmath.sqrt,
    "ln": cmath.log,
    "lg": cmath.log10,
    "sin": cmath.sin,
    "cos": cmath.cos,
    "tan": cmath.tan,
}
_WORDS = sorted([*FUNCTIONS, "pi"], key=len, reverse=True)  # tried before single letters, so «tan» is not t·a·n

CORRECT = "Riktig!"
WRONG = "Ikke helt. Prøv igjen."
SIGN = "Ikke helt. Sjekk fortegnet."
NEAR = "Nesten. Sjekk avrundingen."
NOT_FACTORED = "Uttrykket stemmer, men svaret skal være faktorisert."
WRONG_LETTER = "Ikke helt. Sjekk hvilken bokstav du bruker."
COUNT = "Ikke helt. Sjekk antall løsninger."
SOME = "Noen av løsningene er riktige, men ikke alle."
EMPTY = "Skriv inn et svar først."
NOT_A_NUMBER = "Svaret skal være et tall. Skriv f.eks. 2,5 eller 3/4."
TOO_COSTLY = "Svaret er for stort til å sjekkes automatisk. Sammenlign med løsningen."
COULD_NOT_CHECK = "Vi klarte ikke å sjekke svaret. Sammenlign med løsningen."
NOT_CHECKABLE = "Dette svaret sjekkes ikke automatisk. Sammenlign med løsningen."
UNREADABLE = {
    "tall": "Vi klarte ikke å lese svaret. Skriv f.eks. 2,5 eller 3/4.",
    "uttrykk": "Vi klarte ikke å lese uttrykket. Skriv f.eks. 2x(x-3) eller (x+1)^2.",
    "løsninger": "Vi klarte ikke å lese løsningene. Skriv f.eks. x = 4 og x = -2.",
}


@dataclass(frozen=True)
class AnswerSpec:
    """One expected answer from the KB: `tall: 2,5 ± 0,01`, `uttrykk: 2x(x-3)` (+ `form: faktorisert`),
    `løsninger: -2; 4` or `tekst`. `value` is the text after the colon, without the tolerance."""

    kind: Literal["tall", "uttrykk", "løsninger", "tekst"]
    value: str = ""
    tolerance: float | None = None  # absolute, for `tall` and `løsninger`
    form: Literal["faktorisert"] | None = None  # for `uttrykk`


@dataclass(frozen=True)
class CheckResult:
    status: Status
    feedback: str  # bokmål, shown to the student


class _Unreadable(Exception):
    """The input is not in the whitelist grammar, or is ambiguous. args[0], if given, is the feedback."""


class _TooCostly(Exception):
    pass


_SCIENTIFIC = re.compile(r"\d\s*[eE]\s*[+\-\u2212\u2013]?\s*\d")


def check_answer(answer: str, spec: AnswerSpec) -> CheckResult:
    """Check a student's answer. Raises ValueError only for a bad spec (a KB error), never for bad student input."""
    if spec.kind == "tekst":
        return CheckResult("unchecked", NOT_CHECKABLE)
    if spec.kind not in _CHECKERS:
        raise ValueError(f"Ukjent svartype: {spec.kind!r}")
    if spec.form not in (None, "faktorisert"):
        raise ValueError(f"Ukjent form: {spec.form!r}")
    if spec.tolerance is not None and not (math.isfinite(spec.tolerance) and spec.tolerance >= 0):
        raise ValueError(f"Ugyldig toleranse: {spec.tolerance!r}")
    if not (answer or "").strip():
        return CheckResult("unchecked", EMPTY)
    if _SCIENTIFIC.search(answer):  # «2e-3» would otherwise read as 2·e − 3 and be marked wrong
        return CheckResult("unchecked", UNREADABLE[spec.kind])
    try:
        return _CHECKERS[spec.kind](answer, spec)
    except _TooCostly:
        return CheckResult("unchecked", TOO_COSTLY)
    except _Unreadable as e:
        return CheckResult("unchecked", e.args[0] if e.args else UNREADABLE[spec.kind])


def parse_number(text: str) -> float | None:
    """A real number in Norwegian notation («2,5», «250 000», «−3/4»), or None. For reading KB tolerances."""
    try:
        value = _number(text)
    except (_Unreadable, _TooCostly):
        return None
    return value.real if value.imag == 0 else None


# --- checkers ---


def _check_number(answer: str, spec: AnswerSpec) -> CheckResult:
    want = _expected(_number, spec.value)
    got = _number(answer)
    tol = spec.tolerance
    if _matches(got, want, tol):
        return CheckResult("correct", CORRECT)
    if want != 0 and _matches(-got, want, tol):
        return CheckResult("wrong", SIGN)
    if abs(got - want) <= NEAR_REL_TOL * abs(want):
        return CheckResult("wrong", NEAR)
    return CheckResult("wrong", WRONG)


def _check_expression(answer: str, spec: AnswerSpec) -> CheckResult:
    want = _expected(_parse, spec.value)
    got = _parse(answer)
    names = sorted(_vars(want) | _vars(got))
    rng = random.Random(SEED)
    budget = [MAX_OPS]
    pairs = []
    for _ in range(SAMPLE_POINTS):
        env = {name: complex(rng.uniform(*SAMPLE_RANGE)) for name in names}
        a, b = _try_eval(got, env, budget), _try_eval(want, env, budget)
        if a is not None and b is not None:
            pairs.append((a, b))
    if len(pairs) < MIN_VALID_POINTS:
        return CheckResult("unchecked", COULD_NOT_CHECK)
    if all(_close(a, b, EXPRESSION_REL_TOL) for a, b in pairs):
        if spec.form == "faktorisert" and not (_is_product(got) and _factors(got) >= max(1, _factors(want))):
            return CheckResult("wrong", NOT_FACTORED)
        return CheckResult("correct", CORRECT)
    if _vars(got) - _vars(want):
        return CheckResult("wrong", WRONG_LETTER)
    if all(_close(-a, b, EXPRESSION_REL_TOL) for a, b in pairs):
        return CheckResult("wrong", SIGN)
    return CheckResult("wrong", WRONG)


def _check_solutions(answer: str, spec: AnswerSpec) -> CheckResult:
    want = _expected(_solution_set, spec.value)
    got = _solution_set(answer)
    tol = spec.tolerance
    hits = _matched(got, want, tol)
    if hits == len(want) == len(got):
        return CheckResult("correct", CORRECT)
    if len(got) != len(want):
        return CheckResult("wrong", COUNT)
    if want and _matched([-g for g in got], want, tol) == len(want):
        return CheckResult("wrong", SIGN)
    return CheckResult("wrong", SOME if hits else WRONG)


_CHECKERS = {"tall": _check_number, "uttrykk": _check_expression, "løsninger": _check_solutions}


def _expected(parse, text: str):
    """Parse the KB side. A failure there is a content error, so it raises ValueError instead of «unchecked»."""
    try:
        return parse(text)
    except (_Unreadable, _TooCostly) as e:
        raise ValueError(f"Ugyldig fasit i KB: {text!r}") from e


def _matches(a: complex, b: complex, tol: float | None) -> bool:
    if tol is None:
        return _close(a, b, NUMBER_REL_TOL)
    return abs(a - b) <= tol + 1e-9 * max(1.0, abs(b))  # slack for float error at the edge, e.g. 2,51 vs 2,5 ± 0,01


def _close(a: complex, b: complex, rel: float) -> bool:
    return abs(a - b) <= rel * max(1.0, abs(a), abs(b))


def _matched(got: list[complex], want: list[complex], tol: float | None) -> int:
    """How many expected values have their own match in got (multiset matching)."""
    left, hits = list(got), 0
    for w in want:
        i = next((i for i, g in enumerate(left) if _matches(g, w, tol)), None)
        if i is not None:
            del left[i]
            hits += 1
    return hits


def _is_product(tree: tuple) -> bool:
    while tree[0] == "neg":
        tree = tree[1]
    return tree[0] in ("mul", "div") or (tree[0] == "pow" and _factors(tree) >= 2)


def _factors(tree: tuple) -> int:
    """Non-constant factors at the top level: 2x(x-3) has 2, (x-1)^2 has 2, 2x^2-6x has 1."""
    kind = tree[0]
    if kind == "neg":
        return _factors(tree[1])
    if kind in ("mul", "div"):
        return _factors(tree[1]) + _factors(tree[2])
    if not _vars(tree):
        return 0
    if kind == "pow" and tree[2][0] == "num" and tree[2][1] >= 2 and float(tree[2][1]).is_integer():
        return int(min(tree[2][1], 10)) * _factors(tree[1])
    return 1


# --- reading numbers and solution sets ---

_SET_PREFIX = re.compile(r"^\s*L\s*=\s*")
_EMPTY_SET = re.compile(r"ingen(?:\s+løsning(?:er)?)?|∅|\{\s*\}", re.IGNORECASE)
# A comma followed by a space separates items; a comma between digits is a decimal comma.
_SEPARATORS = re.compile(r";|\n|∨|,\s+|\b(?:og|eller)\b", re.IGNORECASE)


def _number(text: str) -> complex:
    tree = _parse(text)
    if _vars(tree):
        raise _Unreadable(NOT_A_NUMBER)
    value = _try_eval(tree, {}, [MAX_OPS])
    if value is None:
        raise _Unreadable(COULD_NOT_CHECK)
    return value


def _solution_set(text: str) -> list[complex]:
    """«x = 4 og x = -2», «4; -2», «-2, 4», «L = {-2, 4}», «x = ±2», «ingen løsning»."""
    if len(text) > MAX_INPUT_CHARS:
        raise _TooCostly()
    text = _SET_PREFIX.sub("", text.strip()).strip()
    if _EMPTY_SET.fullmatch(text):
        return []
    if text.startswith("{") and text.endswith("}"):
        text = text[1:-1]
    values = []
    for item in _SEPARATORS.split(text):
        item = _PREFIX.sub("", item).strip()
        if not item:
            continue  # «4; -2;»
        if item.startswith("±"):
            v = _number(item[1:])
            values += [v, -v]
        else:
            values.append(_number(item))
    if not values:
        raise _Unreadable()
    return values


# --- tokenizer and parser ---

_REPLACE = str.maketrans(
    {"−": "-", "–": "-", "·": "*", "⋅": "*", "×": "*", "÷": "/", "π": " pi ", "√": " sqrt ", "²": "^2", "³": "^3"}
)
_THOUSANDS = re.compile(r"(?<=[0-9])[    ](?=[0-9]{3}(?![0-9]))")  # 250 000, also nbsp/thin space
_PREFIX = re.compile(r"^\s*[a-zA-Z]\w{0,2}\s*(?:\(\s*[a-z]\s*\))?\s*=(?!=)")  # x =, x_1 =, f(x) =
_TOKEN = re.compile(r"\s*(?:([0-9]+(?:[.,][0-9]+)?)|([a-zA-Z]+)|(\*\*|[-+*/^()]))")
_AMBIGUOUS_DOT = re.compile(r"[1-9][0-9]{0,2}\.[0-9]{3}")  # 2.500: 2,5 or 2500?


def _parse(text: str) -> tuple:
    if len(text) > MAX_INPUT_CHARS:
        raise _TooCostly()
    text = _PREFIX.sub("", text.translate(_REPLACE), count=1)
    return _Parser(_tokens(_THOUSANDS.sub("", text))).parse()


def _tokens(text: str) -> list[tuple]:
    out, pos, text = [], 0, text.rstrip()
    while pos < len(text):
        m = _TOKEN.match(text, pos)
        if not m:
            raise _Unreadable()
        number, letters, op = m.groups()
        pos = m.end()
        if number:
            if text[pos : pos + 1] in (".", ",") or _AMBIGUOUS_DOT.fullmatch(number):
                raise _Unreadable()  # 1,2,3 or 1.234,5 or 2.500
            out.append(("num", float(number.replace(",", "."))))
        elif letters:
            out += _split_letters(letters)
        elif op in "()":
            out.append((op, op))
        else:
            out.append(("op", "^" if op == "**" else op))
    return out


def _split_letters(run: str) -> list[tuple]:
    """«2sinx» -> sin, x; «ab» -> a, b; any letter outside the whitelist makes the input unreadable."""
    out, i = [], 0
    while i < len(run):
        word = next((w for w in _WORDS if run.startswith(w, i)), None)
        if word == "pi":
            out.append(("const", math.pi))
        elif word:
            out.append(("func", word))
        elif run[i] == "e":
            out.append(("const", math.e))
        elif run[i] in VARIABLES:
            out.append(("var", run[i]))
        else:
            raise _Unreadable()
        i += len(word or run[i])
    return out


class _Parser:
    """expr := term (+|- term)* ; term := unary ((*|/) unary | implicit power)* ; unary := (+|-) unary | power ;
    power := primary (^ unary)? ; primary := num | const | var | func ( expr ) | func power | ( expr )"""

    def __init__(self, tokens: list[tuple]):
        self.tokens, self.i, self.nodes, self.depth = tokens, 0, 0, 0

    def parse(self) -> tuple:
        if not self.tokens:
            raise _Unreadable()
        tree = self.expr()
        if self.i != len(self.tokens):
            raise _Unreadable()
        return tree

    def peek(self) -> tuple:
        return self.tokens[self.i] if self.i < len(self.tokens) else (None, None)

    def take(self) -> tuple:
        token = self.peek()
        self.i += 1
        return token

    def node(self, *parts) -> tuple:
        self.nodes += 1
        if self.nodes > MAX_NODES:
            raise _TooCostly()
        return parts

    def enter(self) -> None:
        self.depth += 1
        if self.depth > MAX_DEPTH:
            raise _TooCostly()

    def expr(self) -> tuple:
        left = self.term()
        while self.peek() in (("op", "+"), ("op", "-")):
            op = self.take()[1]
            left = self.node("add" if op == "+" else "sub", left, self.term())
        return left

    def term(self) -> tuple:
        left, after_div = self.unary(), False
        while True:
            kind, value = self.peek()
            if kind == "op" and value in "*/":
                self.take()
                after_div = value == "/"
                left = self.node("mul" if value == "*" else "div", left, self.unary())
            elif kind in ("var", "const", "func", "("):
                if after_div:
                    raise _Unreadable()  # 1/2x: (1/2)x or 1/(2x)?
                left = self.node("mul", left, self.power())
            elif kind == "num":
                raise _Unreadable()  # x2, (x+1)2, «2 3», 2e3
            else:
                return left

    def unary(self) -> tuple:
        self.enter()
        if self.peek() in (("op", "+"), ("op", "-")):
            op = self.take()[1]
            operand = self.unary()
            result = self.node("neg", operand) if op == "-" else operand
        else:
            result = self.power()
        self.depth -= 1
        return result

    def power(self) -> tuple:
        base = self.primary()
        if self.peek() == ("op", "^"):
            self.take()
            return self.node("pow", base, self.unary())  # right-associative: 9^9^9 = 9^(9^9)
        return base

    def primary(self) -> tuple:
        kind, value = self.take()
        if kind in ("num", "const"):
            return self.node("num", value)
        if kind == "var":
            return self.node("var", value)
        if kind == "(":
            self.enter()
            inner = self.expr()
            if self.take()[0] != ")":
                raise _Unreadable()
            self.depth -= 1
            return inner
        if kind == "func":
            if self.peek()[0] == "(":
                return self.node("call", value, self.primary())
            arg = self.power()  # ln x, √2, sin x^2
            if self.peek()[0] in ("num", "var", "const", "func", "("):
                raise _Unreadable()  # ln 2x: ln(2x) or ln(2)·x?
            return self.node("call", value, arg)
        raise _Unreadable()


# --- evaluation ---


def _vars(tree: tuple) -> set[str]:
    if tree[0] == "var":
        return {tree[1]}
    return set().union(*(_vars(child) for child in tree[1:] if isinstance(child, tuple)))


def _try_eval(tree: tuple, env: dict[str, complex], budget: list[int]) -> complex | None:
    """The value at one point, or None if the expression is undefined or overflows there. Raises _TooCostly."""
    try:
        value = _evaluate(tree, env, budget)
    except (ArithmeticError, ValueError):  # overflow, division by zero, log(0)
        return None
    return value if cmath.isfinite(value) else None


def _evaluate(tree: tuple, env: dict[str, complex], budget: list[int]) -> complex:
    budget[0] -= 1
    if budget[0] < 0:
        raise _TooCostly()
    kind = tree[0]
    if kind == "num":
        return complex(tree[1])
    if kind == "var":
        return env[tree[1]]
    if kind == "neg":
        return -_evaluate(tree[1], env, budget)
    if kind == "call":
        return FUNCTIONS[tree[1]](_evaluate(tree[2], env, budget))
    a, b = _evaluate(tree[1], env, budget), _evaluate(tree[2], env, budget)
    if kind == "add":
        return a + b
    if kind == "sub":
        return a - b
    if kind == "mul":
        return a * b
    if kind == "div":
        return a / b
    if abs(b) > MAX_EXPONENT:
        raise _TooCostly()
    return a**b
