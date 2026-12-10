class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()
        
        total = 0
        n = len(nums)
        for i in range(n - 1, 0, -2):
            total += nums[i - 1]
        
        return total