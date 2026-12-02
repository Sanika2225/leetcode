
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px != py:
                parent[px] = py

        # Connect indices
        for a, b in pairs:
            union(a, b)

        # Group characters by connected component
        groups = {}

        for i in range(len(s)):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Sort characters in each group
        for root in groups:
            groups[root].sort(reverse=True)

        # Build the smallest string
        result = []

        for i in range(len(s)):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
