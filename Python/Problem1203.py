from collections import deque


def topo_sort(nodes, graph, indeg):
    # nodes: 這次要排的節點；graph[u] = 在等 u 的節點們；indeg[v] = v 還在等幾個
    # 有環就回傳 None
    q = deque(x for x in nodes if indeg[x] == 0)   # 沒在等任何人的先進佇列
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:          # 通知等 u 的人：少等一個
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    if len(order) < len(nodes):     # 有人一直沒被排到 → 有環
        return None
    return order


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1. 沒有組的物品（-1）各自給一個新組號：m, m+1, ...
        group = group[:]
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # 2. 讀規則建兩張圖：「j 要在 i 前面」
        #    不同組 → 組與組之間的邊；同組 → 組內物品之間的邊
        group_graph = [[] for _ in range(m)]
        group_indeg = [0] * m
        item_graph = [[] for _ in range(n)]
        item_indeg = [0] * n
        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    item_graph[j].append(i)
                    item_indeg[i] += 1
                else:
                    group_graph[group[j]].append(group[i])
                    group_indeg[group[i]] += 1

        # 3. 先排組的順序
        group_order = topo_sort(range(m), group_graph, group_indeg)
        if group_order is None:
            return []

        # 4. 照組的順序，每組裡面再排一次物品
        members = [[] for _ in range(m)]
        for i in range(n):
            members[group[i]].append(i)

        ans = []
        for g in group_order:
            order = topo_sort(members[g], item_graph, item_indeg)
            if order is None:
                return []
            ans.extend(order)          # 同組的物品連在一起放進答案
        return ans
