class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        # declaring our pointers
        left, right = 0, len(heights) - 1

        # answer to return
        res = 0

        while left < right:

            # calculate area of rectangle
            # base * height
            area = (right - left) * min(heights[left], heights[right])

            # compare caclculate area with res
            res = max(res, area)

            # move our pointers
            if (heights[left] < heights[right]):
                left += 1
            else:
                right -= 1

        return res