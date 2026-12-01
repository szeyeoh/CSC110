"""CSC110 Tutorial 5: Data Classes and Loops, Exercise 2

Module Description
==================
This module contains a function with a for loop, but that has an error!
Follow the instructions on the tutorial handout to learn about how to use
the VS Code Python debugger to step through the function code line by line and
identify the error!

NOTE: since the code is fairly simple, you might be able to figure out
the error without running the VS Code debugger. Remember that the point
of this exercise isn't really to find the error, but to get you used to
using the VS Code Python debugger so that you can use it on future course work!

Copyright and Usage Information
===============================

This file is provided solely for the personal and private use of students
taking CSC110 at the University of Toronto St. George campus. All forms of
distribution of this code, whether as given or with any changes, are
expressly prohibited. For more information on copyright for CSC110 materials,
please consult our Course Syllabus.

This file is Copyright (c) 2026 CSC110 Teaching Team
"""


def sum_evens(numbers: list[int]) -> int:
    """Return the sum of the even numbers in numbers.

    >>> sum_evens([6, 15, 20])
    26
    """
    sum_so_far = 0

    for number in numbers:
        if number % 3 == 0:
            sum_so_far = sum_so_far + number

    return sum_so_far

if __name__ == '__main__':
    print(sum_evens([6, 15, 20]))
