class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)

        # 1. left[i]：以 i「結尾」的等差子陣列最長多長
        #    兩個數一定是等差，所以至少是 2；跟前一段的差一樣就能接上去
        left = [1] * n
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # 2. right[i]：以 i「開頭」的等差子陣列最長多長（從右邊往回算）
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if i <= n - 3 and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        # 3. 每個位置都試試看「換掉 nums[i]」
        ans = max(left)                                   # 一個都不換
        for i in range(n):
            if i > 0:                                     # 接在左邊那段的尾巴（照左邊的公差補一個）
                ans = max(ans, left[i - 1] + 1)
            if i < n - 1:                                 # 接在右邊那段的開頭（照右邊的公差補一個）
                ans = max(ans, right[i + 1] + 1)
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                # 把 nums[i] 換成 nums[i-1] 和 nums[i+1] 的正中間 → 公差 d
                d = (nums[i + 1] - nums[i - 1]) // 2
                length = 3                                # nums[i-1], 新的數, nums[i+1]
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    length += left[i - 1] - 1             # 左邊那段公差也是 d，整段接上
                if i <= n - 3 and nums[i + 2] - nums[i + 1] == d:
                    length += right[i + 1] - 1            # 右邊那段公差也是 d，整段接上
                ans = max(ans, length)
        return ans
