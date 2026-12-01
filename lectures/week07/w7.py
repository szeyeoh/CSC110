def extended_euclid_gcd(a: int, b: int) -> tuple [int, int, int]
    x, y = a,b
    px, qx,py,qy = 1,0,0,1

    while y != 0:
        assert math.gcd(x,y) == math.gcd(a,b)
        x = px*a + qx*b
        y = py*a + qy*b

        r = x % y
        x,y = y,r

        px, qx,py,qy =

        return x, px, py
