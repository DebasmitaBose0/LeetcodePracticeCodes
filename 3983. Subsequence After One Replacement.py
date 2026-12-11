class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # 1. Check if s is already a subsequence of t (at most one -> zero replacements allowed)
        j = 0
        for ch in s:
            while j < m and t[j] != ch:
                j += 1
            if j == m:
                break
            j += 1
        else:
            return True

        # 2. left[i]: earliest index in t where s[0..i] can finish matching (-1 if impossible)
        left = [-1] * n
        j = 0
        for i, ch in enumerate(s):
            while j < m and t[j] != ch:
                j += 1
            if j == m:
                break
            left[i] = j
            j += 1

        # 3. right[i]: latest index in t where s[i..n-1] can start matching (m if impossible)
        right = [m] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            ch = s[i]
            while j >= 0 and t[j] != ch:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1

        # 4. Try replacing s[i] with any character; we need at least one index in t between
        # the prefix end (prev_idx) and suffix start (next_idx).
        for i in range(n):
            prev_idx = left[i - 1] if i > 0 else -1
            next_idx = right[i + 1] if i + 1 < n else m

            if i > 0 and prev_idx == -1:
                continue
            if i + 1 < n and next_idx == m:
                continue
            if next_idx - prev_idx >= 2:
                return True

        return False