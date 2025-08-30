def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        ans = ""
        for i in s:
            if i.isalnum():
                ans += i
        return ans == ans[::-1]

def isPalindrome(self, s: str) -> bool:
        s = [c.lower() for c in s if c.isalnum()]
        return all (s[i] == s[~i] for i in range(len(s)//2))

def isPalindrome(self, s: str) -> bool:
        s=''.join(filter(str.isalnum, s)).lower()
        if s==s[::-1]: return True
        return False
    
    