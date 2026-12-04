class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        ans = -1
        s_list = list(s)
        for i in range(len(s_list)):
            if(s_list[i] == s_list[len(s_list)-i-1]):
                return i
        return ans
