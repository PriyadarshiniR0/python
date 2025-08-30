def minSubArrayLen(target, nums):
    left = 0
    total = 0
    min_len = float('inf')

    for right in range(len(nums)):
        total += nums[right]
        while total >= target:
            min_len = min(min_len, right - left + 1)
            total -= nums[left]
            left += 1

    return 0 if min_len == float('inf') else min_len


def minSubArrayLen(target, nums):
    left = 0
    total = 0
    min_len = len(nums) + 1

    for right in range(len(nums)):
        total += nums[right]
        while total >= target:
            min_len = min(min_len, right - left + 1)
            total -= nums[left]
            left += 1

    return 0 if min_len == len(nums) + 1 else min_len

def minSubArrayLen(target, nums):
    i = s = 0
    m = len(nums) + 1
    for j in range(len(nums)):
        s += nums[j]
        while s >= target:
            m = min(m, j - i + 1)
            s -= nums[i]
            i += 1
    return m if m <= len(nums) else 0
