class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)

        # 前綴和：preN[j] = nums[0] + ... + nums[j-1]，preC 同理
        preN = [0] * (n + 1)
        preC = [0] * (n + 1)
        for i in range(n):
            preN[i + 1] = preN[i] + nums[i]
            preC[i + 1] = preC[i] + cost[i]

        # 難點：k * i 的 i 是「第幾段」，直接做要多記一維「已經切了幾段」→ O(n^3)
        # 技巧：把 k * i * (第 i 段的 cost 和) 全部加起來，可以拆成
        #   1*C1 + 2*C2 + 3*C3 = (C1 + C2 + C3) + (C2 + C3) + (C3)
        # 也就是「每一段的開頭 l，都付一次 k * (cost[l] + ... + cost[n-1])」
        # 這樣每段要付的錢只跟它自己的 l、r 有關，不用知道它是第幾段

        # dp[j]：把前 j 個數字（nums[0..j-1]）切完的最小花費
        INF = float("inf")
        dp = [INF] * (n + 1)
        dp[0] = 0
        for j in range(1, n + 1):          # 最後一段是 nums[l..j-1]
            for l in range(j):
                seg = preN[j] * (preC[j] - preC[l]) + k * (preC[n] - preC[l])
                if dp[l] + seg < dp[j]:
                    dp[j] = dp[l] + seg
        return dp[n]
