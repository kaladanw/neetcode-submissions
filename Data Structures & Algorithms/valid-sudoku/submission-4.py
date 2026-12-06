class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ## iteratively check if the value at each new board position we are seeing in the array exists in the row, column, or square of that position
        ## make sets for each row, col, and square and make one pass through the array checking the current element's existence in each set

        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set) # make keys for each square equal to row//3 and col//3 to correctly match up with board

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if(board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[r//3, c//3]):
                    return False
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                squares[r//3, c//3].add(board[r][c])
        return True
        