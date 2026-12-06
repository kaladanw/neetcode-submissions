class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        # can test different k's from 1 - max(piles) to determine the minimum k
        # for each k loop through the piles and see if the total time spent is less than h using this k
        # if it is less than h, then see if you can stay under h with values to the left of this k
        # vice versa for if it is greater than h


        l, r = 1, max(piles)
        minK = 1

        while l <= r:
            k = (r + l) // 2
            totalTime = 0
            for p in piles:
                totalTime += math.ceil(p/k)
            if totalTime <= h:
                minK = k
                r = k - 1
            if totalTime > h:
                l = k + 1
            
        return minK
        