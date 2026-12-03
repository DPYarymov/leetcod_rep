"""
Given an integer x, return true if x is a palindrome, and false otherwise
"""


def isPalindrome(x: int) -> bool:
    x_string = str(x)
    x_string_rev = x_string[::-1]
    if x_string == x_string_rev:
        return True
    else:
        return False


print(isPalindrome(-123321))
