class DSU(object):
    def __init__(self, n):
        self.parent = list(range(n))   # 一開始每個人自己一組，自己就是根

    def find(self, x):
        while self.parent[x] != x:     # 還沒走到根就繼續往上
            self.parent[x] = self.parent[self.parent[x]]   # 路徑壓縮（下面解釋）
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:                   # 不同組才需要合併
            self.parent[ra] = rb       # 讓 a 的根掛到 b 的根底下

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        disjoint_set = DSU(len(s))
        for i in pairs:
            disjoint_set.union(i[0], i[1])
        groups = {}
        for i in range(len(s)):
            root = disjoint_set.find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(i)
        ans = list(s)

        for positions in groups.values():          # 一組一組處理
            letters = sorted(s[i] for i in positions)   # ① 取出這組的字母 ② 排序
            for k in range(len(positions)):             # ③ 第 k 小的字母放到第 k 個位置
                ans[positions[k]] = letters[k]
        return "".join(ans) 