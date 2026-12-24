class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        five, ten = 0, 0
        for pay in bills:
            if pay == 5:
                five += 1
            elif pay == 10:
                if five == 0:
                    return False
                else:
                    five -= 1
                    ten += 1
            else:
                if not (five > 0 and ten > 0) and five < 3:
                    return False
                else:
                    if five > 0 and ten > 0:
                        five -= 1
                        ten -= 1
                    elif  five >= 3:
                        five -= 3
        return True
