class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        result = []

        for r1 in range(rows):
            for c1 in range(cols):
                if land[r1][c1] == 1:
                    # Extend right to find bottom-right column c2
                    c2 = c1
                    while c2 + 1 < cols and land[r1][c2 + 1] == 1:
                        c2 += 1

                    # Extend down to find bottom-right row r2
                    r2 = r1
                    while r2 + 1 < rows and land[r2 + 1][c1] == 1:
                        r2 += 1

                    # Mark the entire rectangular group as visited
                    for r in range(r1, r2 + 1):
                        for c in range(c1, c2 + 1):
                            land[r][c] = 0

                    result.append([r1, c1, r2, c2])

        return result