class Solution:
    def maxArea(self, heights: List[int]) -> int:
    
        # initialize left and right pointers at boundaries
        left = 0
        right = len(heights) - 1

        # keep track of max area
        res = 0

        while left < right:
            # area is width times height
            area = (right - left) * min(heights[left], heights[right])
            res = max(res, area)

            # move smaller pointer
            if heights[left] < heights[right]:
                # move left pointer to right
                left += 1
            else:
                right -= 1

        return res