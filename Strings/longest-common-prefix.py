class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        word = strs[0]
        common = ""
        for i in range(len(word)):
            for j in strs:
                if i >= len(j) or word[i] != j[i]:
                    return common
            common += word[i]
        return common

# Time Complexity: O(n²)
# Space Complexity: O(n)
# Tags: string
