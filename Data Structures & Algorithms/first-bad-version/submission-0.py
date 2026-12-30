# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        L, R, minVal=1, n, n
        
        while L<=R:
            mid = (L+R)//2

            if isBadVersion(mid):
                minVal = mid
                R = mid-1
            else:
                L = mid+1

        return minVal