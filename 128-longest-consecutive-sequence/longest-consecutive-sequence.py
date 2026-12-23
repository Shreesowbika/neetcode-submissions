class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        nums = set(nums)
        longest = 0
        for i in nums:
            if (i - 1) not in nums:
                curr = 1
                num = i
                while (num + 1) in nums:
                    curr += 1
                    num += 1
                longest = max(longest, curr)
        return longest
