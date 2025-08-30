from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            hashmap[nums[i]] = i
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in hashmap and hashmap[complement] != i:
                return [i, hashmap[complement]]
        
        return []


def twoSum(nums: List[int], target: int) -> List[int]:
    hashmap = {}
    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in hashmap:
            return [hashmap[complement],i]
        hashmap[nums[i]] = i
       
    return []

def twoSum(nums: List[int], target: int) -> List[int]:
    dict={}
    for i,num in enumerate(nums):
        complement = target - nums[i]
        if complement in dict:
                return [dict[complement],i]
        dict[nums[i]] = i
       
    return []
print(twoSum([2,7,11,15],9))
print(twoSum([3,2,4],6))
print(twoSum([3,3],6))
