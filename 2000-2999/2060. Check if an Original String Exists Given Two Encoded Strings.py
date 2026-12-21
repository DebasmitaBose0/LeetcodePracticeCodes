class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def get_lengths(s: str) -> set[int]:
            # Consecutive digits have length at most 3, so we can enumerate all
            # possible wildcard lengths represented by a digit run.
            n = len(s)
            dp = [set() for _ in range(n + 1)]
            dp[0].add(0)
            for i in range(n):
                if s[i].isdigit():
                    val = 0
                    for j in range(i, min(n, i + 3)):
                        if not s[j].isdigit():
                            break
                        val = val * 10 + int(s[j])
                        for prev in dp[i]:
                            dp[j + 1].add(prev + val)
            return dp

        from functools import lru_cache

        n1, n2 = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # diff > 0: s1 has `diff` more unmatched wildcard chars ahead of s2
            # diff < 0: s2 has `-diff` more unmatched wildcard chars ahead of s1
            if i == n1 and j == n2:
                return diff == 0

            # Consume digits from s1 to advance diff
            if i < n1 and s1[i].isdigit():
                val = 0
                k = i
                while k < n1 and s1[k].isdigit():
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        return True
                    k += 1
                return False

            # Consume digits from s2 to reduce diff
            if j < n2 and s2[j].isdigit():
                val = 0
                k = j
                while k < n2 and s2[k].isdigit():
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        return True
                    k += 1
                return False

            # Both are letters (or one is exhausted)
            if diff > 0:
                # s1 still owes `diff` wildcard chars; consume 1 letter from s2
                return j < n2 and dfs(i, j + 1, diff - 1)
            if diff < 0:
                # s2 still owes `-diff` wildcard chars; consume 1 letter from s1
                return i < n1 and dfs(i + 1, j, diff + 1)

            # diff == 0: both must have a matching letter at i and j
            return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)