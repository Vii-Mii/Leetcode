class Solution:
    def maxArea(self, height: list[int]) -> int:
        most_water = 0

        left = 0
        right = len(height)-1

        while left < right:
            water = min(height[left], height[right]) * (right-left)
            most_water = max(most_water, water)
            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1
        return most_water

# --------------------------------------------------------------------------------
# Next Solution Version
# --------------------------------------------------------------------------------

class Solution:
    def maxArea(self, height: list[int]) -> int:
        most_water = 0

        left = 0
        right = len(height)-1

        while left < right:
            water = min(height[left], height[right]) * (right-left)
            most_water = max(most_water, water)
            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1
        return most_water