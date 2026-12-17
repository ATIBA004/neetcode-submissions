class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        maxArea = 0
        while l < r:
            area = (r - l) * min(heights[l], heights[r])

            if min( heights[l], heights[r] ) == heights[l] and l < r:
                l += 1
            else:
                r -= 1

            if area > maxArea:
                maxArea = area

            

        return maxArea