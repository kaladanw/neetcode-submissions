class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost) < 2:
            return 0
        # cost[i] is the cost of taking a step from the ith floor
        # after paying the cost, you can either take one or two steps
        # can build up a result array from the reverse of the cost list
        # want to know if i can reach the top from a particular stair
        # if yes then the min cost to get to the top from that stair must be cost[that stair]
        # if no then the min cost is the current cost[that stair] + min(of the two stairs after it)
        # need res array. loop through cost in reverse. follow above rules to fill up res (also in revers)
        res = [0] * len(cost)
        for i in range(len(cost) - 1, -1, -1):
            if (i + 1) == len(cost) or (i+2) == len(cost): # can reach the top from here
                res[i] = cost[i]
            else:
                res[i] = cost[i] + min(res[i+1], res[i+2])
        return min(res[0], res[1])