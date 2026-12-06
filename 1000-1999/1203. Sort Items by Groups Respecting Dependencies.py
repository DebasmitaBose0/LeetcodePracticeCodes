from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Give each ungrouped item (-1) its own unique group ID
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        total_groups = next_group

        group_adj = defaultdict(set)
        group_indegree = [0] * total_groups

        item_adj = defaultdict(list)
        item_indegree = [0] * n

        # Build both dependency graphs
        for curr in range(n):
            curr_grp = group[curr]
            for prev in beforeItems[curr]:
                prev_grp = group[prev]

                # Item dependency: prev -> curr
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                # Group dependency: prev_grp -> curr_grp (avoid duplicate edges)
                if prev_grp != curr_grp and curr_grp not in group_adj[prev_grp]:
                    group_adj[prev_grp].add(curr_grp)
                    group_indegree[curr_grp] += 1

        def topo_sort(num_nodes: int, adj: dict, indegree: list[int]) -> list[int]:
            q = deque([u for u in range(num_nodes) if indegree[u] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == num_nodes else []

        sorted_groups = topo_sort(total_groups, group_adj, group_indegree)
        if not sorted_groups:
            return []

        sorted_items = topo_sort(n, item_adj, item_indegree)
        if not sorted_items:
            return []

        # Bucket sorted items by their group ID
        items_in_group = defaultdict(list)
        for item in sorted_items:
            items_in_group[group[item]].append(item)

        # Combine in sorted group order
        result = []
        for grp in sorted_groups:
            result.extend(items_in_group[grp])

        return result