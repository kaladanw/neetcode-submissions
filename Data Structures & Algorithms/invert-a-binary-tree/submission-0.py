# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        ##      1
        ##     / \
        ##    2   3
        ##   / \ / \
        ##  4  5 6  7
        ## first pass (pop root and swap left and right; queue now has [2, 3])
        ##      1
        ##     / \
        ##    3   2
        ##   / \ / \
        ##  6  7 4  5      
        ## second pass ()
        ##      1
        ##     / \
        ##    3   2
        ##   / \ / \
        ##  7  6 5  4             

        if not root:
            return None
        queue = deque([root])
        while queue:
            node = queue.popleft()
            node.left, node.right = node.right, node.left
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return root
            