
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x != root_y:
                parent[root_y] = root_x

        # Connect all swappable indices
        for a, b in pairs:
            union(a, b)

        # Group characters by their connected component
        groups = {}

        for i in range(n):
            root = find(i)
            groups.setdefault(root, []).append(s[i])

        # Sort each group's characters
        for chars in groups.values():
            chars.sort(reverse=True)

        # Build the smallest possible string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
