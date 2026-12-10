from collections import defaultdict
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        maps = defaultdict(list)
        for old, new in operations:
            if old in maps:
                for item in maps[old]:
                    maps[new].append(item)
                del maps[old]
            else:
                maps[new].append(old)
        reverse_maps = defaultdict()
        for key, val in maps.items():
            for num in val:
                reverse_maps[num] = key
        for i in range(len(nums)):
            if nums[i] in reverse_maps:
                nums[i] = reverse_maps[nums[i]]
        return nums