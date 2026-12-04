class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = 1 
        postfix = 1
        result = [0]*len(nums)

        for i in range(len(nums)):
            result[i] = prefix
            prefix *= nums[i]
        print(result)

        for i in range(len(nums)-1,-1,-1):
            result[i] *= postfix
            postfix *= nums[i]
        print(result)
        return result

# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Optimal solution implementing algorithms technique.
# Tags: array, optimized
