"""Answer checker for the course. Pure domain: no mocks, no I/O."""

from __future__ import annotations

import time

import pytest

from pensum.practice.domain.answer_check import (
    CORRECT,
    COUNT,
    EMPTY,
    NEAR,
    NOT_A_NUMBER,
    NOT_CHECKABLE,
    NOT_FACTORED,
    SIGN,
    SOME,
    TOO_COSTLY,
    UNREADABLE,
    WRONG_LETTER,
    AnswerSpec,
    check_answer,
    parse_number,
)


def status(answer: str, spec: AnswerSpec) -> str:
    return check_answer(answer, spec).status


def tall(value, tolerance=None):
    return AnswerSpec("tall", value, tolerance=tolerance)


def uttrykk(value, form=None):
    return AnswerSpec("uttrykk", value, form=form)


def losninger(value, tolerance=None):
    return AnswerSpec("løsninger", value, tolerance=tolerance)


# --- numbers ---


@pytest.mark.parametrize(
    "answer, expected",
    [
        ("2,5", "2,5"),
        ("2.5", "2,5"),
        ("5/2", "2,5"),
        ("2,500", "2,5"),  # decimal comma, not a thousands separator
        ("x = 2,5", "2,5"),
        ("250 000", "250000"),
        ("250 000", "250 000"),  # no-break space
        ("250 000", "250 000"),  # narrow no-break space
        ("250 000", "250 000"),  # thin space
        ("1 000 000", "10^6"),
        ("−3/4", "-3/4"),  # unicode minus
        ("-0,75", "-3/4"),
        ("+-3/4", "-3/4"),
        ("-(-3)", "3"),
        ("3·4", "12"),
        ("3×4", "12"),
        ("2^10", "1024"),
        ("√2", "sqrt(2)"),
        ("2π", "2pi"),
    ],
)
def test_number_formats_that_are_correct(answer, expected):
    assert status(answer, tall(expected)) == "correct"


@pytest.mark.parametrize(
    "answer",
    [
        "2.500",  # 2,5 or 2500?
        "1,2,3",
        "1.234,5",
        "2,",
        "2 3",  # two numbers
        "12 34",  # not a thousands group
        "2e3",  # scientific notation reads as 2·e·3
        "2,5 m",  # units
        "12 %",
    ],
)
def test_ambiguous_or_unit_numbers_are_unchecked(answer):
    result = check_answer(answer, tall("2,5"))
    assert result.status == "unchecked"
    assert result.feedback == UNREADABLE["tall"] == "Vi klarte ikke å lese svaret. Skriv f.eks. 2,5 eller 3/4."


def test_number_feedback():
    assert check_answer("2,5", tall("2,5")).feedback == CORRECT == "Riktig!"
    assert check_answer("−2,5", tall("2,5")).feedback == SIGN == "Ikke helt. Sjekk fortegnet."
    assert check_answer("2,49", tall("2,5")).feedback == NEAR
    assert check_answer("7", tall("2,5")).status == "wrong"
    assert check_answer("2x", tall("2,5")).status == "unchecked"
    assert check_answer("2x", tall("2,5")).feedback == NOT_A_NUMBER


def test_number_tolerance():
    spec = tall("2,5", tolerance=0.01)
    assert status("2,51", spec) == "correct"
    assert status("2,49", spec) == "correct"
    assert status("2,52", spec) == "wrong"
    assert status("2,49", tall("2,5")) == "wrong"  # no tolerance: exact
    assert status("0,333", tall("1/3")) == "wrong"


def test_parse_number_for_kb_tolerances():
    assert parse_number("0,01") == 0.01
    assert parse_number("250 000") == 250000
    assert parse_number("−3/4") == -0.75
    assert parse_number("x") is None
    assert parse_number("sqrt(-1)") is None  # not real


# --- expressions ---


