def extended_euclidean_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return the gcd of a and b, and integers p and q such that
    gcd(a, b) == p * a + b * q.

    Preconditions:
    - a >= 0
    - b >= 0

    >>> extended_euclidean_gcd(10, 3)
    (1, 1, -3)
    """
    x, y = a, b

    px, qx = 1, 0
    py, qy = 0, 1

    while y != 0:
        # assert math.gcd(x, y) == math.gcd(a, b)  # L.I. 1
        assert x == px * a + qx * b                # L.I. 2
        assert y == py * a + qy * b                # L.I. 3

        q, r = divmod(x, y)  # equivalent to q, r = (x // y, x % y)
        x, y = y, r

        px, qx, py, qy = py, qy, px - q * py, qx - q * qy

    return x, px, qx


def modular_inverse(a: int, n: int) -> int:
    """Return the inverse of a modulo n, in the range 0 to n - 1 inclusive.

    Preconditions:  (TODO: fill this in!)
    - a >= 0
    - n > 0
    - math.gcd (a,n) == 1

    Postconditions:  (TODO: fill this in!)
    - 0 <= modular_inverse (a,n) < n
    - (a * modular_inverse(a,n)) % n == 1%n

    >>> modular_inverse(10, 3)  # 10 * 1 is equivalent to 1 modulo 3
    1
    >>> modular_inverse(3, 10)  # 3 * 7 is equivalent to 1 modulo 10
    7
    """
    gcd, p, q = extended_euclidean_gcd(a,n)
    return p % n

def modular_divide(a: int, b: int, n: int) -> int:
    """Return an integer k such that ak is equivalent to b modulo n.

    The return value k should be between 0 and n-1, inclusive.

    Preconditions:
    - a >= 0
    - b >= 0
    - n > 0
    - math.gcd(a,n) == 1

    Postconditions:
    - 0 <= modular_divide(a, b, n) < n - 1
    - (a * modular_divide(a,b,n)) % n == b % n

    >>> modular_divide(7, 6, 11)  # 7 * 4 is equivalent to 6 modulo 11
    4
    """
    return (b * modular_inverse(a, n)) % n
