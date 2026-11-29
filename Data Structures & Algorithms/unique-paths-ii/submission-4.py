class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROWS, COLS = len(obstacleGrid), len(obstacleGrid[0])
        cache = [[0] * COLS for _ in range(ROWS)]

        def dp(r, c):
            if r == ROWS - 1 and c == COLS - 1 and obstacleGrid[r][c] != 1:
                return 1

            if r == ROWS or c == COLS or obstacleGrid[r][c] == 1:
                return 0

            if cache[r][c] > 0:
                return cache[r][c]

            cache[r][c] = dp(r + 1, c) + dp(r, c + 1)
            return cache[r][c]

        return dp(0, 0)
