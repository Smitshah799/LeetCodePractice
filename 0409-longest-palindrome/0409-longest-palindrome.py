class Solution:
    def longestPalindrome(self, s: str) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        
        cnt = 0
        odd = False
        for val in freq.values():
            if val % 2 == 0:
                cnt += val
            else:
                cnt += val - 1
                odd = True
        
        if odd:
            cnt += 1

        return cnt