@pytest.mark.parametrize(
    "answer, expected",
    [
        ("2x^2-6x", "2x(x-3)"),
        ("2x·x − 6x", "2x(x-3)"),
        ("x(2x-6)", "2x(x-3)"),
        ("y = 2x^2 - 6x", "2x(x-3)"),
        ("2*x**2-6*x", "2x(x-3)"),
        ("3(x+1)", "3x+3"),
        ("(x+1)(x-1)", "x^2-1"),
        ("x²-1", "(x+1)(x-1)"),
        ("2ab", "2*a*b"),
        ("2 ln x", "ln(x^2)"),
        ("ln(x) + ln(y)", "ln(xy)"),
        ("lg(100x)", "2+lg(x)"),
        ("√(x-5)", "sqrt(x-5)"),  # complex at the sample points, same on both sides
        ("sin(x)/cos(x)", "tan(x)"),
        ("sin(x)^2 + cos(x)^2", "1"),
        ("2πt", "2pi*t"),
        ("e^(2x)", "(e^x)^2"),
        ("x/2", "0,5x"),
        ("n(n+1)/2", "(n^2+n)/2"),
    ],
)
def test_equivalent_expressions(answer, expected):
    assert status(answer, uttrykk(expected)) == "correct"


@pytest.mark.parametrize(
    "answer, expected",
    [
        ("2x^2+6x", "2x(x-3)"),
        ("2x^2-6", "2x(x-3)"),
        ("x^2+1", "(x+1)^2"),
        ("sin(x)", "cos(x)"),
        ("ln(x)+1", "ln(x)"),
    ],
)
def test_non_equivalent_expressions_are_wrong(answer, expected):
    assert status(answer, uttrykk(expected)) == "wrong"


def test_expression_feedback():
    assert check_answer("-2x(x-3)", uttrykk("2x(x-3)")).feedback == SIGN
    assert check_answer("2y(y-3)", uttrykk("2x(x-3)")).feedback == WRONG_LETTER


@pytest.mark.parametrize(
    "answer",
    [
        "x2",  # x² or 2x?
        "(x+1)2",
        "1/2x",  # (1/2)x or 1/(2x)?
        "ln 2x",  # ln(2x) or ln(2)·x?
        "2x +",
        "(x+1",
        "x)",
        "X^2",  # only lowercase letters
        "z+1",  # z is not a whitelisted variable
        "f(x)",
        "abs(x)",
        "x = 2 = 3",
        "|x|",
        "x!",
    ],
)
def test_unreadable_expressions_are_unchecked(answer):
    result = check_answer(answer, uttrykk("2x(x-3)"))
    assert result.status == "unchecked"
    assert result.feedback == UNREADABLE["uttrykk"]


def test_too_few_valid_points_is_unchecked():
    assert status("1/(x-x)", uttrykk("x")) == "unchecked"
    assert status("ln(0x)", uttrykk("x")) == "unchecked"


# --- form: faktorisert ---


@pytest.mark.parametrize(
    "answer, expected, ok",
    [
        ("2x(x-3)", "2x(x-3)", True),
        ("x(2x-6)", "2x(x-3)", True),
        ("(x-3)·2x", "2x(x-3)", True),
        ("-2x(3-x)", "2x(x-3)", True),
        ("2x^2-6x", "2x(x-3)", False),
        ("2(x^2-3x)", "2x(x-3)", False),
        ("(x-1)²", "(x-1)^2", True),
        ("(x-1)(x-1)", "(x-1)^2", True),
        ("x^2-2x+1", "(x-1)^2", False),
        ("2(x-1)", "2(x-1)", True),
        ("2x-2", "2(x-1)", False),
        ("(x+1)(x-1)/2", "(x+1)(x-1)/2", True),
        ("(x^2-1)/2", "(x+1)(x-1)/2", False),
    ],
)
def test_faktorisert(answer, expected, ok):
    result = check_answer(answer, uttrykk(expected, form="faktorisert"))
    assert result.status == ("correct" if ok else "wrong")
    if not ok:
        assert result.feedback == NOT_FACTORED


