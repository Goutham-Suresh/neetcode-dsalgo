import math


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        L, R, minval = 1, max(piles), -1

        while L <= R:
            mid = (L + R) // 2

            if self.getHours(piles, mid) <= h:
                minval = mid
                R = mid - 1
            else:
                L = mid + 1

        return minval

    def getHours(self, piles, k):
        sumHr = 0
        for x in piles:
            sumHr += math.ceil(x / k)
        return sumHr
