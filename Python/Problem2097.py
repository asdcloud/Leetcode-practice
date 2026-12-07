from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        # 1. 建圖：每個 pair 是一條 start → end 的邊，順便算 in / out
        #    節點值最大到 1e9，所以用 dict 而不是 list
        graph = defaultdict(list)
        out_deg = defaultdict(int)
        in_deg = defaultdict(int)
        for a, b in pairs:
            graph[a].append(b)
            out_deg[a] += 1
            in_deg[b] += 1

        # 2. 找起點：out = in + 1 的點；沒有的話（繞一圈的情況）隨便挑一個有邊的點
        start = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start = node
                break

        # 3. 用 stack 模擬 DFS（Hierholzer）
        #    stack 最上面 = 目前所在的點
        #    還有出邊 → 拿一條走過去（pop 掉 = 刪掉這條邊）
        #    沒有出邊 → 卡住了，這個點確定排在後面，記進 path
        stack = [start]
        path = []
        while stack:
            u = stack[-1]
            if graph[u]:
                stack.append(graph[u].pop())
            else:
                path.append(stack.pop())

        # 4. path 是從終點往回記的，反轉後相鄰兩個點組成一個 pair
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
