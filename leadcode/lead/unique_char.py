
def firstUniqChar(self, s: str) -> int:
        letters = set(s)
        min_index = len(s)
        for elem in letters:
            if s.count(elem) == 1 and min_index > s.index(elem):
                min_index = s.index(elem)
        if min_index == len(s):
            return -1
        return min_index