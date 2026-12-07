class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # start with l, r = 0
        # increment r each time
        #if i see a new price entry at r that is less than prices[l], then i should shift l to r
        # calculate prices [r] - prices[l] at each point
        # store result in maxProfit
        # if maxProfit increases then assign the new value to maxProfit

        l = 0
        maxProfit = 0

        for r in range(len(prices)):
            profit = prices[r] - prices[l]
            maxProfit = max(profit, maxProfit)
            if prices[r] < prices[l]:
                l = r
        return maxProfit