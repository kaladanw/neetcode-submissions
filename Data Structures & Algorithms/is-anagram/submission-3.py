class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # init 26 length count arrays for each string
        # loop through each string, filling in the count arrays for each (increment char count
        # for the seen letter by one)
        # compare the two count arrays after traversal and return boolean result

        if len(s) != len(t):
            return False
        s_count = {}
        t_count = {}

        for char in s:
            s_count[char] = 1 + s_count.get(char, 0)
        for char in t:
            t_count[char] = 1 + t_count.get(char, 0)
        
        return s_count == t_count