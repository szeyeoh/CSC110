"""CSC110 Fall 2026 Chapter 5 Quiz

Instructions (READ THIS FIRST!)
===============================

This Python file contains instructions for this checkpoint quiz. There are two
parts. The first is to complete the representation invariants for a dataclass,
and the second is to complete a function body. The comments in this file contain
further instructions on how to complete the functions.

Copyright and Usage Information
===============================

This file is provided solely for the personal and private use of students
taking CSC110 at the University of Toronto St. George campus. All forms of
distribution of this code, whether as given or with any changes, are
expressly prohibited. For more information on copyright for CSC110 materials,
please consult our Course Syllabus.

This file is Copyright (c) 2026 CSC110 Teaching Team
"""

from dataclasses import dataclass


###############################################################################
# Part 1: Representation invariants
###############################################################################

# You are given the following dataclass for a Book in a bookstore. Books should
# not have negative prices and their genre should be either "Romance",
# "Fantasy", "Mystery", or "Science Fiction" (case matters!). You must write
# these representation invariants in the docstring of the dataclass so that they
# can be checked automatically by PythonTA.

@dataclass
class Book:
    """A record for a book at a book store.

    Instance Attributes:
        - title: the title of the book
        - author: the author of the book
        - price: the price of the book
        - in_stock: whether the book is in stock
        - genre: the genre that the book falls under

    # TODO: Complete the representation invariants (stated above)
    # Hint: if you are trying to refer to an instance attribute, don't forget
    # the "self."
    Representation Invariants:
    self.price >= 0.0
    - self.genre in {'Romance', 'Fantasy', 'Mystery', 'Science Fiction'}
    """

    title: str
    author: str
    price: float
    in_stock: bool
    genre: str


###############################################################################
# Part 2: For loops
###############################################################################

# Complete the function body below. You may use the EXAMPLE_DATA variable for
# testing. You must use for loops to complete this function, and
# comprehensions are not permitted.

EXAMPLE_DATA = [
    Book("Name of the Wind", "Patrick Rothfuss", 14.99, False, "Fantasy"),
    Book("Dark Matter", "Blake Crouch", 34.0, True, "Science Fiction"),
    Book("Red Rising", "Pierce Brown", 21.21, True, "Science Fiction"),
]


def average_price_of_genre(data: list[Book], genre: str) -> float:
    """Return the average price of all IN STOCK books in data that belong to genre,
    or 0.0 if no books are found.

    >>> average_price_of_genre(EXAMPLE_DATA, 'Fantasy')
    0.0
    >>> average_price_of_genre(EXAMPLE_DATA, 'Science Fiction')
    27.605
    """
    prices_so_far = 0.0
    num_of_books = 0
    for x in data:
        if x.in_stock == True:
          if x.genre == genre:
            prices_so_far += x.price
            num_of_books += 1
          else:
             return 0.0

    return round(prices_so_far / num_of_books, 5)


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)
