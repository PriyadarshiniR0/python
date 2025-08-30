from typing import List
# def numIdenticalPairs(nums: List[int]) -> int:
#     count = 0
#     for i in range(len(nums)):
#         for j in range(i + 1, len(nums)):
#             if nums[i] == nums[j]:
#                 count += 1
        
#     return count
# print(numIdenticalPairs())

# def numIdenticalPairs(nums: List[int]) -> int:
#         hashMap = {}
#         res = 0
#         for num in nums:            
#             if num in hashMap:
#                 res += hashMap[num]
#                 hashMap[num] += 1
#             else:
#                 hashMap[num] = 1
#         return res
# print(numIdenticalPairs([1,2,3,1,1,3])) 
#In 
        

def numIdenticalPairs(nums:List[int])-> int:
    v=0
    for i in nums:#Loop through each element i in the list nums.
         if nums.count(i)>1:#Counts how many times i appears in the list. if it is more than once it forms pairs
              v+=nums.count(i)-1#This is because each duplicate can pair with all previous ones.
    return(v//2)#Since each pair is counted twice (once for each duplicate), divide the total by 2 to get the correct number of unique good pairs.
print(numIdenticalPairs([1,2,3,1,1,3]))


def numIdenticalPairs(nums: List[int]) -> int:
        d = {}
        count = 0
        for i in nums:            
            if i in d:
                count += d[i]
                d[i] += 1
            else:
                d[i] = 1
        return count
print(numIdenticalPairs([1,2,3,1,1,3]))
