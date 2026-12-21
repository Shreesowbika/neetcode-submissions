class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        front=[0]
        back=[0]
        for i in range(len(nums)):
            front.append(nums[i]+front[-1])
            back.append(nums[len(nums)-i-1]+back[-1])
        for i in range(len(nums)):
            if front[i]==back[len(nums)-1-i]:
                return i

        return -1