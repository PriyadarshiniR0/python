from typing import List


def runningSum(nums: List[int]) -> List[int]:
        
        s=0
        a=[]
        for i in range(len(nums)):
            s += nums[i]
            a.append(s)
        return a


