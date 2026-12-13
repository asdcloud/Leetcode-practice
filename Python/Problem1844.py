class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)                       # 字串不能改，先轉成 list
        for i in range(1, len(chars), 2):     # 只看奇數 index（數字的位置）
            # shift(c, x)：c 往後數 x 個字母 → 字元轉數字、加上 x、再轉回字元
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
        return "".join(chars)
