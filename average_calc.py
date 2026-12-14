#!/usr/bin/env python3
# Created By: Fred
# Date: Feb 18 2008
# Display all random numbers and their average.

import random


def main():

    # Initialize length of the array and sum of numbers.
    list_of_int = [0] * 10
    sum_numbers = 0

    # Display all random numbers
    for counter in range(0, 10):
        random_variable = random.randint(0, 100)
        list_of_int[counter] = random_variable
        sum_numbers += list_of_int[counter]
        list_length = len(list_of_int)
        average = sum_numbers / list_length
        print("{} ".format(list_of_int[counter]), end=" ")

    # Display the average of the random numbers
    print("\nThe average of numbers is {} ".format(average))


if __name__ == "__main__":

    main()
