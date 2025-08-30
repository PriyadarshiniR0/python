
from typing import List


def arrayStringsAreEqual( word1: List[str], word2: List[str]) -> bool:
    

    if ''.join(word1)==''.join(word2):return True
    else: return False
print(arrayStringsAreEqual(word1 = ["ab", "c"], word2 = ["a", "bc"]
))


# def arrayStringsAreEqual(word1: List[str], word2: List[str]) -> bool:
#     for st in word1:

        