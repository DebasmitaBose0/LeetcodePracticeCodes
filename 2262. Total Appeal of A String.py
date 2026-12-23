class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = [-1] * 26
        total_appeal = 0
        current_appeal = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord("a")
            # New distinct substrings ending at i that include ch:
            # from (last_seen[idx] + 1) up to i inclusive.
            current_appeal += i - last_seen[idx]
            total_appeal += current_appeal
            last_seen[idx] = i

        return total_appeal