def test_faktorisert_still_needs_the_right_expression():
    assert status("2x(x+3)", uttrykk("2x(x-3)", form="faktorisert")) == "wrong"


# --- solution sets ---


@pytest.mark.parametrize(
    "answer",
    [
        "x = 4 og x = -2",
        "x = 4 eller x = −2",
        "4; -2",
        "-2, 4",
        "-2,  4",
        "L = {-2, 4}",
        "{4; -2}",
        "x_1 = 4, x_2 = -2",
        "x = 4 ∨ x = -2",
        "4\n-2",
        "4; -2;",
        "8/2; -2",
    ],
)
def test_solution_set_formats(answer):
    assert status(answer, losninger("-2; 4")) == "correct"


def test_decimal_comma_inside_solution_sets():
    assert status("2,5, 1", losninger("1; 2,5")) == "correct"
    assert status("2,5; 1,5", losninger("1,5; 2,5")) == "correct"
    assert status("x = 2,5 og x = 1", losninger("1; 2,5")) == "correct"
    assert status("4,-2", losninger("-2; 4")) == "unchecked"  # list comma or decimal comma?


def test_solution_set_feedback_and_multisets():
    spec = losninger("-2; 4")
    assert check_answer("4", spec).feedback == COUNT
    assert check_answer("4; -2; 0", spec).feedback == COUNT
    assert check_answer("4; 2", spec).feedback == SOME
    assert check_answer("2; -4", spec).feedback == SIGN
    assert status("3; 3", losninger("3; 3")) == "correct"  # double root kept as a multiset
    assert status("3", losninger("3; 3")) == "wrong"
    assert status("3; 4", losninger("3; 3")) == "wrong"


def test_solution_set_extras():
    assert status("x = ±2", losninger("-2; 2")) == "correct"
    assert status("Ingen løsning", losninger("ingen")) == "correct"
    assert status("L = ∅", losninger("ingen")) == "correct"
    assert status("2", losninger("ingen")) == "wrong"
    assert status("1,41; -1,41", losninger("sqrt(2); -sqrt(2)", tolerance=0.01)) == "correct"
    assert status("x = 4 og y", losninger("-2; 4")) == "unchecked"


# --- safety and limits ---


@pytest.mark.parametrize("spec", [tall("2"), uttrykk("x"), losninger("1; 2")])
@pytest.mark.parametrize("answer", ["9^9^9", "9**9**9", "(9^9)^(9^9)", "x^(10^9)", "2^2^2^2^2^2"])
def test_huge_exponents_are_unchecked_quickly(answer, spec):
    start = time.perf_counter()
    result = check_answer(answer, spec)
    assert time.perf_counter() - start < 0.2
    assert result.status == "unchecked"


def test_input_and_tree_limits():
    assert check_answer("x" * 201, uttrykk("x")).feedback == TOO_COSTLY
    assert check_answer("+".join(["x"] * 90), uttrykk("x")).feedback == TOO_COSTLY  # node cap
    assert check_answer("(" * 60 + "x" + ")" * 60, uttrykk("x")).feedback == TOO_COSTLY  # depth cap
    assert check_answer("-" * 100 + "x", uttrykk("x")).feedback == TOO_COSTLY
    assert status("10^400", tall("1")) == "unchecked"  # overflow
    assert status("1/0", tall("1")) == "unchecked"


@pytest.mark.parametrize(
    "answer",
    [
        "__import__('os')",
        "__import__('os').system('ls')",
        "os.system('rm -rf /')",
        "exec('1')",
        "eval('2+2')",
        "lambda: 1",
        "().__class__",
        "x.__class__",
        "open('/etc/passwd')",
        "Symbol('x')",
        "${7*7}",
        "1; import os",
    ],
)
@pytest.mark.parametrize("spec", [tall("2"), uttrykk("x"), losninger("1; 2")])
def test_code_like_input_is_unchecked(answer, spec):
    assert status(answer, spec) == "unchecked"


