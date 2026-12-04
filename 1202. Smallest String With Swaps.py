class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # Path halving
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                parent[ra] = rb
            elif rank[ra] > rank[rb]:
                parent[rb] = ra
            else:
                parent[rb] = ra
                rank[ra] += 1

        # 1. Connect swappable indices
        for a, b in pairs:
            union(a, b)

        # 2. Group indices and characters by component root
        components: dict[int, list[int]] = {}
        for i in range(n):
            root = find(i)
            components.setdefault(root, []).append(i)

        # 3. Sort indices & characters independently per component and assign
        res = list(s)
        for indices in components.values():
            chars = sorted(res[i] for i in indices)
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return "".join(res)