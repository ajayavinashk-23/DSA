class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        def check(nums):
            prev1 = 0
            prev2 = 0
            for num in nums:
                curr = max(prev1,num+prev2)
                prev2 = prev1
                prev1 = curr
            return prev1
        if n==1:
            return nums[0]
        return max(check(nums[:-1]),check(nums[1:]))


        