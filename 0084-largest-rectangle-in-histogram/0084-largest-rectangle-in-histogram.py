class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        max_area=0
        n=len(heights)
        stack=[]
        for i in range(n+1):
            if i==n:
                cur=0
            else:
                cur=heights[i]
            while stack and cur<heights[stack[-1]]:
                index=stack.pop()
                height=heights[index]
                if not stack:
                    width=i
                else:
                    width=i-stack[-1]-1
                area=height*width
                max_area=max(max_area,area)
            if i<n:
                stack.append(i)
        return max_area