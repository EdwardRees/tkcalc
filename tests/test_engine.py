import pytest

from tkcalc.engine import Calculator


def press(calc, keys):
    for k in keys:
        if k.isdigit():
            calc.digit(k)
        elif k == ".":
            calc.decimal_point()
        elif k == "=":
            calc.equals()
        else:
            calc.operator(k)
    return calc.display


@pytest.mark.parametrize("keys,expected", [
    ("2+3=", "5"),
    ("9-10=", "-1"),
    ("6*7=", "42"),
    ("1/4=", "0.25"),
    ("0.1+0.2=", "0.3"),
    ("2+3*4=", "20"),  # immediate execution
    ("5+=", "10"),
    ("12", "12"),
    ("007", "7"),
])
def test_arithmetic(keys, expected):
    assert press(Calculator(), keys) == expected


def test_divide_by_zero_then_recovers():
    c = Calculator()
    assert press(c, "5/0=") == "Cannot divide by zero"
    c.digit("3")
    assert c.display == "3"


def test_single_decimal_point():
    c = Calculator()
    press(c, "1.2.3")
    assert c.display == "1.23"


def test_negate_percent_backspace_clear():
    c = Calculator()
    press(c, "50")
    c.percent()
    assert c.display == "0.5"
    c.negate()
    assert c.display == "-0.5"
    c.backspace()  # results are not editable
    assert c.display == "-0.5"
    c.clear()
    assert c.display == "0" and c.expression == ""


def test_new_number_after_equals():
    c = Calculator()
    press(c, "2+3=")
    c.digit("7")
    assert c.display == "7"


def test_digit_limit():
    c = Calculator()
    press(c, "1" * 30)
    assert len(c.display) == 16


def test_backspace_edits_typed_number():
    c = Calculator()
    press(c, "123")
    c.backspace()
    assert c.display == "12"
    c.backspace(); c.backspace()
    assert c.display == "0"
