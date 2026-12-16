class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        nums.sort()
        # for i in range(1,len(nums),2):
        #     stack[i-1],stack[i]=stack[i],stack[i-1]
        # return stack
        i=0
        while i<len(nums):
            nums[i],nums[i+1]=  nums[i+1],nums[i]
            i+=2
        return nums

        