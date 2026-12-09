# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 23456
#      5
#   3     6
# 2   4

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        bst = []
        stack = [root]

        while stack:
            cur = stack.pop()
            if cur.left:
                stack.append(cur.left)
            if cur.right:
                stack.append(cur.right)
            
            bst.append(cur.val)

        bst.sort()
        return bst[k - 1]
                