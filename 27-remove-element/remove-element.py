class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        l=0
        r=0
        c=0
        while r<len(nums):
            if nums[r]==val:
                r+=1
            else:
                nums[l]=nums[r]
                l+=1
                r+=1
                c+=1
        return c