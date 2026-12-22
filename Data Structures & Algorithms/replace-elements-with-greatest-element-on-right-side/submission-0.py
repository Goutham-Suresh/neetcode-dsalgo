class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        #O(n^2)
        # for i in range(len(arr)-1):
        #     arr[i] = max(arr[i+1:])
        # arr[-1]=-1
        # return arr

        #Go in Reverse Order -> O(n)
        oldMax = -1
        for i in range(len(arr)-1,-1,-1):
            newMax = max(arr[i],oldMax)
            arr[i]=oldMax
            oldMax = newMax
        
        return arr

