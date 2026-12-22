class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        neighbors = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        ROWS = len(grid)
        COLS = len(grid[0])
        visited = set()
        res = 0

        def dfs(row, col):
            if (row, col) in visited or col >= COLS or row >= ROWS or row < 0 or col < 0 or grid[row][col] == "0":
                return
            visited.add((row, col))
            for i, j in neighbors:
                dfs(row + i, col + j)

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1" and (i, j) not in visited:
                    print("called")
                    res += 1
                    dfs(i, j)
        return res


