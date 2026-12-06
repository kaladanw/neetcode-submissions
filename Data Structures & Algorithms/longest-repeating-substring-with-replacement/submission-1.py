class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # substring question
        # want to iterate through s, building substring map
        # when a character stops repeating, start building th next substring
        # but also keep track of distance from the end of the previous substring until you get more than k characters away from it
        # if you see the character again, then you should reset the distance count to 0
        # "AAABACBBB" k = 2
        # l, r = 0('A'), 1('A')
        # r + 1 -> 2 'A' continue
        # r + 1 -> 3 'B' 
        # store longest as r - l; move l = r, r + 1, now compare to k
        # r - l
        # r + 1 -> 4 'A'

        #optimal:
        #grow the window and the count map for the window together
        # keep a maxF frequency counter that maintains the most frequent character in the window
        # this is helpful when checking for if you can make k changes and still be in a valid
        # window
        # DS needed: map for char counts per window, maxF frequency int, l, r, res ints
        # Time complexity: O(N) where n is the length of input string s
        # Space complexity: O(m) where m is the number of unique chars in s

        count = {}
        l = maxf = res = 0
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)
            maxf = max(maxf, count[s[r]])

            while (r - l + 1) - maxf > k:
                count[s[l]] -=1
                l +=1 
            res = max(res, (r - l + 1))
        return res

