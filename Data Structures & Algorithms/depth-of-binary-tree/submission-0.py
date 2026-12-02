# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        maxDepth = 0
        
        def dfs(node,depth):
            nonlocal maxDepth
            if not node.right and not node.left:
                maxDepth = max(maxDepth,depth+1)
                return
            
            if node.left: dfs(node.left, depth+1)
            if node.right: dfs(node.right, depth+1)

        dfs(root,0)
        return maxDepth