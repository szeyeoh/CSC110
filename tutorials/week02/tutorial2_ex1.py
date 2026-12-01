"""CSC110 Tutorial 2: Functions, Logic, and Autocorrecting with Predicates (Exercise 1)

Module Description
==================
Write your functions for Exercise 1 in this file. Note that you're responsible
for the entire function design, following the steps of the Function Design Recipe.

Copyright and Usage Information
===============================

This file is provided solely for the personal and private use of students
taking CSC110 at the University of Toronto St. George campus. All forms of
distribution of this code, whether as given or with any changes, are
expressly prohibited. For more information on copyright for CSC110 materials,
please consult our Course Syllabus.

This file is Copyright (c) 2026 CSC110 Teaching Team
"""

def average_length(num: list[str]) -> float:
    """Return the average length of strings, -1.0 if list is empty
    >>>num=['champagne', 'supernova', 'in the sky']
    8
    """
    if len(num) > 0:
        return sum(x)/len(num) for x in num
    else:
