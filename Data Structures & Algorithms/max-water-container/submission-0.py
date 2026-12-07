class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        max_area = 0
        left = 0
        right = n-1
        while left<right:
            area = (right-left)*min(heights[left],heights[right])
            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1
            if area>max_area:
                max_area = area
            
        return max_area