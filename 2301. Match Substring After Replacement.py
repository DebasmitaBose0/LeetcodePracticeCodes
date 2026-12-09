from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        # can_map[old_ch] holds all valid replacement chars (plus old_ch itself)
        can_map = defaultdict(set)
        for old_ch, new_ch in mappings:
            can_map[old_ch].add(new_ch)

        # Check every candidate window s[i : i + m]
        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                target = s[i + j]
                src = sub[j]
                if src != target and target not in can_map[src]:
                    matched = False
                    break
            if matched:
                return True

        return False