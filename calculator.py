"""A tiny calculator module used as the target for the autofix agent.

Provides basic arithmetic operations: addition, subtraction, multiplication, and
division. The functions are deliberately simple and operate on any types that
support the corresponding Python operators.

``divide`` raises ``ValueError`` when the divisor is zero so that callers are
notified of the invalid operation instead of receiving a misleading result.
"""


def add(a, b):
    """Return the sum of *a* and *b*.

    The function simply forwards to the ``+`` operator, allowing any types that
    implement addition (e.g., numbers, strings, lists).
    """
    return a + b


def subtract(a, b):
    """Return the difference of *a* and *b*."""
    return a - b


def multiply(a, b):
    """Return the product of *a* and *b*.

    Mirrors the behaviour of the ``*`` operator.
    """
    return a * b


def divide(a, b):
    """Return the quotient of *a* divided by *b*.

    Raises ``ValueError`` when *b* is zero.
    """
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b
