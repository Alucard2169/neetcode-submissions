class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq = {}
        l = 0
        res = 0

        for r in range(len(s)):
            if s[r] in freq:
                l = max(freq[s[r]] + 1, l)

            freq[s[r]] = r
            res = max(res, r - l + 1)
        return res
            
