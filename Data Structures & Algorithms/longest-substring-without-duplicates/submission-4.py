class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        charCount = {}
        maxLen = 0
        left = 0
        right = 0
        while right < len(s):
            if charCount.get(s[right], "Not Found") != "Not Found":
                maxLen = max(right - left, maxLen)
                charCount.pop(s[left], None)
                left += 1
            else:
                charCount[s[right]] = 1
                right += 1
        return max(right - left, maxLen)