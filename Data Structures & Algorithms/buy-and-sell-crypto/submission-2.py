class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        left= 0
       
        for right in range(1, len(prices)): 
            if prices[right] > prices[left]:
                max_profit = max(max_profit , prices[right] - prices[left])

            else:
                left+=1
                while left < right and prices[left]> prices[right]:
                    left += 1


        return max_profit


