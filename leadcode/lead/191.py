def hammingWeight(n: int) -> int:

def hammingWeight(n: int) -> int:
    count = 0
    while n:
        count += n & 1      # checks if last bit is 1
        n = n >> 1          # shifts bits right
    return count

