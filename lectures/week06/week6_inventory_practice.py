"""CSC110 Week 6 Practice: Index-Based Loops and Nested Loops

Inventory theme. Complete each function body.

Rules:
- NO comprehensions. Every function must use a for loop.
- Write x = x + 1, not x += 1 (matches the course notes and reference sheet).
- Run this file to check your work with doctest.
"""


def process_purchases(stock: dict[str, int], purchases: list[str]) -> list[str]:
    """Process each item in purchases, in order. If the item is in stock with a
    quantity above 0, reduce its quantity by 1 and record it as fulfilled.

    Return the list of fulfilled items, in the order they were fulfilled.

    Note: this function MUTATES stock.

    >>> s = {'apple': 2, 'pear': 0}
    >>> process_purchases(s, ['apple', 'pear', 'apple', 'apple', 'fig'])
    ['apple', 'apple']
    >>> s == {'apple': 0, 'pear': 0}
    True
    """
    fulfilled = []
    for item in purchases:
        if item in stock and stock[item] > 0:
            stock[item] = stock[item] - 1
            fulfilled.append(item)
    return fulfilled


def first_out_of_stock(quantities: list[int]) -> int:
    """Return the index of the first 0 in quantities, or -1 if there is none.

    >>> first_out_of_stock([4, 3, 0, 7])
    2
    >>> first_out_of_stock([1, 2])
    -1
    """
    for i in range(len(quantities)):
        if quantities[i] == 0:
            return i
    return -1




def restock_dips(quantities: list[int]) -> list[int]:
    """Return the indexes at which the quantity dropped from the previous day.

    quantities[i] is the stock level on day i.

    >>> restock_dips([5, 3, 3, 8, 1])
    [1, 4]
    >>> restock_dips([1, 2, 3])
    []
    """
    index = []
    for i in range (1, len(quantities)):
        if quantities[i] < quantities[i-1]:
            index.append(i)
    return index



def total_per_store(stores: list[list[int]]) -> list[int]:
    """Return the total stock held by each store.

    stores[i] is the list of quantities held by store i.

    >>> total_per_store([[1, 2], [10], []])
    [3, 10, 0]
    """
    sum_after = []
    for i in stores:
        if i != []:
            sum_after.append(sum(i))
        else:
            sum_after.append(0)
    return sum_after


def combined_stock(stores: list[dict[str, int]]) -> dict[str, int]:
    """Return a dict mapping each item to its total quantity across all stores.

    >>> combined_stock([{'a': 1, 'b': 2}, {'b': 3, 'c': 4}]) == {'a': 1, 'b': 5, 'c': 4}
    True
    >>> combined_stock([]) == {}
    True
    """
    total_quantity = {}
    for i in range(len(stores)):
        for x in stores[i]:
            if x not in total_quantity:
                total_quantity[x] = 0
            total_quantity[x] += stores[i][x]
    return total_quantity


def can_fulfil_all(stock: dict[str, int], order: dict[str, int]) -> bool:
    """Return whether every item in order is available in stock in a
    sufficient quantity.

    >>> can_fulfil_all({'a': 5, 'b': 1}, {'a': 2})
    True
    >>> can_fulfil_all({'a': 5}, {'a': 9})
    False
    >>> can_fulfil_all({'a': 5}, {'z': 1})
    False
    >>> can_fulfil_all({'a': 1}, {})
    True
    """

    for i in order:
        if i not in stock:
            return False
        elif order[i] > stock[i]:
            return False
    return True




def apply_order(stock: dict[str, int], order: dict[str, int]) -> None:
    """Subtract each ordered quantity from the matching item in stock.

    Preconditions:
      - can_fulfil_all(stock, order)
    """
    # TODO: complete this function body


def test_apply_order() -> None:
    """Test that apply_order subtracts the ordered quantities from stock."""
    # TODO: write this test. apply_order returns None, so the assert must
    # mention the variable, not the call.


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
