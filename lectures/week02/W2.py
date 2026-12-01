def distance(x1 = float, y1 = float, x2 = float, y2 = float) -> float:
    """Return the distance between points (x1, y1) and (x2,y2), rounded to one decimal place

    >>> distance (0.0, 0.0, 3.0, 4.0)
    5.0
    >>> distance (0.0, 0.0, 1.0, 1.0)
    1.4
    """
    d = ((x2-x1)**2+(y2-y1)**2)**0.5
    return round(d,1)

def sum_in_list(num1: float, num2: float, lst : list) --> bool
    return sum(num1, num2) in lst
