class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        n = len(arr)
        left_prefix = [0] * n
        right_prefix = [0] * n

        left_prefix[0] = arr[0]
        right_prefix[-1] = arr[-1]
        for i in range(1, n):
            j = n - i - 1
            left, right = i - 1, j + 1
            left_prefix[i] = left_prefix[left] + arr[i]
            right_prefix[j] = right_prefix[right] + arr[j]

       
        total = left_prefix[-1]
        if total % 3 != 0:
            return False

        target = total // 3
        for i in range(n - 2):
            if left_prefix[i] != target:
                continue
            
            for j in range(i + 2, n):
                if right_prefix[j] == target:
                    return True
        return False