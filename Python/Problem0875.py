class Solution:
    def eatCount(self, piles: list[int], h: int, eatspeed: int):
        count = 0
        for i in piles:
            count = count + (i // eatspeed)
            if (i % eatspeed > 0):
                count = count + 1
        if h >= count:
            return True
        else:
            return False

    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        True_bound = 10**9
        False_bound = 1
        eatspeed = (True_bound + False_bound) // 2
        flag = 1
        buffer = None
        while(flag):
            n = self.eatCount(piles, h, eatspeed)
            if n:
                True_bound = eatspeed
            else:
                False_bound = eatspeed + 1
            eatspeed = (True_bound + False_bound) // 2
            if True_bound == False_bound:
                flag = 0
            buffer = n
        return eatspeed

