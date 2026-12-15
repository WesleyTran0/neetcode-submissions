class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        
        def dfs(l, r, cur):
            if len(cur) == n * 2:
                res.append(cur)
                return
            
            if l < n:
                dfs(l + 1, r, cur + "(")
            if r < l:
                dfs(l, r + 1, cur + ")")

        dfs(0, 0, "")
        return res
