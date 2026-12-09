"""GUI-independent calculator logic (immediate-execution, like a pocket calculator)."""

from __future__ import annotations

from decimal import Decimal, DivisionByZero, InvalidOperation, getcontext

getcontext().prec = 28

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}
SYMBOLS = {"+": "+", "-": "−", "*": "×", "/": "÷"}
MAX_DIGITS = 16


def format_decimal(value: Decimal) -> str:
    """Render a Decimal without exponent noise or trailing zeros."""
    if value == value.to_integral_value() and abs(value) < Decimal(10) ** 20:
        return str(int(value))
    text = format(value.normalize(), "f") if abs(value) >= Decimal("1e-12") else format(value, ".10E")
    return text


class Calculator:
    """State machine. Feed it key presses; read `display` and `expression`."""

    def __init__(self) -> None:
        self.clear()

    def clear(self) -> None:
        self.display = "0"
        self.expression = ""
        self._acc: Decimal | None = None
        self._op: str | None = None
        self._fresh = True  # next digit starts a new number
        self.error = False

    # -- helpers ---------------------------------------------------------
    def _value(self) -> Decimal:
        return Decimal(self.display)

    def _set_result(self, value: Decimal) -> None:
        self.display = format_decimal(value)

    def _compute(self) -> bool:
        """Apply pending operation to the display value. Returns False on error."""
        if self._op is None or self._acc is None:
            return True
        try:
            self._set_result(OPERATIONS[self._op](self._acc, self._value()))
        except (DivisionByZero, InvalidOperation):
            self.clear()
            self.display = "Cannot divide by zero"
            self.error = True
            return False
        return True

    def _recover(self) -> None:
        if self.error:
            self.clear()

    # -- key handlers ----------------------------------------------------
    def digit(self, d: str) -> None:
        self._recover()
        if self._fresh:
            self.display = d
            self._fresh = False
            if self._op is None:
                self.expression = ""
        elif len(self.display.replace("-", "").replace(".", "")) < MAX_DIGITS:
            self.display = d if self.display == "0" else self.display + d

    def decimal_point(self) -> None:
        self._recover()
        if self._fresh:
            self.display, self._fresh = "0.", False
            if self._op is None:
                self.expression = ""
        elif "." not in self.display:
            self.display += "."

    def operator(self, op: str) -> None:
        if self.error:
            return
        if self._op is not None and not self._fresh:
            if not self._compute():
                return
        self._acc = self._value()
        self._op = op
        self._fresh = True
        self.expression = f"{self.display} {SYMBOLS[op]}"

    def equals(self) -> None:
        if self.error or self._op is None:
            return
        left = self.display if self._acc is None else format_decimal(self._acc)
        right = self.display
        sym = SYMBOLS[self._op]
        if self._compute():
            self.expression = f"{left} {sym} {right} ="
            self._acc, self._op, self._fresh = None, None, True

    def negate(self) -> None:
        if self.error or self.display == "0":
            return
        self.display = self.display[1:] if self.display.startswith("-") else "-" + self.display

    def percent(self) -> None:
        if self.error:
            return
        self._set_result(self._value() / 100)
        self._fresh = True

    def backspace(self) -> None:
        if self.error:
            self.clear()
            return
        if self._fresh:
            return
        self.display = self.display[:-1]
        if self.display in ("", "-"):
            self.display = "0"
