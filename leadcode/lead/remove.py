from typing import List


def removeDuplicates(nums: List[int]) -> int:
    i = 0
    for j in range(1, len(nums)):
        if nums[i] != nums[j]:
            i += 1
            nums[i] = nums[j]
    return i + 1

#another
def removeDuplicates(nums: list[int]) -> int:
    k = 0
    for num in nums:
        if k < 2 or num != nums[k - 2]:
            nums[k] = num
            k += 1
    return k

def removeDuplicates(nums: List[int]) -> int:
        i = 2
        for j in range(2, len(nums)):
            if nums[j] != nums[i-2]:
                nums[i] = nums[j]
                i +=1 
        return i

def removeDuplicates(nums: List[int]) -> int:

        if not nums:
            return 0

        k = 2
        for i in range(2, len(nums)):
            if nums[i] != nums[k - 2]:
                nums[k] = nums[i]
                k += 1
        return k

def removeDuplicates(nums: list[int]) -> int:
    i = 2
    for j in range(2, len(nums)):
        if nums[j] != nums[i - 2]: nums[i] = nums[j]; i += 1
    return i if len(nums) > 2 else len(nums)

            

        
