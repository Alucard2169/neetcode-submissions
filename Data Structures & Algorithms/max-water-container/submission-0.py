class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxHold = 0
        left = 0
        right = len(heights) - 1

        while left < right:
            currHeight = min(heights[left], heights[right])
            currWidth = right - left

            currHold = currHeight * currWidth

            maxHold = max(maxHold, currHold)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return maxHold