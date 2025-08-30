import re

def reverseVowels(s: str) -> str:
    vowels = re.findall(r'[AEIOUaeiou]', s)
    return re.sub(r'[AEIOUaeiou]', lambda m: vowels.pop(), s)



def reverseVowels(s: str) -> str:
    vowels = [c for c in s if c in 'AEIOUaeiou']
    result = []

    for c in s:
        if c in 'AEIOUaeiou':
            result.append(vowels.pop())  # Take from end to reverse
        else:
            result.append(c)

    return ''.join(result)

def reverseVowels(s: str) -> str:
    indices = [i for i, c in enumerate(s) if c in 'AEIOUaeiou']
    s_list = list(s)
    for i, j in zip(indices, reversed(indices)):
        if i >= j:
            break
        s_list[i], s_list[j] = s_list[j], s_list[i]
    return ''.join(s_list)


def reverseVowels(s: str) -> str:
    s, v = list(s), [c for c in s if c in 'AEIOUaeiou']
    return ''.join(c if c not in 'AEIOUaeiou' else v.pop() for c in s)


def reverseVowels(s: str) -> str:
    vowels = set('AEIOUaeiou')
    rev = iter([c for c in s if c in vowels])
    return ''.join(next(rev) if c in vowels else c for c in s)


def reverseVowels(s: str) -> str:
    vowels = [c for c in s if c in 'AEIOUaeiou']
    return ''.join(c if c not in 'AEIOUaeiou' else vowels.pop() for c in s)


def reverseVowels(s: str) -> str:
    s = list(s)
    vowels = 'AEIOUaeiou'
    i, j = 0, len(s) - 1

    while i < j:
        if s[i] not in vowels:
            i += 1
            continue
        if s[j] not in vowels:
            j -= 1
            continue
        s[i], s[j] = s[j], s[i]
        i += 1
        j -= 1

    return ''.join(s)





