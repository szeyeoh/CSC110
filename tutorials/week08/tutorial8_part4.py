"""CSC110 Tutorial 8: Asymptotic Notation and Algorithm Running-Time Analysis, Exercise 4

Module Description
==================
This module contains code for the timing experiments you'll run on the brute-force
algorithm for breaking the Diffie-Hellman key exchange.

Copyright and Usage Information
===============================

This file is provided solely for the personal and private use of students
taking CSC110 at the University of Toronto St. George campus. All forms of
distribution of this code, whether as given or with any changes, are
expressly prohibited. For more information on copyright for CSC110 materials,
please consult our Course Syllabus.

This file is Copyright (c) 2026 CSC110 Teaching Team
"""
import csv
import timeit

# NOTE: the following import-from statement is necessary to the last part of
# this exercise (creating scatterplot graphs). You'll need to install the Python
# library "pandas" for this to work; see the tutorial handout for instructions.
from plotly.express import scatter


###############################################################################
# Brute-force algorithm to break Diffie-Hellman (from lecture)
###############################################################################
def break_diffie_hellman(p: int, g: int, g_a: int, g_b: int) -> int:
    """Return the shared Diffie-Hellman secret key obtained from the eavesdropped information.

    Preconditions:
        - p, g, g_a, and g_b are the values exhanged between Alice and Bob
          in the Diffie-Hellman algorithm

    >>> p = 23
    >>> g = 2
    >>> g_a = 9  # g ** 5 % p
    >>> g_b = 8  # g ** 14 % p
    >>> break_diffie_hellman(p, g, g_a, g_b)  # g ** (5 * 14) % p
    16
    """
    secret_a = 1
    for possible_a in range(1, p):
        if pow(g, possible_a, p) == g_a:
            secret_a = possible_a

    # Note: 1 <= secret_a < p
    return pow(g_b, secret_a, p)


###############################################################################
# Timing experiments and visualization for break_diffie_hellman
###############################################################################
def time_to_break_diffie_hellman(p: int, g: int, g_a: int, g_b: int, number: int) -> float:
    """Return the time taken to run break_diffie_hellman on the given arguments p, g, g_a, g_b.

    number is the number of times to execute the statement, and should be passed into timeit.timeit.

    IMPORTANT NOTE:
        you must pass in an additional argument "globals=globals()" to the timing function:

        timeit.timeit(..., number=..., globals=globals()),

        otherwise you'll get a NameError when calling timeit.timeit.

    Remember, the first argument of `timeit.timeit` is a *string* that represents the code
    to execute; it is up to you to construct the correct string expressing a call to
    break_diffie_hellman.

    Preconditions:
        - p, g, g_a, and g_b are the values exhanged between Alice and Bob
          in the Diffie-Hellman algorithm
        - number >= 1

    >>> time = time_to_break_diffie_hellman(23, 2, 9, 8, 1000)
    """


def time_diffie_hellman_runs(filename: str) -> list[tuple[int, float]]:
    """Return the time taken to break the runs of Diffie-Hellman contained in the given file.

    The return value is a *list of tuples*, where each tuple corresponds to one row of the
    csv file, and contains the following data:
        - the first element of the tuple is the *prime p* used in the run
        - the second element of the tuple is the time taken by break_diffie_hellman
          to run on the corresponding row

    Preconditions:
        - filename refers to a CSV file in the format specified on the tutorial handout

    Note: you should call time_to_break_diffie_hellman. Pass in 1 as the number of times to run.
    """


def visualize_break_diffie_hellman_times(timing_data: list[tuple[int, float]]) -> None:
    """Visualize the results of the timing experiments completed by time_diffie_hellman_runs.

    Use a plotly *scatterplot* to visualize the data.

    NOTES:
    - We've implemented this function for you; you do NOT need to change it.
    - The x-axis represents the prime p in the timing data
    - The y-axis represents the time taken
    """
    primes = [row[0] for row in timing_data]
    times = [row[1] for row in timing_data]

    figure = scatter(
        x=primes,
        y=times,
        title='Timing data for break_diffie_hellman',  # The graph title
        labels={
            'x': 'Prime p',
            'y': 'Time (s)'
        }
    )

    # Show the figure in the browser
    figure.show(renderer="browser")
    # Is the above not working for you? Comment out that line of code, and uncomment the following line:
    # figure.write_html('my_figure.html')
    # This will create a new file called 'my_figure.html', which you can manually open in your web browser.


if __name__ == '__main__':
    import doctest

    doctest.testmod()

    # When you're ready to run your timing experiments (Exercise 4.2, Question 3),
    # uncomment the following lines.
    # timing_data = time_diffie_hellman_runs('tutorials/week08/diffie_hellman_runs.csv')
    # visualize_break_diffie_hellman_times(timing_data)
