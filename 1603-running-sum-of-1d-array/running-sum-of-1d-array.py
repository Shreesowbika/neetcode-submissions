class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        a=[nums[0]]
        for i in range(1,len(nums)):
            a.append(nums[i]+a[-1])
        return a