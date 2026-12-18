class Solution:
    def trap(self, height: list[int]) -> int:
        stack = []
        water = 0
        for i in range(len(height)):
            while stack and height[i] > height[stack[-1]]:
                cur = height[stack.pop()]
                if not stack:
                    break
                width = i - stack[-1] - 1
                h = min(height[i], height[stack[-1]]) - cur
                water += width * h
            stack.append(i)
        return water
