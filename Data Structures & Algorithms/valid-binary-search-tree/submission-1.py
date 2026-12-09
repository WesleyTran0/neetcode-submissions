# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def validate(sub: Optional[TreeNode], left, right):
            if not sub:
                return True

            if sub.val > left and sub.val < right:
                return (validate(sub.left, left, sub.val) 
                        and validate(sub.right, sub.val, right))
            else:
                return False
        
        return validate(root, -float("inf"), float("inf"))
