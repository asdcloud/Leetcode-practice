class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # 前綴和：一邊往右走一邊累加「前面的總和」，後面的總和 = 全部 - 前面
        # 這樣每個 index 都是 O(1) 算完，不用每次重新加一遍（那樣是 O(n^2)）
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        best_diff = None
        best_index = 0
        for i in range(n):
            left_sum += nums[i]
            right_sum = total - left_sum
            left_avg = left_sum // (i + 1)                      # 前 i+1 個的平均（無條件捨去）
            right_avg = right_sum // (n - i - 1) if i < n - 1 else 0   # 後面 0 個時平均算 0，避免除以 0
            diff = abs(left_avg - right_avg)
            if best_diff is None or diff < best_diff:         # 用 < 而不是 <=，同分時保留較小的 index
                best_diff = diff
                best_index = i
        return best_index
