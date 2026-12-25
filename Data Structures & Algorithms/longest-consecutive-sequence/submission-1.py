class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        numSet = set(nums)
        currentNum = nums[0]
        currentCount = 0

        maxCount = currentCount


        for i in range(len(nums)):
            if nums[i] - 1 not in numSet:
                currentNum = nums[i]
                currentCount = 1

                while currentNum + 1 in numSet:
                    currentNum += 1
                    currentCount += 1
                maxCount = max(maxCount, currentCount)

        return maxCount

