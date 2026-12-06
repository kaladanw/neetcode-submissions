class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # increment count of each letter in a dictionary for each word
        # compare dictionaries at the end, return boolean result

        s_count = {}
        t_count = {}

        if len(s) != len(t):
            return False

        for c in s:
            s_count[c] = 1 + s_count.get(c, 0)
        for c in t:
            t_count[c] = 1 + t_count.get(c, 0)
        return s_count == t_count

        