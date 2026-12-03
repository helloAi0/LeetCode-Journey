class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1: 
                group[i] = m
                m += 1
        group_items =[[] for _ in range(m)]
        for i in range(n):
            group_items[group[i]].append(i)
        group_graph = [set() for _ in range(m)]
        group_indegree = [0] * m
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        for i in range(n):
            for prev in beforeItems[i]:
                if group[i] == group[prev]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    if group[i] not in group_graph[group[prev]]:
                        group_graph[group[prev]].add(group[i])
                        group_indegree[group[i]] += 1
        queue = deque()
        for g in range(m):
            if group_indegree[g] == 0:
                queue.append(g)
        group_order = []
        while queue:
            g = queue.popleft()
            group_order.append(g)
            for nxt in group_graph[g]:
                group_indegree[nxt] -= 1
                if group_indegree[nxt] == 0:
                    queue.append(nxt)
        if len(group_order) != m:
            return []
        answer = []
        for g in group_order:
            queue = deque()

            for item in group_items[g]:
                if item_indegree[item] == 0:
                    queue.append(item)

            count = 0

            while queue:
                item = queue.popleft()
                answer.append(item)
                count += 1

                for nxt in item_graph[item]:
                    item_indegree[nxt] -= 1

                    if item_indegree[nxt] == 0:
                        queue.append(nxt)

            if count != len(group_items[g]):
                return []

        return answer
