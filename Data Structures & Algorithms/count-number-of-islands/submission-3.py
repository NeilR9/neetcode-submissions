class Solution:
    visited = {}
    def dfs_helper(self, x: int, y: int, grid: List[List[str]]):
        if x < 0 or y < 0 or x >= len(grid) or y >= len(grid[x]):
            return 
        if (x,y) in self.visited or grid[x][y] == "0":
            return 
        self.visited[(x,y)] = 1
        self.dfs_helper(x+1, y, grid)
        self.dfs_helper(x, y+1, grid)
        self.dfs_helper(x-1, y, grid)
        self.dfs_helper(x, y-1, grid)
    def numIslands(self, grid: List[List[str]]) -> int:
        islandNum = 0
        self.visited = {}
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1" and self.visited.get((i,j), "Not Found") == "Not Found":
                    islandNum += 1
                    self.dfs_helper(i,j,grid)
        print(f"Islands: {islandNum}")
        return islandNum