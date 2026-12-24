class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        n = len(arr)
        total = sum(arr)

        if total % 3 != 0:
            return False

        target = total // 3
        curr_sum  = 0
        partition = 0
        for num in arr:
            curr_sum += num

            if curr_sum == target:
                partition += 1
                curr_sum = 0

            if partition == 3:
                return True
        return False 