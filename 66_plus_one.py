"""
You are given a large integer represented as an integer array digits, where each digits[i] is the ith digit
of the integer. The digits are ordered from most significant to least significant in left-to-right order.
The large integer does not contain any leading 0's.

Increment the large integer by one and return the resulting array of digits.
"""


def plusOne(digits: list[int]) -> list[int]:
    new_digit = []
    for i in range(len(digits) - 1, -1, -1):
        if (digits[i]) + 1 == 10:
            new_digit.insert(i, 0)

        else:
            new_digit.insert(0, (digits[i]) + 1)
            return digits[0: i] + new_digit
    new_digit.insert(0, 1)
    return new_digit


print(plusOne([9,9,9,9]))
