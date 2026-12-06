class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        longest = 0
        seen = set()
        for r in range(len(s)):
            currChar = s[r]
            while currChar in seen:
                seen.remove(s[l])
                l += 1
            seen.add(currChar)
            longest = max(longest, len(seen))
        return longest
        # find length of longest substring without a repeating character
        # can also think about this as a subproblem of how to notice when you first repeat a character
        # one approach is to have a seen set. at each char in s, check if it exists in seen, add it to the set if not. if it does exist then compare the length of set to the longest set we've had thus far. 
        # if it's greater then update longest.
        # now clear set (empty out its elements) and add the current char (the first repeated char of the last substring) to the newly empty set to mark it as the start of a new substring
        # Time: O(N) -> loop through s once
        # Space: O(N) -> set may hold every element of s
        # N chars
        # DS needed: seen set(of chars), longest int to return as output

        # have to consider where to start the new substring from after we find the first repeat
        # case s = "dvdf": add d and v to seen then see d again. in current implementation I start from the new d, but I actually need to start from v
        # so actually, i need to start the new substring from the index + 1 of the first instance of the repeated char.

     # can do a window approach where we only move the left pointer when we encounter a duplicate.
     # increment through s with two pointers, l (starting at s[0]) and r (starting at s[1])
     # can do string comparisons by checking if next viewed char is in s[l:r] so don't need to make a set