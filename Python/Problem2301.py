from collections import defaultdict
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        maps = defaultdict(set)
        for old, new in mappings:
            maps[old].add(new)
        
        for i in range(len(s) - len(sub) + 1):
            for position in range(len(sub)):
                if (s[i+position] != sub[position] and s[i+position] not in maps[sub[position]]):
                    break
                
            else:
                return True
        return False