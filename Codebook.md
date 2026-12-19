# Codebook（Python3）

練習時碰到的「工具」整理。每段程式碼都可以直接複製執行。

- [Python 小抄](#python-小抄)
- [前綴和（Prefix Sum）](#前綴和prefix-sum)
- [Greedy](#greedy)
- [DP：切段（Partition DP）](#dp切段partition-dp)
- [二分搜答案](#二分搜答案)
- [Stack](#stack)
- [DSU（Union-Find）](#dsuunion-find)
- [建圖](#建圖)
- [DFS](#dfs)
- [拓撲排序（Kahn）](#拓撲排序kahn)
- [一筆畫（Eulerian path，Hierholzer）](#一筆畫eulerian-pathhierholzer)

---

## Python 小抄

C/C++ 寫習慣後，在 Python 容易踩的坑。

```python
# 1. = 不會複製，兩個名字指向同一個 list
a = [1, 2, 3]
b = a          # b 改了 a 也會跟著改
b = a[:]       # 複製一層（一維 list 夠用）
import copy
b = copy.deepcopy([[1], [2]])   # 多層 list 要用 deepcopy；變數不要取名叫 copy

# 2. 開二維 list：不能用 [[]] * n（n 格會共用同一個 list）
graph = [[] for _ in range(5)]

# 3. 字串不能修改，也沒有 append
s = "abc"
chars = list(s)        # 轉成 list 才能改
chars[0] = "z"
s = "".join(chars)     # "zbc"
parts = []             # 迴圈裡要一直接字串：先收集進 list，最後 join
for c in "hi":
    parts.append(c.upper())
s = "".join(parts)     # "HI"

# 4. 字元和數字互轉（C 的 c - 'a'）
ord("b") - ord("a")    # 1
chr(ord("a") + 2)      # "c"
int("7")               # 7：數字字元轉整數（C 的 c - '0'）；也可以 ord("7") - ord("0")
for i in range(1, 10, 2):   # 第三個參數是間隔：1, 3, 5, 7, 9（1844 只看奇數 index）
    pass

# 5. 運算子
7 / 2      # 3.5（一定是浮點數）
7 // 2     # 3  （整數除法，往負無限大取整）
2 ** 10    # 1024（次方；^ 是 XOR）
p, k = 7, 2
(p + k - 1) // k   # 4，向上取整 ceil(p / k)，不經過浮點數

# 6. dict / defaultdict：key → value 的對照表，查詢 O(1)
d = {}                 # 空 dict
d["a"] = 1             # 新增；key 已存在就是覆蓋
d = {"a": 1, "b": 2}   # 直接寫內容
d["a"]                 # 1；key 不存在會 KeyError
d.get("z", 0)          # key 不存在時回傳預設值 0，不報錯
"a" in d               # 檢查 key 在不在
del d["b"]             # 刪除
for key, val in d.items():   # 只要 key：for key in d；只要 value：d.values()
    pass
d = dict(zip([1, 2], [100, 200]))   # 兩個 list 配對成 dict（1357）：{1: 100, 2: 200}
cnt = {}
for c in "hello":
    cnt[c] = cnt.get(c, 0) + 1      # 計數：{'h': 1, 'e': 1, 'l': 2, 'o': 1}
from collections import defaultdict
cnt = defaultdict(int)     # 沒出現過的 key 自動當 0
cnt["x"] += 1
groups = defaultdict(list) # 沒出現過的 key 自動給 []
groups["g"].append(1)

# 7. set：不重複、沒有順序，查「在不在」是 O(1)（list 的 in 是 O(n)）
st = set()             # 空 set 只能這樣寫，{} 是空的 dict
st.add("a")
"a" in st              # True
st.discard("a")        # 刪除，不存在也不會報錯（remove 會報錯）
{1, 2, 3} | {2, 4}     # 聯集 {1, 2, 3, 4}；& 交集；- 差集
pairs = {("t", "7")}   # 可以放 tuple，不能放 list（list 可修改 → unhashable）
("t", "7") in pairs    # True
can = defaultdict(set) # dict 的 value 是 set：一個 key 對應好幾個值（2301）
can["t"].add("7")
can["t"].add("8")
"8" in can["t"]        # True；注意：查不存在的 key 會順便把它建出來

# 8. 佇列：用 deque，不要用 list.pop(0)（那是 O(n)）
from collections import deque
q = deque([1, 2])
q.append(3)            # 從尾巴放
q.popleft()            # 從頭拿，O(1)

# 9. 最小公倍數 / 最大公因數
import math
math.gcd(12, 18)       # 6
math.lcm(4, 6)         # 12（Python 3.9+）

# 10. 遞迴預設上限約 1000 層，深度可能到 1e5 時改用 stack 手寫
```

---

## 前綴和（Prefix Sum）

**什麼時候用**：要反覆算「某一段的總和」。每次重新加一遍是 O(n)，全部算完就是 O(n²)；先算好前綴和，之後每段都是 O(1)。

**題目**：2256

```python
nums = [2, 5, 3, 9, 5, 3]

# 寫法 1：只需要「前面 / 後面」兩段 → 邊走邊累加
total = sum(nums)
left = 0
for i in range(len(nums)):
    left += nums[i]          # nums[0..i] 的總和
    right = total - left     # nums[i+1..] 的總和
print(left, right)           # 27 0

# 寫法 2：要任意一段 [l, r] 的總和 → 先建前綴和陣列
prefix = [0] * (len(nums) + 1)          # prefix[k] = 前 k 個的總和，prefix[0] = 0
for i, x in enumerate(nums):
    prefix[i + 1] = prefix[i] + x
l, r = 1, 3
print(prefix[r + 1] - prefix[l])        # nums[1] + nums[2] + nums[3] = 17
```

**檢查清單**
- 前綴和陣列多開一格（長度 n+1），`prefix[0] = 0`，區間 `[l, r]` 才能統一寫成 `prefix[r+1] - prefix[l]`。
- 算平均時注意分母可能是 0（2256 的「後面 0 個」要特判）。

**延伸：前後綴分解**（3983、3738、3872）

「選一個位置 i 做特別處理，左邊、右邊各自照規則」的題目：先從左邊跑一次存成 `pre[]`、從右邊跑一次存成 `suf[]`，再對每個 i 用 `pre[i]` 和 `suf[i+1]` O(1) 判斷。
不要讓左右兩邊同時往中間推，那樣「特別處理的位置」會被固定在相遇的地方，沒辦法試其他位置。
也不要只在「斷掉的地方」試：要換的可能是斷點前面那個（3738 的 `[1,2,5,3,4]` 要換的是 5，不是 3），每個 i 都試最保險。
3872（等差）跟 3738 同一套，但「左右兩段接起來」的條件比較嚴：換成正中間的值，公差 `d = (nums[i+1]-nums[i-1]) // 2`，差必須是偶數，而且左段、右段**自己的公差也要剛好是 d** 才能整段接上，不然只能接 3 個。

```python
# 例：3738，最多換一個數字，最長的非遞減子陣列
def longest_subarray(nums):
    n = len(nums)
    left = [1] * n               # left[i]：以 i 結尾的非遞減長度
    for i in range(1, n):
        if nums[i] >= nums[i - 1]:
            left[i] = left[i - 1] + 1
    right = [1] * n              # right[i]：以 i 開頭的非遞減長度
    for i in range(n - 2, -1, -1):
        if nums[i] <= nums[i + 1]:
            right[i] = right[i + 1] + 1
    ans = max(left)
    for i in range(n):           # 換掉 nums[i]
        if i > 0:
            ans = max(ans, left[i - 1] + 1)
        if i < n - 1:
            ans = max(ans, right[i + 1] + 1)
        if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
            ans = max(ans, left[i - 1] + 1 + right[i + 1])
    return ans

print(longest_subarray([1, 2, 5, 3, 4]))    # 5
```

```python
# 例：3983，s 最多換一個字元，能不能變成 t 的子序列
def can_make_subsequence(s, t):
    n, m = len(s), len(t)
    pre = [0] * (n + 1)          # pre[i]：s[:i] 從左邊貪心配完後，t 下一個可用位置（配不完 = m+1）
    j = 0
    for i in range(n):
        while j < m and t[j] != s[i]:
            j += 1
        pre[i + 1] = j + 1 if j < m else m + 1
        j += 1
    suf = [0] * (n + 1)          # suf[i]：s[i:] 從右邊貪心配完後，用到的最左位置（配不完 = -1）
    suf[n] = m
    j = m - 1
    for i in range(n - 1, -1, -1):
        while j >= 0 and t[j] != s[i]:
            j -= 1
        suf[i] = j if j >= 0 else -1
        j -= 1
    if pre[n] <= m:
        return True
    return any(pre[i] < suf[i + 1] for i in range(n))   # 中間留得下一格給換掉的 s[i]

print(can_make_subsequence("aa", "ba"))    # True
```

---

## Greedy

**什麼時候用**：每一步都能做「現在看起來最好」的選擇，而且說得出**為什麼這樣選不會吃虧**。說不出來的話，通常要改用 DP。

**題目**：3947、2086

**寫之前先問自己**：有兩種選擇時，哪一種「留給後面的空間」比較大？

```python
# 例：2086，倉鼠 H 左邊或右邊要有桶子，求最少桶子數
# 由左往右掃，遇到還沒餵到的倉鼠，優先放右邊：
# 左邊的桶子只能餵到這隻，右邊的還可能順便餵到下一隻（H.H 一個就夠）
def minimum_buckets(hamsters):
    s = list(hamsters)
    n = len(s)
    count = 0
    for i in range(n):
        if s[i] != "H":
            continue
        if i - 1 >= 0 and s[i - 1] == "B":       # 左邊已經有桶子
            continue
        if i + 1 < n and s[i + 1] == ".":        # 優先放右邊
            s[i + 1] = "B"
            count += 1
        elif i - 1 >= 0 and s[i - 1] == ".":
            s[i - 1] = "B"
            count += 1
        else:
            return -1
    return count

print(minimum_buckets(".H.H."))    # 1
```

---

## DP：切段（Partition DP）

**什麼時候用**：把陣列切成好幾段**連續**的子陣列，每一段有個花費，求總花費最小（或最大）。

**題目**：3500

**套路**：`dp[j]` = 前 j 個元素（`nums[0..j-1]`）切完的最佳結果。枚舉「最後一段從哪裡開始」`l`，最後一段就是 `nums[l..j-1]`：
`dp[j] = min(dp[l] + 這一段的花費)`，`l` 從 0 到 j-1。一段的花費用前綴和 O(1) 算，整體 O(n²)，n ≤ 1000～3000 都可以。

**花費跟「第幾段」有關時**（3500 的 `k * i`）：不要多開一維記「已經切了幾段」（會變 O(n³)）。把 `i * (第 i 段的 cost 和)` 加總拆開：
`1*C1 + 2*C2 + 3*C3 = (C1 + C2 + C3) + (C2 + C3) + (C3)`
也就是**每一段的開頭 l 都付一次「從 l 到最後」的 cost 總和**，這樣每段的花費只跟自己的 l、r 有關。

```python
# 例：3500，第 i 段 nums[l..r] 的花費 = (nums[0]+...+nums[r] + k*i) * (cost[l]+...+cost[r])
def minimum_cost(nums, cost, k):
    n = len(nums)
    preN = [0] * (n + 1)
    preC = [0] * (n + 1)
    for i in range(n):
        preN[i + 1] = preN[i] + nums[i]
        preC[i + 1] = preC[i] + cost[i]
    dp = [float("inf")] * (n + 1)
    dp[0] = 0                                  # 什麼都還沒切，花費 0
    for j in range(1, n + 1):
        for l in range(j):                     # 最後一段是 nums[l..j-1]
            seg = preN[j] * (preC[j] - preC[l]) + k * (preC[n] - preC[l])
            dp[j] = min(dp[j], dp[l] + seg)
    return dp[n]

print(minimum_cost([3, 1, 4], [4, 6, 6], 1))    # 110
```

---

## 二分搜答案

**什麼時候用**：答案有單調性，例如「速度 k 吃得完，那更快一定也吃得完」。這時可以不用一個一個試，每次砍掉一半範圍。

**題目**：875、1201

```python
def binary_search_answer(lo, hi, ok):
    # 找 [lo, hi] 中最小的 x 使 ok(x) 為 True（前提：ok(hi) 一定是 True）
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid          # mid 可以，答案在 [lo, mid]
        else:
            lo = mid + 1      # mid 不行，答案在 [mid+1, hi]；一定要 +1，不然會卡住
    return lo

# 例：875 Koko，最小的速度使得 h 小時內吃得完
piles, h = [3, 6, 7, 11], 8
hours = lambda k: sum((p + k - 1) // k for p in piles)
print(binary_search_answer(1, max(piles), lambda k: hours(k) <= h))   # 4
```

**檢查清單**
- 下界要合法（875 的速度最小是 1，從 0 開始會除以 0）。
- `lo = mid + 1` 的 `+1` 不能漏，否則 `lo`、`hi` 相鄰時會無限迴圈（1201 的 TLE 就是這個）。
- 結束條件是 `lo == hi`，不是 `lo == hi + 1`。

---

## Stack

**什麼時候用**：只關心「最近的那一個」，而且「刪掉最近的之後，前一個變成最近的」。例如消除相鄰的字元、括號配對。

**題目**：3561

```python
stack = []
stack.append(1)    # push
stack.append(2)
stack[-1]          # top：看最上面（空的時候會報錯，先檢查 if stack:）
stack.pop()        # pop：拿走最上面

# 例：3561，刪掉字母表上相鄰的兩個字元
def resulting_string(s):
    stack = []                       # stack[-1] = 左邊最近、還活著的字元
    for c in s:
        if stack and abs(ord(c) - ord(stack[-1])) in (1, 25):
            stack.pop()              # 跟左邊鄰居一起刪掉
        else:
            stack.append(c)
    return "".join(stack)

print(resulting_string("aabab"))     # "a"
```

---

## DSU（Union-Find）

**什麼時候用**：把東西分組、合併組，問「兩個東西是不是同一組」。

**題目**：1202、2076

```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))     # 一開始每個人自己一組，自己就是根

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # 路徑壓縮：順便讓 x 跳到祖父
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[ra] = rb

# 列出每一組有誰（1202）
dsu = DSU(5)
dsu.union(0, 3)
dsu.union(1, 2)
groups = {}
for i in range(5):
    groups.setdefault(dsu.find(i), []).append(i)
print(list(groups.values()))     # [[0, 3], [1, 2], [4]]
```

**合併後想反悔（2076）**：路徑壓縮會改到很多格，只改回一格是不夠的。合併前先備份整個 `parent`，要反悔時換回去：

```python
dsu = DSU(3)
backup = dsu.parent[:]          # 一定要 [:]，不然只是同一個 list 換個名字
dsu.union(0, 1)
dsu.parent = backup             # 換回合併前的樣子
print(dsu.find(0) == dsu.find(1))   # False
```

---

## 建圖

**鄰接串列**：`graph[u]` 存 u 指向的節點。

```python
# 節點是 0 ~ n-1
n = 4
edges = [(0, 1), (0, 2), (2, 3)]     # (u, v) 代表 u → v
graph = [[] for _ in range(n)]
indeg = [0] * n                      # in-degree：幾條邊指進來
for u, v in edges:
    graph[u].append(v)
    indeg[v] += 1
    # 無向圖的話再加一行 graph[v].append(u)

# 節點值很大（例如到 1e9）或不是數字：改用 dict
from collections import defaultdict
graph2 = defaultdict(list)
for u, v in [(10**9, 5), (5, 7)]:
    graph2[u].append(v)
```

**方向**：題目說「j 要在 i 前面」，邊就是 `j → i`。

---

## DFS

**什麼時候用**：走遍圖上所有能到的點、找連通塊，或是「一路走到底，卡住再退回上一個點」。

**遞迴版**：最好寫，但 Python 預設約 1000 層就會 `RecursionError`。

```python
graph = [[1, 2], [3], [3], []]       # 0→1, 0→2, 1→3, 2→3
visited = [False] * 4
order = []

def dfs(u):
    visited[u] = True
    order.append(u)
    for v in graph[u]:
        if not visited[v]:
            dfs(v)

dfs(0)
print(order)     # [0, 1, 3, 2]
```

**stack 版**：用 stack 手動模擬遞迴，深度再大也不會爆。

```python
graph = [[1, 2], [3], [3], []]
visited = [False] * 4
order = []
stack = [0]
while stack:
    u = stack.pop()
    if visited[u]:
        continue                     # 同一個點可能被 push 很多次，第一次拿出來才處理
    visited[u] = True
    order.append(u)
    for v in reversed(graph[u]):     # 反著 push，拿出來的順序才會跟遞迴版一樣
        if not visited[v]:
            stack.append(v)
print(order)     # [0, 1, 3, 2]
```

---

## 拓撲排序（Kahn）

**什麼時候用**：有一堆「A 要在 B 前面」的規則，要排出一個合法順序，或是判斷有沒有環（有環就排不出來）。

**題目**：1203

**想法**
1. 讀規則建圖，算每個點的 in-degree（前面還有幾個人要先排）。
2. in-degree 是 0 的點沒人卡住，全部丟進佇列。
3. 從佇列拿一個點排進答案，把它指向的點 in-degree 減 1；減到 0 的丟進佇列。
4. 最後排出來的數量少於點數，代表有環。

```python
from collections import deque

def topo_sort(nodes, graph, indeg):
    # 有環回傳 None；注意 indeg 會被改掉，之後還要用就先傳 indeg[:]
    q = deque(x for x in nodes if indeg[x] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    if len(order) < len(nodes):
        return None
    return order

graph = [[1, 2], [3], [3], [4], []]   # 0→1, 0→2, 1→3, 2→3, 3→4
indeg = [0, 1, 1, 2, 1]
print(topo_sort(range(5), graph, indeg))   # [0, 1, 2, 3, 4]
```

**1203 的變化**：分成兩層，先排「組」，再排「每組裡面的物品」。`nodes` 參數讓你可以只排某個子集合。

---

## 一筆畫（Eulerian path，Hierholzer）

**什麼時候用**：每條邊都要剛好走一次（一筆畫）。

**題目**：2097

**想法**
- 起點：out-degree = in-degree + 1 的點。沒有的話（繞一圈回到原點），隨便挑一個有邊的點。
- 終點不用找：DFS 走到卡住的第一個點就是終點。
- 一路走、走過的邊刪掉；卡住時把這個點記進 path，退回上一個點繼續走。沒走到的邊會自己變成「插進去的圈」。
- path 是從終點往回記的，最後要反轉。

```python
from collections import defaultdict

def euler_path(edges):
    graph = defaultdict(list)
    out_deg = defaultdict(int)
    in_deg = defaultdict(int)
    for a, b in edges:
        graph[a].append(b)
        out_deg[a] += 1
        in_deg[b] += 1

    start = edges[0][0]
    for node in out_deg:
        if out_deg[node] - in_deg[node] == 1:
            start = node
            break

    stack = [start]                  # stack 最上面 = 目前所在的點
    path = []
    while stack:
        u = stack[-1]
        if graph[u]:
            stack.append(graph[u].pop())   # 還有出邊：走過去，pop 掉 = 刪掉這條邊
        else:
            path.append(stack.pop())       # 卡住了：記下來，退回上一個點
    path.reverse()
    return path                      # 節點順序；要邊的話，相鄰兩個組成一對

print(euler_path([[1, 2], [1, 3], [2, 1]]))   # [1, 2, 1, 3]
```
