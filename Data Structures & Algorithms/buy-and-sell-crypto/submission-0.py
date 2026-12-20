class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        sw = []
        max_profit = 0

        sw.append(prices[0])
        for i in range(1, len(prices)):
            
            if sw[0]>prices[i]:
                sw.clear()
                #print(f"list-> {sw} list cleared, smaller element found at {i}")
                sw.append(prices[i])
                #print(f"list-> {sw} added smaller element in the list")
                
            else:
                sw.append(prices[i])
                #print(f"list-> {sw} next bigger element added to the list")
                #print(f"first element -> {sw[0]}, last element -> {sw[-1]}")
                profit = sw[-1] - sw[0]
                #print(f"profit till position {i} = {profit}")
                max_profit = max(max_profit,profit)
                #print(f"max_profit= {max_profit}")
                


        return max_profit



        #TIME COMPLEXITY => O(N^2)
        # max_profit = 0

        # for i in range(len(prices)-1):
        #     for j in range(i+1, len(prices)):
        #        profit = prices[j]-prices[i]
        #        max_profit = max(profit, max_profit) 
        
        # return max_profit