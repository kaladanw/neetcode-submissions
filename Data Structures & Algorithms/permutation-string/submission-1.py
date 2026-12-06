class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # make a hashmap of character frequencies for s1
        # do the same for s2 (for the first n1 - length of s1 - chars in s2)
        # check for equality (if already match then return true else now slide the window)
        # loop from n1 to n2
        # decrement the s2 char frequency at i - n1 so that stale values from older substrings
        # don't affect the current map comparison
        # compare the map at each substring and return true if they ever match
        # if the loop exits then return false
        # Time Complexity: O(n2) where n2 is length of s2
        # Space complexity: O(26) for 26 letters in the alphabet

        n1 = len(s1)
        n2 = len(s2)

        if n1 > n2:
            return False

        counts_s1 = [0] * 26
        counts_s2 = [0] * 26

        for i in range(n1):
            counts_s1[ord(s1[i]) - ord('a')] +=1
            counts_s2[ord(s2[i]) - ord('a')] +=1
        
        # example s1 = 'abc' , s2 - 'lecabee'
        # have counts for abc and lec 
        # don't match so now have to slide window
        if counts_s1 == counts_s2:
            return True
        
        for i in range(n1, n2):
            counts_s2[ord(s2[i-n1]) - ord('a')] -=1
            counts_s2[ord(s2[i]) - ord('a')] += 1
            if counts_s1 == counts_s2:
                return True
        return False
        