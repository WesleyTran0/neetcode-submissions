class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        def dfs(sub: List[List[str]], row, col):
            if (row < 0 or row >= len(sub) or col < 0 or col >= len(sub[0])):
                return
            if sub[row][col] == "1":
                sub[row][col] = "0"
                dfs(sub, row + 1, col)
                dfs(sub, row - 1, col)
                dfs(sub, row, col + 1)
                dfs(sub, row, col - 1)

        for i, row in enumerate(grid):
            for j, elem in enumerate(row):
                if elem == "1":
                    dfs(grid, i, j)
                    res += 1
        return res