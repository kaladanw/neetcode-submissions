class Solution:
    def minWindow(self, s: str, t: str) -> str:
        S = len(s)
        T = len(t)
        t_chars = {}
        min_window = 10**6
        starting_idx = 0
        l = 0
        if T > S:
            return ""
        # make char frequency map / dict of t -> {X: 1, Y: 1, Z: 1}
        # build frequency map for s within a window
        # check the window map to see if it ever equals t_chars
        # when that happens, start shrinking the window
        # on each shrink, check if the left char that is being removed affects validity of the window
        # change the window map as needed if affected
        # if it is now invalid, then grow the window to the right again
        # continue comparison until loop exits
        # if the minimum window integer is still 10**6, then return " "
        # else return a splice of s from starting index to starting index + min_window

        # DS needed: maps for t and window, ints for min_window and starting_idx and pointers
        # helper for checking window validity
        # Time complexity: O(n) for n chars in s
        # Space complexity: O(52) for 52 char possible entries (lower and upper) in the frequency maps
        for c in t:
            t_chars[c] = 1 + t_chars.get(c, 0)
        have, need = 0, len(t_chars)
        window_chars = {}
        
        for r in range (S):
            c = s[r] # r = 6, w_chars -> {O:2, U:1, Z:1, D:1, Y:1, X:1}
            window_chars[c] = 1 + window_chars.get(c,0)
            if c in t_chars and t_chars[c] == window_chars[c]:
                have += 1
            while have == need:
                w = r - l + 1
                if w < min_window:
                    min_window = w
                    start_idx = l
                if s[l] in t_chars and window_chars[s[l]] == t_chars[s[l]]:
                    have -= 1
                if window_chars[s[l]] == 1:
                    del window_chars[s[l]]
                else: window_chars[s[l]] -= 1
                l += 1
        if min_window == 10**6:
            return ""
        return s[start_idx: start_idx + min_window]
            