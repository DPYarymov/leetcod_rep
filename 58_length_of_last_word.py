"""
Given a string s consisting of words and spaces, return the length of the last word in the string.
A word is a maximal substring consisting of non-space characters only.
"""


def lengthOfLastWord(s: str) -> int:
    k = 0
    for ch in reversed(s.rstrip()):
        if ch == " ":
            return k

        k += 1
    return k


print(lengthOfLastWord(" luffy is still joyboy  "))
