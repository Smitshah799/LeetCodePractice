
class Solution:
    def maximumSetSize(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1) // 2

        nums1_set = set(nums1)
        nums2_set = set(nums2)

        unique1 = nums1_set - nums2_set
        unique2 = nums2_set - nums1_set
        common = nums1_set & nums2_set

        take1 = min(len(unique1), n)
        take2 = min(len(unique2), n)

        remaining = (n - take1) + (n - take2)

        ans = take1 + take2 + min(len(common), remaining)

        return ans
