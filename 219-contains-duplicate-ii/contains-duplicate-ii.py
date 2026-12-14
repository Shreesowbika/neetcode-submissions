class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        d={}
        for i in range(len(nums)):
            a=nums[i]
            if a in d:
                b=d.pop(a)
                if i-b<=k:
                    return True
            d[a]=i
        return False
        