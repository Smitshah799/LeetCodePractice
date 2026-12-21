class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        n = len(s)
        smallest = 0
        largest = n
        perm = []

        for ch in s:
            if ch == 'I':
                perm.append(smallest)
                smallest += 1
            else:
                perm.append(largest)
                largest -= 1

        perm.append(smallest)

        return perm