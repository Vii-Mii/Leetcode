class Solution:
    def isPalindrome(self, s: str) -> bool:
        value = []
        for i in s:
            if i.isalnum():
                value.append(i.lower())

        val = value[:]
        left = 0
        right = len(value)-1
        while left <= right:
            if value[left] != value[right]:
                return False
            value[left],value[right] = value[right], value[left]
            left += 1
            right -= 1
        
        return val == value

# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Two Pointers technique traversing from boundaries inward to find matching conditions in linear time.
# Tags: two-pointer, binary-search, optimized
