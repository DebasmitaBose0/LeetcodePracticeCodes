class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:
            if hamsters[i] == "H":
                # Prefer placing a bucket to the right (i + 1) so it can also feed i + 2
                if i + 1 < n and hamsters[i + 1] == ".":
                    buckets += 1
                    # Skip i + 1 (bucket) and i + 2 (if it's a hamster, it's already fed)
                    i += 3
                    continue
                # Otherwise, fall back to placing a bucket to the left (i - 1)
                elif i - 1 >= 0 and hamsters[i - 1] == ".":
                    buckets += 1
                    i += 1
                # No adjacent empty spot on either side
                else:
                    return -1
            else:
                i += 1

        return buckets