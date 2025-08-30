from typing import List


# def containsDuplicate(nums: List[int]) -> bool:
#     if len(set(nums))!=len(nums):
#         return True
#     else:
#         return False
# print(containsDuplicate([1,2,3,1]))
            
    
# def containsDuplicate(nums: List[int]) -> bool:
    
#     for i in range(len(nums)):
#         for j in range(i+1,len(nums)):
#             if nums[i]==nums[j]:
#                 return True
            
#     return False
# print(containsDuplicate([1,2,3,1]))



def containsDuplicate( nums: List[int]) -> bool:
    return len(set(nums)) != len(nums)
    # return len(nums) != len(set(nums))
print(containsDuplicate([1,2,3,1]))



# def containsDuplicate(nums: List[int]) -> bool:
#         nums.sort()
#         for i in range(1, len(nums)):
#             if nums[i] == nums[i - 1]:
#                 return True
#         return False
# print(containsDuplicate([1,2,3,1]))
    

    # def containsDuplicate( nums: List[int]) -> bool:
    #     s = set()
    #     for i in nums:
    #         s.add(i)
    #     if len(s) < len(nums):
    #         return True
    #     else: 
    # return False

# def containsDuplicate(nums):
#     s=set()
#     for i in nums:
#         if i in s:
#             return True
#         else:
#             return False
def containsDuplicate(nums):
    if len(nums)!= len(set(nums)):
            return True    
    else:
            return False
    
print(containsDuplicate([1,2,3,1]))
