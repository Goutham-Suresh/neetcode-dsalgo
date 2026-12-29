class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        for i in range(len(nums2)):
            nums1[-1*(1+i)] = nums2[i]

        nums1 = self.mergeSort(nums1,0,m+n)
        
    def mergeSort(self, arr, s, e):
        if (e-s+1)<=1: return arr

        mid = (s+e)//2
        self.mergeSort(arr,s,mid)
        self.mergeSort(arr,mid+1,e)

        self.mergeFinal(arr,s,e,mid)

        return arr
    
    def mergeFinal(self,arr,s,e,mid):
        L=arr[s:mid+1]
        R=arr[mid+1:e+1]
        i,j,k=0,0,s

        while i<len(L) and j<len(R):
            if L[i]<=R[j]:
                arr[k]=L[i]
                i+=1
            else:
                arr[k]=R[j]
                j+=1
            k+=1
        
        while i<len(L):
            arr[k] = L[i]
            i+=1; k+=1
        while j<len(R):
            arr[k] = R[j]
            j+=1; k+=1
        
        
