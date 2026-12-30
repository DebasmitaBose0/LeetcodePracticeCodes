from typing import List


class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark ranges illuminated by existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        cov = 0
        covered_by_new = -1

        # Greedily cover the leftmost invisible position i
        # by placing a bulb at i + 1 (covers i, i + 1, i + 2)
        for i in range(n):
            cov += diff[i]
            if cov == 0 and i > covered_by_new:
                ans += 1
                covered_by_new = i + 2

        return ans