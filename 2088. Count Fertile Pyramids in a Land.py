class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_regular(mat: list[list[int]]) -> int:
            m, n = len(mat), len(mat[0])
            # dp[r][c] = max pyramid height with apex at (r, c)
            dp = [[0] * n for _ in range(m)]
            total = 0

            for r in range(m - 1, -1, -1):
                for c in range(n):
                    if mat[r][c] == 0:
                        continue
                    if r + 1 < m and mat[r + 1][c] == 1:
                        left = dp[r + 1][c - 1] if c - 1 >= 0 else 0
                        right = dp[r + 1][c + 1] if c + 1 < n else 0
                        below = dp[r + 1][c]
                        dp[r][c] = 1 + min(left, below, right)
                    else:
                        dp[r][c] = 1

                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

            return total

        regular_pyramids = count_regular(grid)
        inverse_pyramids = count_regular(grid[::-1])
        return regular_pyramids + inverse_pyramids