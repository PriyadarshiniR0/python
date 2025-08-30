
from typing import List


def missingNumber( nums: List[int]) -> int:
    n = len(nums)
    expected = n* (n + 1) // 2
    actual = sum(nums)
    return expected - actual

def missingNumber( nums: List[int]) -> int:
        n = len(nums)
        total = n * (n + 1) // 2
        return total - sum(nums)