@pytest.mark.parametrize("answer", ["", "   ", None])
def test_empty_input_is_unchecked(answer):
    assert check_answer(answer, tall("2")) == check_answer("", tall("2"))
    assert check_answer(answer, tall("2")).feedback == EMPTY


def test_tekst_is_never_checked():
    assert check_answer("hva som helst", AnswerSpec("tekst")).feedback == NOT_CHECKABLE
    assert status("", AnswerSpec("tekst")) == "unchecked"


@pytest.mark.parametrize(
    "spec",
    [
        AnswerSpec("tall", "abc"),
        AnswerSpec("tall", "x"),
        AnswerSpec("uttrykk", "x +"),
        AnswerSpec("løsninger", ""),
        AnswerSpec("uttrykk", "x", form="utvidet"),
        AnswerSpec("brøk", "1"),
    ],
)
def test_bad_kb_spec_raises(spec):
    with pytest.raises(ValueError):
        check_answer("1", spec)


def test_deterministic():
    spec = uttrykk("sin(x)+x^3")
    assert {check_answer("x^3+sin(x)", spec) for _ in range(5)} == {check_answer("x^3+sin(x)", spec)}


# --- edge cases (testing-engineer, 2026-12-23) ---


@pytest.mark.parametrize("tolerance", [-0.01, -1.0, float("nan")])
@pytest.mark.parametrize("kind", ["tall", "løsninger"])
def test_negative_or_nan_tolerance_is_a_bad_spec(kind, tolerance):
    # A KB line «tall: 2,5 ± -0,01» passes the KB parser (tolerance is a raw string there); the checker must refuse it
    # like any other bad spec instead of marking every answer, even the exact one, wrong.
    with pytest.raises(ValueError):
        check_answer("2,5", AnswerSpec(kind, "2,5", tolerance=tolerance))


def test_zero_tolerance_means_exact():
    assert status("2,5", tall("2,5", tolerance=0.0)) == "correct"
    assert status("2,500001", tall("2,5", tolerance=0.0)) == "wrong"


def test_small_numbers():
    assert status("0,0001", tall("0,0001")) == "correct"
    assert status("0,0002", tall("0,0001")) == "wrong"
    assert status("0,00001", tall("0,0001")) == "wrong"
    assert status("0,00012", tall("0,0001", tolerance=0.00001)) == "wrong"
    assert status("0,000105", tall("0,0001", tolerance=0.00001)) == "correct"
    assert status("sin(pi)", tall("0")) == "correct"  # float noise around 0 (1e-16) must not count as wrong
    assert status("-0", tall("0")) == "correct"


@pytest.mark.parametrize("answer", ["2e-3", "2e+3", "2,5e-3", "1e-10"])
def test_scientific_notation_is_unchecked_not_wrong(answer):
    # «2e3» is unchecked (it would read as 2·e·3); «2e-3» means 0,002 to the student, so reading it as 2e − 3 and
    # answering «Ikke helt» breaks the rule that unreadable input is never «wrong».
    assert status(answer, tall("0,002")) == "unchecked"


def test_zero_exponent():
    assert status("x^0", uttrykk("1")) == "correct"
    assert status("(x+1)^0", uttrykk("1")) == "correct"
    assert check_answer("x^0", tall("1")).feedback == NOT_A_NUMBER  # a variable is never a number, even if it cancels
    assert status("2^0", tall("1")) == "correct"
    assert status("x^0", uttrykk("x")) == "wrong"


