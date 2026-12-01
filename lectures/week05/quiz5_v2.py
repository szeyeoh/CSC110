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

# You are given the following dataclass for a course at U of T. The course code
# should be exactly 6 characters, the number of enrolled students should be
# at least 0 and at most the maximum enrolment of the course, and the maximum
# enrolment should be at least 10. You must write these representation
# invariants in the docstring of the dataclass so that they can be checked
# automatically by PythonTA.


@dataclass
class Course:
    """A record for a course listing at the University of Toronto.

    Instance Attributes:
        - course_code: the course code
        - course_name: the full name of the course
        - max_students: the maximum enrolment for the course
        - enrolled_students: the number of students currently enrolled

    # TODO: Complete the representation invariants (stated above)
    # Hint: if you are trying to refer to an instance attribute, don't forget
    # the "self."
    Representation Invariants:
    len(self.course_code) == 6
    0 <= min(self.enrolled_students) <= self.max_students
    """
    course_code: str
    course_name: str
    max_students: int
    enrolled_students: int


###############################################################################
# Part 2: For loops
###############################################################################

# Complete the function body below. You may use the EXAMPLE_DATA variable for
# testing. You must use for loops to complete this function, and
# comprehensions are not permitted.

EXAMPLE_DATA = [
    Course('CSC110', 'Foundations of Computer Science I', 430, 387),
    Course('CSC196', 'Great Ideas in Computing', 25, 21),
    Course('MAT148', 'Calculus I with Proofs', 1000, 800),
    Course('CSC486', 'Knowledge Representation and Reasoning', 80, 70),
]


def average_fullness_above_threshold(data: list[Course], threshold: int) -> float:
    """Return the average fullness (as a fraction between 0 and 1) of all
    courses in data whose max enrolment is greater than threshold.

    Return 0.0 if no courses meet the threshold criteria.

    >>> average_fullness_above_threshold(EXAMPLE_DATA, 900)
    0.8
    >>> average_fullness_above_threshold(EXAMPLE_DATA, 1000)
    0.0
    >>> average_fullness_above_threshold(EXAMPLE_DATA, 0)
    0.85375
    """
    accum_max = 0.0
    count_so_far = 0
    for x in data:
     if x.max_students > threshold:
            accum_max += (x.enrolled_students/x.max_students)
            count_so_far += 1
    if count_so_far == 0:
        return 0.0
    return round(accum_max/count_so_far, 5)



if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)
