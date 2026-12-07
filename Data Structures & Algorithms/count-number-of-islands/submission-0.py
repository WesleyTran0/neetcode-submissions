class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def remove(row: int, col: int, inner: List[List[str]]):
            if row < 0 or row >= len(inner) or col < 0 or col >= len(inner[0]):
                return
            elif inner[row][col] == "0":
                return
            else:
                inner[row][col] = "0"
                remove(row - 1, col, inner)
                remove(row, col - 1, inner)
                remove(row + 1, col, inner)
                remove(row, col + 1, inner)
        
        count = 0
        for i, row in enumerate(grid):
            for j, elem in enumerate(row):
                if elem == "0":
                    continue
                else:
                    count += 1
                    remove(i, j, grid)
        return count


