class Solution:
    def maxArea(self, heights: List[int]) -> int:
        it=[]
        for i,j in enumerate(heights):
            it.append([i,j])


        n=len(heights)
        l=0
        r=len(heights)-1

        best=[]
        m=-1

        for i in range(n):
            vol=(r-l)*min(heights[r],heights[l])
            if vol>m:
                m=vol
                best.append([vol,r,l])
            if heights[r]>heights[l]:
                l+=1
            else:
                r-=1
        
        return best[len(best)-1][0]