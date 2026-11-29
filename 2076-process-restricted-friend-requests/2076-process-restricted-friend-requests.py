class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        def find(x):
            if parent [x] != x:
                parent[x] = find(parent[x])
            return parent [x]
        result = []
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)
            if root_u == root_v:
                result.append(True)
                continue
            allowed = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                if((root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u)):
                    allowed = False
                    break
            if allowed:
                parent[root_v] = root_u
                result.append(True)
            else:
                result.append(False)
        return result
