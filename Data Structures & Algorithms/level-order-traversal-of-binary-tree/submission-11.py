# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque([root])
        res = []
        while q:
            cur = []
            for i in range(len(q)):
                curNode = q.popleft()
                if curNode:
                    q.append(curNode.left)
                    q.append(curNode.right)
                    cur.append(curNode.val)
            if cur:
                res.append(cur)
        return res