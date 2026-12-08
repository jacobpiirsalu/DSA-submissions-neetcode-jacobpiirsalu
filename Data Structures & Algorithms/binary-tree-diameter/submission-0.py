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

        def maxdepth(node):
            if not node: return 0
            return max(maxdepth(node.left)+1, maxdepth(node.right)+1)

        q = deque([root])
        diameter = 0
        while q:
            node = q.pop()
            diameter = max(diameter, maxdepth(node.left)+maxdepth(node.right))
            if node.left: q.appendleft(node.left)
            if node.right: q.appendleft(node.right)
        return diameter
