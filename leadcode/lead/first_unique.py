# def firstUnique(s:str)->int:

#     for x in range(len(s)):
#         if s.count(s[x])==1:
#             return x
       
#     return -1
        
# print(firstUnique('leetcode'))
# print(firstUnique('loveleetcode'))

def firstUnique(s:str)->int:
    for i,char in enumerate(s):
            if s.count(char)==1:
                return i
                break
    return -1
print(firstUnique('loveleetcode'))

from collections import Counter

def firstUnique(s: str) -> int:
    freq = Counter(s)              # O(n)
    for i, char in enumerate(s):   # O(n)
        if freq[char] == 1:
            return i
    return -1

def firstUnique(s: str) -> int:
    seen = set()
    index_map = {}
    
    for i, char in enumerate(s):
        if char in seen:
            index_map.pop(char, None)
        elif char in index_map:
            index_map.pop(char)
            seen.add(char)
        else:
            index_map[char] = i
    
    return min(index_map.values()) if index_map else -1




        