from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())
        extra_distinct = len(freq) - k
        if extra_distinct <= 0:
            return 0
        return sum(freq[:extra_distinct])