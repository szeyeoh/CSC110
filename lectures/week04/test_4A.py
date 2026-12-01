from hypothesis.strategies import integers
from hypothesis import given


def is_even(value: int) -> bool:
    """Return whether value is divisible by 2."""
    return value % 2 == 0


def divides(d: int, n: int) -> bool:
    """Return whether d divides n.

    >>> divides(3, 9)   # Is 9 divisible by 3? (Yes)
    True
    >>> divides(3, 10)  # Is 10 divisible by 3? (No)
    False
    """
    if d == 0:
        return n == 0
    else:
        return n % d == 0


def test_is_even_true() -> None:
    """Test is_even on an even number."""
    assert is_even(2)


def test_is_even_false() -> None:
    """Test is_even on an odd number."""
    assert not is_even(3)


@given(x=integers())
def test_is_even_2x(x: int) -> None:
    """Test that is_even(2 * x) always returns True."""
    assert is_even(2 * x)


@given(n=integers())
def test_a(n: int) -> None:
    """Test the following property of the divides function:

    For all integers n, 2 divides (2 * n).
    (This is very similar to our `is_even` example.)
    """
    assert divides(2, 2 * n)


@given(n=integers(), d=integers())
def test_b(n: int, d: int) -> None:
    """Test the following property of the divides function:

    For all integers n and d, d divides (d * n).
    """
    assert divides(d, d * n)


@given(n=integers(min_value=1), d=integers(min_value=1))
def test_c(n: int, d: int) -> None:
    """Test the following property of the divides function:

    For all integers n and d, if d divides n, then d <= n.
    """
    assert not divides(d, n) or d <= n

    # This is another way of expressing the implication
    if divides(d, n):
        # If divides(d, n) is false, then we don't care what d <= n is
        assert d <= n

if __name__ == '__main__':
    import pytest
    pytest.main(['lectures/week04/test_4A.py'])
