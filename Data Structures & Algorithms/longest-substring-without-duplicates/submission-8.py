class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # loop through s with l, r
        # store each seen char in a seen set
        # if a new char that we see at s[r] is already in seen
        # now we must start a new substring
        # before that, we should store the length of the current substring
        # compare that length to the length of the longest substring and update if longer
        # increment l by 1
        # continue until loop exits
        # return longest
        # DS needed: ints for longest and pointers, set for seen set
        # TC: one loop of s -> O(n) where n is the length of s / # of chars in s
        # SC: O(26) possible letters in the set so constant space

        l = longest = 0
        seen = set()
        for r in range(len(s)):
            c = s[r]
            while c in seen:
                tbd = s[l]
                seen.discard(tbd) # "zxyz"
                l += 1
            else:
                seen.add(c)
            length = r - l + 1
            longest = max(length, longest)
        return longest