class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # Greedy：由左往右，遇到還沒被餵到的倉鼠，優先把桶子放「右邊」
        # 因為右邊的桶子還有機會順便餵到下一隻倉鼠（H.H 只要一個桶子）
        s = list(hamsters)              # 字串不能改，轉成 list 才能標記桶子 "B"
        n = len(s)
        count = 0
        for i in range(n):
            if s[i] != "H":
                continue
            if i - 1 >= 0 and s[i - 1] == "B":      # 左邊已經有桶子，餵到了
                continue
            if i + 1 < n and s[i + 1] == ".":       # 優先放右邊
                s[i + 1] = "B"
                count += 1
            elif i - 1 >= 0 and s[i - 1] == ".":    # 右邊不能放，只好放左邊
                s[i - 1] = "B"
                count += 1
            else:                                   # 左右都是倉鼠或邊界，餵不到
                return -1
        return count
