# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        best = root
        while best:
            print(best.val)
            if best.val < p.val and best.val < q.val:
                best = best.right
            elif best.val > p.val and best.val > q.val:
                best = best.left
            else:
                return best