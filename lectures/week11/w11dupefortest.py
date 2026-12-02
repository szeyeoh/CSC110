from typing import Any

class EmptyStackError(Exception):
    """Exception raised when calling pop on an empty stack."""


    def __str__(self) -> str:
        return "Popping an empty stack"

class Stack:
    items : list
    def __init__(self) -> None:
        """Initialize a new empty stack."""
        self.items = []

    def is_empty(self) -> bool:
        """Return whether this stack contains no items."""
        self.items == []

    def push(self, item: Any) -> None:
        """Add a new element to the top of this stack."""
        self.items.append(item)

    def pop(self) -> Any:
        """Remove and return the element at the top of this stack
    Precondition: not self.is_empty()
    """
        if self.is_empty:
            raise EmptyStackError
        else:
            self.items.pop()


def is_balanced(line: str)->bool:
        """Return whether <line> contains balanced parentheses.
        Ignore square and curly brackets.
        >>> is_balanced('(a * (3 + b))')
        True
        >>> is_balanced('(a * (3 + b]]') # Note that the two ']'s don't matter.
        False
        >>> is_balanced('1 + 2(x - y)}') # Note that the '}' doesn't matter.
        True
        >>> is_balanced('3 - (x')
        False
        """
        s = Stack()
        for char in line:
            if char == '(':
                s.push('(')
            elif char == ')':
                if s.is_empty:
                    raise EmptyStackError
                else:
                    s.pop()
        return s.is_empty()


def size(s: Stack) -> int:
    """Return the number of items in s.

    >>> s = Stack()
    >>> size(s)
    0
    >>> s.push('hi')
    >>> s.push('more')
    >>> s.push('stuff')
    >>> size(s)
    3
    """
    count = 0
    tempstack = Stack()

    while not s.is_empty:
        tempstack.push(s.pop())
        count += 1
    while not tempstack.is_empty:
        s.push(tempstack.pop())

    return count

class Queue:
    """A first-in-first-out (FIFO) queue of items.

    Stores data in a first-in, first-out order. When removing an item from the
    queue, the least recently-added item is the one that is removed.

    >>> q = Queue()
    >>> q.is_empty()
    True
    >>> q.enqueue('hello')
    >>> q.is_empty()
    False
    >>> q.enqueue('goodbye')
    >>> q.dequeue()
    'hello'
    >>> q.dequeue()
    'goodbye'
    >>> q.is_empty()
    True
    """
    # Private Instance Attributes:
    #   - _items: The items stored in this queue. The front of the list represents
    #             the front of the queue.
    _items: list

    def __init__(self) -> None:
        """Initialize a new empty queue."""
        self.items = []


    def is_empty(self) -> bool:
        """Return whether this queue contains no items.
        """
        self.items == []

    def enqueue(self, item: Any) -> None:
        """Add <item> to the back of this queue.
        """
        self.items.append(item)

    def dequeue(self) -> Any:
        """Remove and return the item at the front of this queue.

        Preconditions:
            - not self.is_empty()
        """
        return self.items.pop(0)


class PriorityQueueUnsorted:
    """A queue of items that can be dequeued in priority order.

    When removing an item from the queue, the highest-priority item is the one
    that is removed.

    >>> pq = PriorityQueueUnsorted()
    >>> pq.is_empty()
    True
    >>> pq.enqueue(1, 'hello')
    >>> pq.is_empty()
    False
    >>> pq.enqueue(5, 'goodbye')
    >>> pq.enqueue(2, 'hi')
    >>> pq.dequeue()
    'goodbye'
    """
    # Private Instance Attributes:
    #   - _items: A list of the items in this priority queue.
    #             Each element is a 2-element tuple where the first element is
    #             the priority and the second is the item.

    _items: list[tuple[int, Any]]

    def __init__(self) -> None:
        """Initialize a new and empty priority queue."""
        self.items = []

    def is_empty(self) -> bool:
        """Return whether this priority queue contains no items.
        """
        self.items == []

    def enqueue(self, priority: int, item: Any) -> None:
        """Add the given item with the given priority to this priority queue.
        """
        self.items.append((priority, item))

    def dequeue(self) -> Any:
        """Remove and return the element of this priority queue with the highest priority.

        Preconditions:
            - not self.is_empty()
        """
        index_of_highest = self.items[0][0]
        for i in range (1, len(self.items)):
            if self.items[i][0] > self.items[index_of_highest][0]:
                index_of_highest = i
        return self.items.pop(index_of_highest)[1]

"""CSC110 Tutorial 10: Running-Time Analysis and Abstract Data Types, Exercise 3

Module Description
==================
This module contains the ListMap class that you must complete to be a
concrete definition of the Mapping ADT.

Copyright and Usage Information
===============================

This file is provided solely for the personal and private use of students
taking CSC110 at the University of Toronto St. George campus. All forms of
distribution of this code, whether as given or with any changes, are
expressly prohibited. For more information on copyright for CSC110 materials,
please consult our Course Syllabus.

This file is Copyright (c) 2026 CSC110 Teaching Team
"""
from typing import Any


