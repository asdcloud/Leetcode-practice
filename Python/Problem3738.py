class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)

        # 1. left[i]：以 i「結尾」的非遞減序列有多長（就是你原本的 count_list）
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # 2. right[i]：以 i「開頭」的非遞減序列有多長（從右邊往回算）
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # 3. 每個位置都試試看「換掉 nums[i]」
        ans = max(left)                                   # 一個都不換
        for i in range(n):
            if i > 0:                                     # 換成 nums[i-1]：接在左邊那段的尾巴
                ans = max(ans, left[i - 1] + 1)
            if i < n - 1:                                 # 換成 nums[i+1]：接在右邊那段的開頭
                ans = max(ans, right[i + 1] + 1)
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                # 左右兩段可以接起來：換成 nums[i-1] ~ nums[i+1] 之間的值
                ans = max(ans, left[i - 1] + 1 + right[i + 1])
        return ans
