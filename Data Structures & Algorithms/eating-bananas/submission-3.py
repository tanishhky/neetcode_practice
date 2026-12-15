class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r=1,max(piles)
        ans=r

        while l<=r:
            mid=(l+r)//2
            hr=0
            for i in piles:
                hr+=i//mid
                if i%mid!=0:
                    hr+=1

            if hr<=h:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans