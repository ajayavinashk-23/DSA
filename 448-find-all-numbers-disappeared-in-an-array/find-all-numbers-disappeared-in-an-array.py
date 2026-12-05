class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        i=0
        while i <len(nums):
            correct = nums[i]-1
            if nums[i]!=nums[correct]:
                nums[i],nums[correct]=nums[correct],nums[i]
            else:
                i+=1
        l = []
        j = list(range(1,len(nums)+1))
        

        for i in range(len(nums)):
            if nums[i]!=j[i]:
                l.append(j[i])
        return l

                   

        