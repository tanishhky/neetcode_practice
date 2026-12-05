class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # p1=prices+[0]
        # p2=[0]+prices
        # dc=[p-q for p,q in zip(p1,p2)]
        # dc=dc[1:]

        # l=0
        # r=len(prices)-1
        # s=sum(dc)
        # n=len(prices)
        
        # for i in range(n):
        #     n_sum=sum-
        #     if l>r:
        #         r-=1
        #     else:
        #         l+=1

        # print(dc)
        min_price=max(prices)
        max_profit=0

        for i in prices:
            if i<min_price:
                min_price=i
            else:
                max_profit=max(max_profit, i-min_price)
        return max_profit
