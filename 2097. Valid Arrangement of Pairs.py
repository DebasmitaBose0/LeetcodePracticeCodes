from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj: dict[int, list[int]] = defaultdict(list)
        in_deg: dict[int, int] = defaultdict(int)
        out_deg: dict[int, int] = defaultdict(int)

        # 1. Build directed graph: start -> end
        for start, end in pairs:
            adj[start].append(end)
            out_deg[start] += 1
            in_deg[end] += 1

        # 2. Pick starting node:
        # If an Eulerian path exists (non-circuit), start where out_deg - in_deg == 1.
        # Otherwise (Eulerian circuit), any node with out_deg > 0 works.
        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break

        # 3. Iterative Hierholzer's algorithm to build reversed node path
        stack: list[int] = [start_node]
        rev_nodes: list[int] = []

        while stack:
            curr = stack[-1]
            if adj[curr]:
                nxt = adj[curr].pop()
                stack.append(nxt)
            else:
                rev_nodes.append(stack.pop())

        # 4. Reverse nodes and convert consecutive nodes into [u, v] pairs
        rev_nodes.reverse()
        return [
            [rev_nodes[i], rev_nodes[i + 1]] for i in range(len(rev_nodes) - 1)
        ]