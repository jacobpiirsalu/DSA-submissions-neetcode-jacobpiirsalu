# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # BST traverse each node in the tree
        # compute max(depthLeft) + max(depthRight)
        # store the maximum of that sum and return it
        # note: maxdepth for each node could be memoized

        diameter = 0

        def dfs(node) -> int:
            nonlocal diameter
            if not node: return 0

            left = dfs(node.left)
            right = dfs(node.right)
            diameter =  max(diameter,left + right)
            return max(left,right) + 1
        dfs(root)
        return diameter
