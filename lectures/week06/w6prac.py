def fulfil_order(inventory: dict[str, int], order: dict[str, int]) -> None:
    """Deduct each ordered quantity from inventory.

    If an ordered item is already in inventory, reduce its quantity by the
    amount ordered. If it is NOT in inventory, add it to inventory with the
    negative of the amount ordered, recording the shortfall.

    Quantities may go negative. This function does not refuse an order.

    This function MUTATES inventory. It must NOT mutate order.

    >>> inv = {'bolt': 10, 'nut': 4}
    >>> fulfil_order(inv, {'bolt': 3, 'washer': 5})
    >>> inv == {'bolt': 7, 'nut': 4, 'washer': -5}
    True
    >>> inv2 = {'bolt': 2}
    >>> fulfil_order(inv2, {'bolt': 2})
    >>> inv2 == {'bolt': 0}
    True
    """
    for i in order:
        if i not in inventory:
            inventory[i] = 0
        inventory[i] -= order[i]




def backordered_items(inventory: dict[str, int]) -> list[str]:
    """Return a sorted list of the items in inventory with a negative quantity.

    An item at exactly 0 is NOT backordered.

    >>> backordered_items({'bolt': 7, 'washer': -5, 'nut': -1})
    ['nut', 'washer']
    >>> backordered_items({'bolt': 0})
    []
    """
    negative = []
    for i in inventory:
        if inventory[i] < 0:
            negative.append(i)
    return sorted(negative)


def test_both_branches() -> None:
    """Test an order that hits both the in-inventory and not-in-inventory cases."""
    inv = {'bolt': 10, 'nut': 4}
    fulfil_order(inv, {'bolt': 3, 'washer': 5})
    assert inv == {'bolt': 7, 'nut': 4, 'washer': -5}


def test_exact_fit_gives_zero() -> None:
    """Test that ordering exactly the stocked quantity leaves 0, not a missing key."""
    inv = {'bolt': 2}
    fulfil_order(inv, {'bolt': 2})
    assert inv == {'bolt': 0}


def test_oversell_existing_goes_negative() -> None:
    """Test that ordering more than is stocked drives the quantity negative."""
    inv = {'bolt': 1}
    fulfil_order(inv, {'bolt': 4})
    assert inv == {'bolt': -3}


def test_empty_order_leaves_inventory_unchanged() -> None:
    """Test that an empty order mutates nothing."""
    inv = {'bolt': 5}
    fulfil_order(inv, {})
    assert inv == {'bolt': 5}


def test_empty_inventory_all_negative() -> None:
    """Test an order against an empty inventory."""
    inv = {}
    fulfil_order(inv, {'bolt': 2, 'nut': 3})
    assert inv == {'bolt': -2, 'nut': -3}


def test_zero_quantity_ordered() -> None:
    """Test that ordering 0 of an unstocked item still creates the key."""
    inv = {'bolt': 5}
    fulfil_order(inv, {'bolt': 0, 'nut': 0})
    assert inv == {'bolt': 5, 'nut': 0}


def test_untouched_items_survive() -> None:
    """Test that items not named in the order are left alone."""
    inv = {'bolt': 1, 'nut': 2, 'screw': 3}
    fulfil_order(inv, {'nut': 1})
    assert inv == {'bolt': 1, 'nut': 1, 'screw': 3}


def test_order_is_not_mutated() -> None:
    """Test that fulfil_order does not mutate its second argument."""
    inv = {'bolt': 10}
    order = {'bolt': 3, 'washer': 5}
    fulfil_order(inv, order)
    assert order == {'bolt': 3, 'washer': 5}


def test_returns_none() -> None:
    """Test that fulfil_order returns None."""
    inv = {'bolt': 1}
    assert fulfil_order(inv, {'bolt': 1}) is None


def test_backordered_items() -> None:
    """Test backordered_items on a mix, on a zero, and on an empty dict."""
    assert backordered_items({'b': 7, 'w': -5, 'n': -1}) == ['n', 'w']
    assert backordered_items({'a': 0}) == []
    assert backordered_items({}) == []

if __name__ == '__main__':
    import doctest
    doctest.testmod()

    import pytest
    pytest.main([__file__, '-v'])
