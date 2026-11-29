class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROWS, COLS = len(obstacleGrid), len(obstacleGrid[0])

        prev = [0] * COLS

        for r in range(ROWS - 1, -1, -1):
            curr = [0] * COLS
            if r == ROWS - 1:
                curr[-1] = 1 if obstacleGrid[r][-1] == 0 else 0
            else:
                curr[-1] = prev[-1] if obstacleGrid[r][-1] == 0 else 0

            for c in range(COLS - 2, -1, -1):
                curr[c] = curr[c + 1] + prev[c] if obstacleGrid[r][c] == 0 else 0

            prev = curr

        return prev[0]
