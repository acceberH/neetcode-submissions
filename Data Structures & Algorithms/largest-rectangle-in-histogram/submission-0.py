class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        heights.append(0)
        n = len(heights)
        for i in range(n):
            while stack and heights[stack[-1]]>heights[i]:
                idx = stack.pop()
                height = heights[idx]
                
                if not stack:
                    width = i
                else:
                    width = i-stack[-1]-1
                area = width*height
                max_area = max(max_area,area)
            stack.append(i)
        return max_area
