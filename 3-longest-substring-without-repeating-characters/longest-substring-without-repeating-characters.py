class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = ""
        longest = 0
        for i in s:
            if i in a:
                a = a[a.index(i) + 1:]
            a += i
            longest = max(longest, len(a))
        return longest