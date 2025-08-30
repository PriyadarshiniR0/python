
from typing import List


# def countConsistentStrings(allowed: str, words: List[str]) -> int:
#     count=0
#     for word in words:
#         if all(char in allowed for char in word):
#             count+=1
    
#     return count
# print(countConsistentStrings(allowed = "ab", words = ["ad","bd","aaab","baa","badab"]))

def countConsistentStrings(allowed: str, words: List[str]) -> int:
    count=0
    for word in words:
        for letter in list(word):
            if letter not in allowed:
                break
        else:
                count += 1

    return count
print(countConsistentStrings(allowed = "ab", words = ["ad","bd","aaab","baa","badab"]))
                
def countConsistentStrings(allowed: str, words: List[str]) -> int:
    count=0
    for i in words:
         for val in range(len(i)):
              if i[val] not in allowed:
                   count-=1
                   break
         count+=1
    return count
print(countConsistentStrings(allowed = "ab", words = ["ad","bd","aaab","baa","badab"]))