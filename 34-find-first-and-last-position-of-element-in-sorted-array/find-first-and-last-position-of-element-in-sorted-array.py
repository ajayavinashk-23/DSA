class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def first(nums,target):
            left = 0
            right = len(nums)-1
            answer = -1
            while left<=right:
                mid = (left+right)//2
                if nums[mid]==target:
                    answer = mid
                    right = mid -1
                elif nums[mid]<target:
                    left = mid+1
                else:
                    right = mid -1
            return answer
        def last(nums,target):
            left = 0
            right = len(nums)-1
            answer=-1
            while left<=right:
                mid = (left+right)//2
                if nums[mid]==target:
                    answer = mid
                    left = mid+1
                elif nums[mid]<target:
                    left = mid +1
                else:
                    right = mid-1
            return answer
        return [first(nums,target),last(nums,target)]


