class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod=1
        c=0
        n=len(nums)
        k=-1

        for i in range(n):
            if nums[i]!=0:
                prod*=nums[i]
            else:
                if c==1:
                    return [0]*n
                k=i
                c+=1

        res=[]
        for i in range(n):
            if c==0:
                res.append(prod//nums[i])
            else:    
                res=[0]*n
                res[k]=prod
                return res
        return res