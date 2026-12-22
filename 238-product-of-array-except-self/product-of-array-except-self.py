class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        out = [1] * n
        
        # First pass: store prefix products directly in 'out'
        prefix = 1
        for i in range(n):
            out[i] = prefix
            prefix *= nums[i]
            
        # Second pass: multiply by suffix products on the fly
        suffix = 1
        for i in range(n - 1, -1, -1):
            out[i] *= suffix
            suffix *= nums[i]
            
        return out
