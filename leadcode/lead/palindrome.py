
def isPalindrome(x: int) -> bool:
    rev=0
    dup=x
    while x!=0 and x!=-x:
        rem= x % 10
        rev =rev * 10 + rem
        x =x // 10
    if rev==dup:
        return True
    else:
        return False
    
def isPalindrome( x: int) -> bool:
        if x < 0:
            return False  
        rev = 0
        dup = x
        while x:
            rev = rev * 10 + x % 10
            x //= 10
        return rev == dup


print(isPalindrome(-121))


def isPalindrome(x: int) -> bool:
    return x >= 0 and x == int(str(x)[::-1])



