from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # pref[i]: length of longest non-decreasing subarray ending at index i
        pref = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pref[i] = pref[i - 1] + 1

        # suff[i]: length of longest non-decreasing subarray starting at index i
        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        # Base case: no replacement needed, or replace an endpoint to extend an adjacent run by 1
        ans = max(max(pref), max(suff))
        if n > 1:
            ans = max(ans, suff[1] + 1, pref[n - 2] + 1)

        # For each internal index i, consider replacing nums[i]
        for i in range(1, n - 1):
            # Extend left prefix by 1 (by setting nums[i] = nums[i - 1])
            ans = max(ans, pref[i - 1] + 1)
            # Extend right suffix by 1 (by setting nums[i] = nums[i + 1])
            ans = max(ans, suff[i + 1] + 1)
            # Merge left prefix and right suffix if they can be bridged cleanly
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])

        return ans