@pytest.mark.parametrize(
    "answer, expected, result",
    [
        ("sin(cos(x))", "sin(cos(x))", "correct"),
        ("sin(cos(x))", "cos(sin(x))", "wrong"),
        ("ln(sqrt(e^x))", "x/2", "correct"),
        ("sqrt(ln(x^2))", "sqrt(2ln(x))", "correct"),
        ("ln(ln(x+3))", "ln(ln(3+x))", "correct"),
        ("e^(ln(x))", "x", "correct"),
        ("sin(sin(sin(sin(sin(sin(sin(sin(x))))))))", "sin(sin(sin(sin(sin(sin(sin(sin(x))))))))", "correct"),
        ("sin(sin(sin(sin(sin(sin(sin(sin(x))))))))", "sin(sin(sin(sin(sin(sin(sin(x)))))))", "wrong"),
        ("sinx", "sin(x)", "correct"),
        ("sin x^2", "sin(x^2)", "correct"),  # power binds tighter than the function name
        ("tan", "x", "unchecked"),  # a function without an argument
    ],
)
def test_nested_functions(answer, expected, result):
    assert status(answer, uttrykk(expected)) == result


def test_duplicate_roots_are_a_multiset_both_ways():
    assert check_answer("3; 3", losninger("3")).feedback == COUNT
    assert check_answer("x = 3", losninger("3; 3")).feedback == COUNT
    assert status("x = 3 og x = 3", losninger("3; 3")) == "correct"
    assert status("x = ±0", losninger("0; 0")) == "correct"
    assert status("4; 4; -2", losninger("-2; 4; 4")) == "correct"
    assert status("4; -2; -2", losninger("-2; 4; 4")) == "wrong"  # same values, wrong multiplicity


@pytest.mark.parametrize(
    "answer, spec",
    [
        ("2.", tall("2")),
        ("2,5.", tall("2,5")),
        ("2. ", tall("2")),
        ("x = 4.", losninger("4")),
        ("x = 4 og x = -2.", losninger("-2; 4")),
        ("2x(x-3).", uttrykk("2x(x-3)")),
    ],
)
def test_trailing_full_stop_is_unchecked_never_wrong(answer, spec):
    # a sentence-ending «.» is not stripped today, so the student gets «unchecked»; see the answer-checker item in TODO.md
    assert status(answer, spec) == "unchecked"


_FUZZ_TOKENS = [
    "x", "y", "n", "a", "b", "t", "e", "pi", "π", "sqrt", "√", "ln", "lg", "sin", "cos", "tan", "(", ")", "^", "**",
    "*", "/", "+", "-", "−", "·", "0", "1", "2", "9", "99", "1000", ",", ".", "; ", " og ", "=", "±", "{", "}", "L =",
    "²", " ", " ", "\n", "ingen", "∅", "x_1 =", "f(x) =",
]


def test_fuzz_never_raises_and_stays_under_50_ms():
    import random

    rng = random.Random(20261223)
    specs = [tall("2,5"), tall("2,5", 0.01), uttrykk("2x(x-3)"), uttrykk("(x-1)^2", "faktorisert"),
             uttrykk("sin(x)^2+ln(x)"), losninger("-2; 4"), losninger("ingen")]
    worst = 0.0
    for i in range(1500):
        mode = i % 4
        if mode == 0:
            text = "".join(rng.choice(_FUZZ_TOKENS) for _ in range(rng.randint(0, 40)))
        elif mode == 1:
            text = "".join(chr(rng.randint(32, 126)) for _ in range(rng.randint(0, 80)))
        elif mode == 2:
            text = "".join(chr(rng.randint(0, 0x2FFF)) for _ in range(rng.randint(0, 60)))
        else:
            text = rng.choice(["9^", "x^", "(", "sin(", "-", "sqrt("]) * rng.randint(1, 60) + "x"
        for spec in specs:
            start = time.perf_counter()
            result = check_answer(text, spec)  # must not raise for any student input
            worst = max(worst, time.perf_counter() - start)
            assert result.status in ("correct", "wrong", "unchecked")
    assert worst < 0.05, f"slowest check took {worst * 1000:.1f} ms"
