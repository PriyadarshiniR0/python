def lengthOfLastWord(s: str) -> int:
    return len(s.rstrip().split()[-1])


def lengthOfLastWord(s: str) -> int:
    i = len(s) - 1
    while i >= 0 and s[i] == ' ':
       i -= 1
    end = i
    while i >= 0 and s[i] != ' ':
        i -= 1
    return end - i

def lengthOfLastWord(s: str) -> int:
    return len(s.strip().split()[-1])

print(lengthOfLastWord("Hello World"))

