class Solution:
    def bst(self,arr,n,l,h):
        print(l,h)
        
        if l>h:
            return False
        mid=(l+h)//2
        if arr[mid]==n:
            return True
        
        elif arr[mid]>n:
            return self.bst(arr,n,l,mid-1)
        elif arr[mid]<n:
            return self.bst(arr,n,mid+1,h)

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        arr=[]
        for i in matrix:
            arr.extend(i)
        # print(arr)
        return self.bst(arr,target,0,len(arr)-1)