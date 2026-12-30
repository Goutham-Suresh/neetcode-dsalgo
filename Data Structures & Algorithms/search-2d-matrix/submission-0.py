class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        L, R, n = 0,len(matrix)-1,len(matrix[0])-1

        while L<=R:
            mid = (L+R)//2

            if matrix[mid][0] > target:
                R = mid-1
            elif matrix[mid][n] < target:
                L = mid+1
            else:
                return self.binarySearch(matrix[mid],target)
        
        return False
    
    def binarySearch(self, arr, target) -> bool:
        L,R= 0, len(arr)-1

        while L<=R:
            mid = (L+R)//2
            if arr[mid] > target:
                R = mid-1
            elif arr[mid] < target:
                L = mid+1
            else:
                return True
        
        return False