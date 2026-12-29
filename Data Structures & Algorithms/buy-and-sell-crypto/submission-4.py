class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b=0
        s=1
        res=0
        while s<len(prices):
            prof=prices[s]-prices[b]
            if prof<0:
                b=s
                s+=1
            else:
                s+=1
                res=max(res,prof)
        return res
            