class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        nums.sort()

        while k > 0:
            nums[0] = -nums[0]
            nums.sort()
            k -= 1
        
        return sum(nums)
        
