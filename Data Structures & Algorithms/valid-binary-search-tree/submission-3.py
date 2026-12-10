# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(sub: Optional[TreeNode], l, r):
            if not sub:
                return True
            
            if l < sub.val < r:
                return dfs(sub.left, l, sub.val) and dfs(sub.right, sub.val, r)
            else:
                return False
        
        return dfs(root, -float("inf"), float("inf"))
        