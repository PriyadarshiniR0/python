def longestPalindrome(s: str) -> int:
        from collections import Counter
        c = Counter(s)
        return sum(v // 2 * 2 for v in c.values()) + any(v % 2 for v in c.values())
        