class ListMap:
    """An implementation of the Mapping ADT using a list."""
    # Private Instance Attributes:
    #   - _pairs: A list of tuples, where each tuple stores a (key, value) pair
    #             in the mapping.
    _pairs: list[tuple[Any, Any]]

    def __init__(self) -> None:
        """Initialize a new empty mapping."""
        self.pairs = []

    def size(self) -> int:
        """Return the number of key-value pairs in this mapping."""
        len(self.pairs)


    def assign(self, key: Any, new_value: Any) -> None:
        """Assign the given key to the given value in this mapping.

        The given value replaces any existing corresponding value if the key was
        already in this mapping.
        """
        for i in range(len(self.pairs)):
            if self.pairs[i][0] == key:
                self.pairs[i] = (key, new_value)
                return
        self.pairs.append((key, new_value))



    def lookup(self, key: Any) -> Any:
        """Look up the corresponding value for this key in this mapping.

        Raise a KeyError if key is not in this mapping.

        >>> m = ListMap()
        >>> m.assign('a', 1)
        >>> m.assign('b', 2)
        >>> m.assign('c', 3)
        >>> m.lookup('b')
        2
        """
        for i in range(len(self.pairs)):
            if self.pairs[i][0] == key:
                return self.pairs[i][1]
        raise KeyError

    def pop(self, key: Any) -> Any:
        """Remove and return the corresponding value of the given key from this mapping.

        Raise a KeyError if key is not in this mapping.

        >>> m = ListMap()
        >>> m.assign('a', 1)
        >>> m.assign('b', 2)
        >>> m.assign('c', 3)
        >>> m.pop('b')
        2
        >>> m.size()
        2
        """
        for i in range(len(self.pairs)):
            if self.pairs[i][0] == key:
                return self.pairs.pop(i)[1]
        raise KeyError

if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)

def second_from_top(s: Stack) -> Any:
    """Return the 2nd item from the top of s without changing s.

    Preconditions:
    - s has at least 2 items

    >>> s = make_stack([10, 20, 30])
    >>> second_from_top(s)
    20
    >>> s.pop(), s.pop(), s.pop(), s.is_empty()
    (30, 20, 10, True)
    """
    first = s.pop()
    second = s.pop()
    s.push(second)
    s.push(first)
    return second


def size(s: Stack) -> int:
    """Return the number of items in s without changing s.

    >>> s = make_stack(['a', 'b', 'c'])
    >>> size(s)
    3
    >>> size(Stack())
    0
    >>> second_from_top(s)
    'b'
    """
    count = 0
    tempstack = Stack()

    while not s.is_empty:
        tempstack.push(s.pop())
        count += 1

    while not tempstack.is_empty:
        s.push(tempstack.pop())

    return count


def get_bottom(s: Stack) -> Any:
    """Return the bottom item of s without changing s.

    Preconditions:
    - not s.is_empty()

    >>> s = make_stack([1, 2, 3])
    >>> get_bottom(s)
    1
    >>> s.pop()
    3
    """
    tempstack = Stack()
    while not s.is_empty:
        tempstack.push(s.pop())

    bottom = tempstack.pop()

    while not tempstack.is_empty:
        s.push(tempstack.pop())

    return bottom

def kth_from_top(s: Stack, k: int) -> Any:
    """Return the k-th item from the top of s (k = 1 is the top), s unchanged.

    Preconditions:
    - 1 <= k <= the number of items in s

    >>> s = make_stack([1, 2, 3, 4])
    >>> kth_from_top(s, 1), kth_from_top(s, 3), kth_from_top(s, 4)
    (4, 2, 1)
    >>> s.pop()
    4
    """
    tempstack = Stack()
    i = 0
    while i < k:
        tempstack.push(s.pop())
        i += 1

    k_th = tempstack.pop()
    s.push(k_th)
    while not tempstack.is_empty:
        s.push(tempstack.pop())
    return k_th



def insert_at_bottom(s: Stack, item: Any) -> None:
    """Mutate s so that item is at the bottom; other items keep their order.

    >>> s = make_stack([1, 2])
    >>> insert_at_bottom(s, 0)
    >>> s.pop(), s.pop(), s.pop(), s.is_empty()
    (2, 1, 0, True)
    """
    tempstack = []
    while not s.is_empty:
        tempstack.append(s.pop())

    s.push(item)
    while not tempstack == []:
        s.push(tempstack)




def reverse(s: Stack) -> None:
    """Mutate s so its items are in the opposite order.

    >>> s = make_stack([1, 2, 3])
    >>> reverse(s)
    >>> s.pop(), s.pop(), s.pop()
    (1, 2, 3)
    """
    # TODO: write your implementation here


def remove_all(s: Stack, target: Any) -> int:
    """Remove every occurrence of target from s, keeping the other items in
    order, and return how many items were removed.

    >>> s = make_stack([5, 1, 5, 2, 5])
    >>> remove_all(s, 5)
    3
    >>> s.pop(), s.pop(), s.is_empty()
    (2, 1, True)
    """
    # TODO: write your implementation here


def copy_stack(s: Stack) -> Stack:
    """Return a new stack with the same items in the same order; s unchanged.

    >>> s = make_stack([1, 2, 3])
    >>> c = copy_stack(s)
    >>> c is s
    False
    >>> c.pop(), c.pop(), c.pop(), c.is_empty()
    (3, 2, 1, True)
    >>> s.pop(), s.pop(), s.pop(), s.is_empty()
    (3, 2, 1, True)
    """
    # TODO: write your implementation here


def is_balanced(text: str) -> bool:
    """Return whether the brackets ()[]{} in text are balanced.

    >>> is_balanced('([]{})')
    True
    >>> is_balanced('([)]')
    False
    >>> is_balanced('((')
    False
    >>> is_balanced(')')
    False
    >>> is_balanced('a(b)c')
    True
    """
    # TODO: write your implementation here
