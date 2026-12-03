
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1

                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort function
        def topo_sort(graph, indegree, size):

            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        queue.append(nei)

            if len(result) == size:
                return result

            return []

        # Sort items
        item_order = topo_sort(item_graph, item_indegree, n)

        # Sort groups
        group_order = topo_sort(group_graph, group_indegree, m)

        if not item_order or not group_order:
            return []

        # Store sorted items group-wise
        grouped_items = defaultdict(list)

        for item in item_order:
            grouped_items[group[item]].append(item)

        # Combine groups in sorted order
        answer = []

        for g in group_order:
            answer.extend(grouped_items[g])

        return answer
