# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []

        stack = [root]
        res = []

        while stack:
            cur = []
            qLen = len(stack)
            for i in range(qLen):
                curNode = stack.pop(0)
                if curNode:
                    stack.append(curNode.left)
                    stack.append(curNode.right)
                    cur.append(curNode.val)
                else:
                    continue

            if cur:
                res.append(cur)

        return res
