class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        maxCount = 0

        for num in numSet:
            if num - 1 not in numSet:
                current = num
                min = 1
                while current + 1 in numSet:
                    current += 1
                    min += 1
                maxCount = max(maxCount, min)
            
        return maxCount