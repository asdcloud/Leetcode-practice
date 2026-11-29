class Solution(object):
    def maximumSaleItems(self, items, budget):
        """
        :type items: List[List[int]]
        :type budget: int
        :rtype: int
        """
        n = len(items)

        # 1. 算每種商品最多能送幾件：d = factor 是它倍數的「其他」商品種類數
        cnt = [0] * (n + 1)              # cnt[f] = factor 剛好是 f 的商品有幾種
        for f, p in items:
            cnt[f] += 1
        multiple = [0] * (n + 1)         # multiple[f] = factor 是 f 的倍數的商品有幾種（含自己）
        for f in range(1, n + 1):
            if cnt[f]:
                for k in range(f, n + 1, f):
                    multiple[f] += cnt[k]

        # 2. 每種商品的前 d 件是「買一件拿兩件」，之後每件只拿一件
        cheapest = min(p for f, p in items)
        deals = []
        for f, p in items:
            d = multiple[f] - 1
            if d > 0 and p < 2 * cheapest:   # 比買兩件最便宜的還划算，才值得
                deals.append((p, d))
        deals.sort()

        # 3. 從最便宜的「買一送一」開始買
        total = 0
        for p, d in deals:
            take = min(d, budget // p)
            total += 2 * take
            budget -= take * p
            if take < d:                     # 錢不夠了，後面更貴的也買不起
                break

        # 4. 剩下的錢全部買最便宜的
        return total + budget // cheapest