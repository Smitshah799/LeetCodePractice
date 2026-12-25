class Solution:
    def findMinMoves(self, machines: list[int]) -> int:
        total, n = sum(machines), len(machines)
        if total % n != 0:
            return -1

        target = total // n
        ans = balance = 0

        for x in machines:
            diff = x - target
            balance += diff
            ans = max(ans, abs(balance), diff)

        return ans