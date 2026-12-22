class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        a=1
        front=[1]
        back=[1]
        out=[]
        for i in range(1,len(nums)):
            front.append(a*nums[i-1])
            a=a*nums[i-1]
        a=1
        for i in range(len(nums)-2,-1,-1):
            back.append(a*nums[i+1])
            a=a*nums[i+1]
        back.reverse()
        for i in range(len(nums)):
            out.append(front[i]*back[i])
        return out