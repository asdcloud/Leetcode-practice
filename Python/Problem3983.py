class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # 1. 從左邊貪心配：pre[i] = s 的前 i 個字元配完之後，t 下一個可以用的位置
        #    配不完就記成 m + 1（代表不可能）
        pre = [0] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            pre[i + 1] = j + 1 if j < m else m + 1
            j += 1

        # 2. 從右邊貪心配：suf[i] = s[i:] 從 t 的右邊配完時，用到的最左邊位置
        #    配不完就記成 -1（代表不可能）；suf[n] = m 代表「什麼都還沒用」
        suf = [0] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            suf[i] = j if j >= 0 else -1
            j -= 1

        # 3. 不用換就已經是子序列
        if pre[n] <= m:
            return True

        # 4. 試著換掉每一個 s[i]：
        #    s[:i] 用掉 t 的 0 ~ pre[i]-1，s[i+1:] 用掉 t 的 suf[i+1] ~ 結尾
        #    中間 pre[i] ~ suf[i+1]-1 至少要留一個位置給換掉的 s[i]
        for i in range(n):
            if pre[i] < suf[i + 1]:
                return True
        return False
