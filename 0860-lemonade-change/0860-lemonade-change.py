class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        five, ten = 0, 0
        for pay in bills:
            if pay == 5:
                five += 1
            elif pay == 10:
                print("five: ", five)
                if not (five > 0):
                    print("Done")
                    return False
                else:
                    five -= 1
                    ten += 1
            else:
                print(f"five: {five}, ten: {ten}")
                if not (ten > 0 and five > 0) and five < 3:
                    print("2nd Done")
                    return False
                else:
                    if (ten > 0 and five > 0):
                        ten -= 1
                        five -= 1
                    elif five >= 3:
                        five -= 3
        return True