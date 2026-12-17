class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0:
            return True
        
        i, flowerbed_size = 0, len(flowerbed)

        while i < flowerbed_size:
            if flowerbed[i] == 1:
                i += 2
            elif i == flowerbed_size - 1 or flowerbed[i + 1] == 0:
                n -= 1
                if n == 0:
                    return True
                i += 2
            else:
                i += 3
        return False