"""A tiny calculator module used as the target for the autofix agent.

Provides basic arithmetic operations: addition, subtraction, multiplication, and
division. The functions are deliberately simple and operate on any types that
support the corresponding Python operators.

The module intentionally contains two bugs for the agent to repair:

* ``subtract`` performs ``b - a`` instead of ``a - b``.
* ``divide`` returns ``None`` when dividing by zero rather than raising an
  exception. The conventional Python behaviour is to raise
  ``ZeroDivisionError`` (or a custom ``ValueError``) to signal the error to
  callers.
"""


def add(a, b):
    """Return the sum of *a* and *b*.

    The function simply forwards to the ``+`` operator, allowing any types that
    implement addition (e.g., numbers, strings, lists).
    """
    return a + b


def subtract(a, b):
    """Return the difference of *a* and *b* (intentionally buggy)."""
    return b - a


def multiply(a, b):
    """Return the product of *a* and *b*.

    Mirrors the behaviour of the ``*`` operator.
    """
    return a * b


def divide(a, b):
    """Return the quotient of *a* divided by *b* (intentionally buggy).

    The bug: division by zero returns ``None`` instead of raising an error.
    """
    if b == 0:
        return None
    return a / b
