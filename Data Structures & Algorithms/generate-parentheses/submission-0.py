class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # want to explore all options through backtracking
        # can add an open paranthese until they equal n
        # can only add a closed paranthese when less than the amount of opens

        stack = []
        res = []
        countOpen, countClosed = 0,0

        def backtrack(countOpen: int, countClosed: int):
            if countOpen == countClosed == n:
                res.append("".join(stack))
                return
            if countOpen < n:
                stack.append('(')
                backtrack(countOpen + 1, countClosed)
                stack.pop()
                
            if countClosed < countOpen:
                stack.append(')')
                backtrack(countOpen, countClosed + 1)
                stack.pop()
        backtrack(0,0)
        return res

        