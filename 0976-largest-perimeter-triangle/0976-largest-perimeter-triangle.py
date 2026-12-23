class Solution:
    def largestPerimeter(self, nums: list[int]) -> int:
        n = len(nums)
        
        if n < 3:
            return 0

        nums.sort(reverse=True)
        
        max_res = 0
        for i in range(n - 2):
            j, k = i + 1, i + 2 
            if (nums[i] + nums[j] > nums[k] and nums[i] + nums[k] > nums[j] and nums[j] + nums[k] > nums[i]):
                max_res = max(max_res, nums[i] + nums[j] + nums[k])
             
        return max_res