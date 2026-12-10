class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        i = len(g) - 1
        j = len(s) - 1
        cnt = 0
        req_size = sorted(g)
        avail_size = sorted(s)
        while i >= 0 and j >= 0:
            if avail_size[j] < req_size[i]:
                i -= 1
            else:
                cnt += 1
                i -= 1
                j -= 1
        return cnt