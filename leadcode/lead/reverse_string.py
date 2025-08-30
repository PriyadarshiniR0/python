# def reverse_string(s):
#     s = list(s)  
#     left, right = 0, len(s) - 1
#     while left < right:
#         s[left], s[right] = s[right], s[left]
#         left += 1
#         right -= 1
#     return ''.join(s)


from typing import List


# def reverseString(s: List[str]) -> None:
#     ans =''
#     for i in s:
#          ans=i+ans
#     return ans
# print(reverseString(["h","e","l","l","o"]))

def reverse_string(s):
    s = s.reverse()
print(reverse_string("hello")) 





