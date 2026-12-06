class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        # isolate the row that target is in
        # binary search the rows by comparing the start and end of the middle row to target
        # shift top and bottom of the row range that we are searching as needed based on the comparison
        # take the row that is found from this search and then binary search within just that row and return True or False if target is present

        top, bottom = 0, len(matrix) - 1
        col_n = len(matrix[0]) - 1

        while top <= bottom:
            row = (top + bottom) // 2
            if target < matrix[row][0]:
                bottom = row - 1
            elif target > matrix[row][col_n]:
                top = row + 1
            else:
                break
        l, r = 0, col_n
        while l <= r:
            mid = (l + r) // 2
            if target > matrix[row][mid]:
                l = mid + 1
            elif target < matrix[row][mid]:
                r = mid - 1
            else:
                return True
        
        return False