# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # global depth int
        # traverse through tree using DFS with a stack
        # start the stack with root and depth = 1
        # append the left and right to the stack, each with depth = depth + 1
        # pop out top of the stack then append their left and right if possible, increment depth and continue until stack is empty

        if not root:
            return 0
        stack = [[root, 1]]
        res = 0
        while stack:
            node, depth = stack.pop()
            if node:
                res = max(depth, res)
                stack.append([node.left, 1 + depth])
                stack.append([node.right, 1 + depth])
        
        return res
        
            