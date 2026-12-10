class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        values = {}
        for i in range(len(nums)):
            val = target - nums[i]
            if val in values:
                return [values[val], i]
            values[nums[i]] = i 
        return [0,0]

# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Two Pointers technique traversing from boundaries inward to find matching conditions in linear time.
# Tags: two-pointer, optimized

# --------------------------------------------------------------------------------
# Next Solution Version
# --------------------------------------------------------------------------------

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        values = {}
        for i in range(len(nums)):
            val = target - nums[i]
            if val in values:
                return [values[val], i]
            values[nums[i]] = i 
        return [0,0]