"""CSC110 Tutorial 5: Data Classes and Loops, Exercise 1

Module Description
==================
This module contains the data classes and functions you should complete for Exercise 1.
Note that this file is very similar to tutorial4_part2.py from last week, so you should
have that file open while you're working on this exercise.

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
from dataclasses import dataclass
import datetime

from python_ta.contracts import check_contracts


###############################################################################
# The new data class
###############################################################################
@dataclass
class Delay:
    """A data type representing a specific subway delay instance.

    This corresponds to one row of the tabular data found in ttc-subway-delays.csv.

    Attributes:
        Date: The date of the delay
        Time: The time of the delay
        Day: The day of the week on which the delay occurred.
        Station: The name of the subway station where the delay occurred.
        Code: The TTC delay code, which usually describes the cause of the delay
        Min Delay: The length of the subway delay (in minutes).
        Min Gap: The length of time between subway trains (in minutes).
        Bound: The direction in which the train was travelling. This is dependent on the line the train was on.
        Line: The abbreviated name of the subway line where the delay occurred.
        Vehicle: The id number of the train on which the delay occurred.

    Representation invariants:
        - self.day in {'Monday', 'Tuesday', 'Wednesday', 'Thursday, 'Friday', 'Saturday', 'Sunday'}
        - self.min_day >= 0
        - self.min_gap >= 0
        - self.vehicle >= 0

    """
    date : datetime.date
    time : datetime.time
    day : str
    station : str
    code : str
    min_delay : int
    min_gap : int
    bound : str
    line : str
    vehicle : int


@check_contracts
def read_csv_file(filename: str) -> tuple[list[str], list[Delay]]:
    """Return the headers and data stored in a csv file with the given filename.

    The return value is a tuple consisting of two elements:

    - The first is a list of strings for the headers of the csv file.
    - The second is a list of Delays (using the data class you just defined).

    Preconditions:
      - filename refers to a valid csv file with headers
        (notice that we can't express this as a Python expression)

    HINT: you can reuse almost exactly the same code as your tutorial4_part2.py from
    last week. We didn't write this code for you here because we want you to take a
    moment to review that code and copy it here yourself.

    >>> read_csv_file('tutorials/week05/oneline.csv')
    (['Date', 'Time', 'Day', 'Station', 'Code', 'Min Delay', 'Min Gap', 'Bound', 'Line', 'Vehicle'], \
[Delay(date=datetime.date(2014, 1, 1), time=datetime.time(0, 21), day='Wednesday', \
station='VICTORIA PARK STATION', code='MUPR1', min_delay=55, min_gap=60, bound='W', line='BD', vehicle=5111)])
    """
    with open(filename) as file:
        reader = csv.reader(file)
        header = next(reader)

        delay_so_far = []
        for x in reader:
            delay_so_far.append(process_row(x))
    return header, delay_so_far


@check_contracts
def process_row(row: list[str]) -> Delay:
    """Convert a row of subway delay data to a Delay object.

    Notes:
    - This function is very similar to the process_row function from tutorial4_part2.py,
      except now you're returning a Delay object instead of a list.
    - You'll need the str_to_date and str_to_time helper functions from
      tutorial4_part2.py; copy them into this file below process_row.

    Preconditions:
        - row has the correct format for the TTC subway delay data set

    >>> process_row(['01/01/2014', '00:21', 'Wednesday', 'VICTORIA PARK STATION', 'MUPR1', '55', '60', 'W', 'BD', \
'5111'])
    Delay(date=datetime.date(2014, 1, 1), time=datetime.time(0, 21), day='Wednesday', \
station='VICTORIA PARK STATION', code='MUPR1', min_delay=55, min_gap=60, bound='W', line='BD', vehicle=5111)
    """
    return Delay(str_to_date(row[0]), str_to_time(row[1]), row[2], row[3], row[4], int(row[5]), int(row[6]), row[7], row[8], int(row[9]))


def str_to_date(date_string: str) -> datetime.date:
    """Convert a string in mm/dd/yyyy format to a datetime.date.

    Hints:
    1. You can use str.split(date_string, '/') to first obtain
       the three strings corresponding to month, day, and year separately.
    2. Create a new datetime.date value by calling this type on three arguments:
       datetime.date(year, month, day).

    Preconditions:
    - date_string has format mm/dd/yyyy

    >>> str_to_date('01/01/2014')
    datetime.date(2014, 1, 1)
    """
    split = date_string.split('/')
    return datetime.date(int(split[2]), int(split[0]), int(split[1]))


def str_to_time(time_string: str) -> datetime.time:
    """Convert a string in HH:mm format to a datetime.time.

    The hours are specified in 24-hour format (from 00 to 23).

    Similar hint as str_to_date. datetime.time takes two arguments:
    hour and minute, in that order.

    >>> str_to_time('00:21')
    datetime.time(0, 21)
    """
    split = time_string.split(':')
    return datetime.time(int(split[0]), int(split[1]))

###############################################################################
# From nested lists to data classes
###############################################################################
@check_contracts
def longest_delay_v1(data: list[Delay]) -> int:
    """Return the longest delay in the given data.

    Preconditions:
        - data != []

    >>> delay_data = read_csv_file('tutorials/week05/twolines.csv')
    >>> longest_delay_v1(delay_data[1])
    55
    """
    return max([delay.min_delay for delay in data])


@check_contracts
def average_delay_v1(data: list[Delay]) -> float:
    """Return the average subway delay in data.

    Preconditions:
        - data != []

    >>> delay_data = read_csv_file('tutorials/week05/twolines.csv')
    >>> average_delay_v1(delay_data[1])
    29.0
    """
    return sum([delay.min_delay for delay in data]) / len(data)


@check_contracts
def num_delays_by_month_v1(data: list[Delay], year: int, month: int) -> int:
    """Return the number of delays that occurred in the given month and year.

    Preconditions:
        - 1 <= month <= 12
        - 2014 <= year <= 2019

    Hint: given a datetime.date value my_date, you can access three instance attributes
    to obtain the year, month, and day of the date.

        >>> my_date = datetime.date(2022, 10, 7)
        >>> my_date.year
        2022
        >>> my_date.month
        10
        >>> my_date.day
        7

    >>> delay_data = read_csv_file('tutorials/week05/twolines.csv')
    >>> num_delays_by_month_v1(delay_data[1], 2014, 1)
    2
    >>> num_delays_by_month_v1(delay_data[1], 2014, 2)
    0
    """
    return len([delay for delay in data if delay.date.year == year and delay.date.month == month])


###############################################################################
# From comprehensions to loops
###############################################################################
@check_contracts
def longest_delay_v2(data: list[Delay]) -> int:
    """Return the longest delay in the given data.

    Preconditions:
        - data != []

    >>> delay_data = read_csv_file('tutorials/week05/twolines.csv')
    >>> longest_delay_v2(delay_data[1])
    55
    """
    longest_delay_so_far = data[0].min_delay
    for i in data:
        if i.min_delay > longest_delay_so_far:
            longest_delay_so_far = i.min_delay
    return longest_delay_so_far


@check_contracts
def average_delay_v2(data: list[Delay]) -> float:
    """Return the average subway delay in data.

    Preconditions:
        - data != []

    >>> delay_data = read_csv_file('tutorials/week05/twolines.csv')
    >>> average_delay_v2(delay_data[1])
    29.0
    """
    total_delay = 0
    for i in data:
        total_delay = total_delay + i.min_delay
    return total_delay / len(data)


@check_contracts
def num_delays_by_month_v2(data: list[Delay], year: int, month: int) -> int:
    """Return the number of delays that occurred in the given month and year.

    Preconditions:
    - 1 <= month <= 12
    - 2014 <= year <= 2019

    >>> delay_data = read_csv_file('tutorials/week05/twolines.csv')
    >>> num_delays_by_month_v2(delay_data[1], 2014, 1)
    2
    >>> num_delays_by_month_v2(delay_data[1], 2014, 2)
    0
    """
    delay_so_far = 0
    for i in data:
        if i.date.year == year and i.date.month == month:
            delay_so_far = delay_so_far + 1
    return delay_so_far



if __name__ == '__main__':
    import doctest

    doctest.testmod()



# with open(filename) as file:
#     reader = csv.reader(file)
#     header = next(reader)

#     xx_so_far = []
#     for x in data:
#         xx_so_far.append(process_row(x))
#     return header, xx_so_far
