class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        result = []

        for before_left in range(len(nums)-2):
            
            if before_left > 0 and nums[before_left] == nums[before_left-1]:
                continue

            for left in range(before_left+1, len(nums)-1):

                if left > before_left+1 and nums[left] == nums[left-1]:
                    continue

                right = left + 1
                after_right = len(nums)-1

                while right < after_right:
                    val = nums[before_left] + nums[left] + nums[right] + nums[after_right]
                    if val == target:
                        result.append([nums[before_left], nums[left], nums[right], nums[after_right]])
                        right += 1
                        after_right -= 1
                        
                        while right < after_right and nums[right] == nums[right-1]:
                            right += 1
                        while right < after_right and nums[after_right] == nums[after_right+1]:
                            after_right -= 1

                    elif val > target:
                        after_right -= 1
                    else:
                        right += 1
        return result

# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Two Pointers technique traversing from boundaries inward to find matching conditions in linear time.
# Tags: two-pointer, optimized
