def twoSum(numbers, target):
    i, j = 0, len(numbers) - 1
    for _ in range(len(numbers)):
        total = numbers[i] + numbers[j]
        if total == target:
            return [i + 1, j + 1]  
        elif total < target:
            i += 1
        else:
            j -= 1

def twoSum(numbers, target):
    left, right = 0, len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]  
        elif total < target:
            left += 1
        else:
            right -= 1
