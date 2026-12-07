class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # want to know the maximum frequency of some char in the window at each point
        # if the window size - maxf is greater than k, then it is now an invalid window and 
        # it needs to shrink


        l = maxf = res = 0
        count = {}

        for r in range(len(s)):
            c = s[r]
            count[c] = 1 + count.get(c, 0)
            maxf = max(maxf, count[c])
            w = r - l + 1

            while w - maxf > k:
                count[s[l]] -=1
                l +=1
                w = r - l + 1
            res = max(res, w)
        return res
        