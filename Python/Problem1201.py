import math

class Solution:
    def getUglyNumber(self, x, a, b, c) -> int:
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        x_a = x // a
        x_b = x // b
        x_c = x // c
        count = x_a + x_b + x_c
        count = count - (x // ab) - (x // bc) - (x // ac)
        count = count + (x // math.lcm(a, b, c))
        return count
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        up_bound = 2 * (10**9)
        lower_bound = 0
        x = (lower_bound + up_bound) // 2
        while(n != self.getUglyNumber(x, a, b, c)):
            if self.getUglyNumber(x, a, b, c) < n:
                lower_bound = x + 1
            if self.getUglyNumber(x, a, b, c) > n:
                up_bound = x
            x = (lower_bound + up_bound) // 2
        while ((x % a != 0) and (x % b != 0) and (x % c != 0)):
            x = x - 1
        return x