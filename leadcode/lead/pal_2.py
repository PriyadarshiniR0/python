def validPalindrome(s: str) -> bool:
    def is_palindrome_range(i, j):
        return all(s[x] == s[j - x + i] for x in range(i, j + 1))

    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return is_palindrome_range(left + 1, right) or is_palindrome_range(left, right - 1)
        left += 1
        right -= 1
    return True
def validPalindrome(s):
    def isPalin(i, j): return s[i:j+1] == s[i:j+1][::-1]
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            return isPalin(i+1, j) or isPalin(i, j-1)
        i += 1
        j -= 1
    return True
def validPalindrome(s): 
    return (f:=lambda i,j:s[i:j+1]==s[i:j+1][::-1])(*next(((i+1,j),(i,j-1)) for i,j in zip(range(len(s)),range(len(s)-1,-1,-1)) if s[i]!=s[j]),True)
def validPalindrome(s):
    def is_palindrome(s):
        return s == s[::-1]

    for i in range(len(s) // 2):
        if s[i] != s[-1 - i]:
            return is_palindrome(s[i+1:len(s)-i]) or is_palindrome(s[i:len(s)-i-1])
    return True

def validPalindrome(s):
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            return s[i+1:j+1] == s[i+1:j+1][::-1] or s[i:j] == s[i:j][::-1]
        i += 1
        j -= 1
    return True

def validPalindrome(s):
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            a, b = s[i+1:j+1], s[i:j]
            return a == a[::-1] or b == b[::-1]
        i += 1
        j -= 1
    return True


def validPalindrome(s: str) -> bool:
        return any((t := s[:i] + s[i+1:]) == t[::-1] for i in range(len(s)+1)) if s != s[::-1] else True


def validPalindrome(s: str) -> bool:
        for i in range(len(s)//2):
            if s[i] != s[~i]:
                return s[i+1:len(s)-i] == s[i+1:len(s)-i][::-1] or s[i:len(s)-i-1] == s[i:len(s)-i-1][::-1]
        return True

def validPalindrome(s: str) -> bool:
        return any((t:=s[:i]+s[i+1:])==t[::-1] for i in range(len(s)+1) if s[:i]+s[i+1:]!=s) or s==s[::-1]