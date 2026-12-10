class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        d = {}

        for i in range(len(nums)):
            d[nums[i]] = i

        for x, y in operations:
            idx = d[x]

            nums[idx] = y

            d[y] = idx
            del d[x]

        return nums