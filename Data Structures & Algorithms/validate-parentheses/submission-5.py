class Solution:
    def isValid(self, s: str) -> bool:
        # input 1 edge case
        if len(s) <= 1:
            return False
        # make a dictionary mapping open brackets to close brackets
        bracket_map = {
            '(': ')',
            '{': '}',
            '[': ']'
        }
        stack = []
        for c in s:
            if c in bracket_map:
                stack.append(c)
            elif c not in bracket_map and not stack:
                return False
            else:
                open_candidate = stack.pop()
                if bracket_map[open_candidate] != c:
                    return False
        return not stack
