from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost = pref_cost[n]
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            best = float("inf")
            suffix_cost_from_i = total_cost - pref_cost[i]
            for j in range(i, n):
                sub_cost = pref_cost[j + 1] - pref_cost[i]
                cur = (
                    pref_num[j + 1] * sub_cost
                    + k * suffix_cost_from_i
                    + dp[j + 1]
                )
                if cur < best:
                    best = cur
            dp[i] = best

        return dp[0]