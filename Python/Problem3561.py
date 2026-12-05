class Solution:
    def resultingString(self, s: str) -> str:
        stack = []                      # 目前還活著的字元，stack[-1] 就是「左邊最近的鄰居」
        for c in s:
            if stack:
                diff = abs(ord(c) - ord(stack[-1]))
                if diff == 1 or diff == 25:     # 字母表相鄰（a 和 z 也算）
                    stack.pop()                 # 跟左邊鄰居一起刪掉，c 也不放進去
                    continue
            stack.append(c)             # 沒得刪，c 變成下一個字元的左邊鄰居
        return "".join(stack)
