
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs):

        graph = defaultdict(list)
        degree = defaultdict(int)

        # Build graph and calculate degree difference
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Find starting node
        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        # Hierholzer's Algorithm
        stack = [start]
        result = []

        while stack:
            node = stack[-1]

            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                node = stack.pop()

                if stack:
                    result.append([stack[-1], node])

        return result[::-1]
