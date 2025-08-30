from typing import List 
# def singleNumber(nums: List[int]) -> int:
#     for i in nums:
#         if nums.count(i) == 1:
#             return i
# print(singleNumber(nums = [2,2,1]))

def singleNumber( nums: List[int]) -> int:
        return sum(list(set(nums)) * 2) - sum(nums)
print(singleNumber(nums = [2,2,3,3]))

def singleNumber(nums: list[int]) -> int:
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    for num, count in freq.items():
        if count == 1:
            return num
    return -1
