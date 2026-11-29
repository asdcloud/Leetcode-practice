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

class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        ans = [True]*len(requests)
        count = 0
        friend_set = DSU(n)
        for request in (requests):
            backup = friend_set.parent[:]                  # 合併前先備份整個 parent
            friend_set.union(request[0], request[1])       # 先試著合併
            for restricton in (restrictions):
                if(friend_set.find(restricton[0]) == friend_set.find(restricton[1])):
                    ans[count] = False
                    break                                  # 找到一條違反就夠了
            if ans[count] == False:
                friend_set.parent = backup                 # 違反了，整個換回合併前的樣子
            count = count + 1
        return ans