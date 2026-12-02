class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        n=len(prices)
        max_price=0
        min_profit=float("inf")
        for i in range(0,n):
            min_profit=min(min_profit,prices[i])
            max_price=max(max_price,prices[i]-min_profit)
        return max_price   
        