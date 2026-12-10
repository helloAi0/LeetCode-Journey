class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        position = {}
        for i, num in enumerate(nums):
            position[num] = i
        for old, new in operations:
            index = position[old]
            nums[index] = new
            del position[old]
            position[new] = index
        return nums