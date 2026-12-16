class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) == 1 or s == s[::-1]:
            return s
        maxStr = ""
        left = 0
        right = 0
        for i in range(len(s)):
            left = i
            right = i
            while left >= 0 and right < len(s):
                if s[left] != s[right]:
                    if len(s[left + 1:right]) > len(maxStr):
                        maxStr = s[left + 1:right]
                    break
                left -= 1
                right += 1
            if len(s[left + 1:right]) > len(maxStr):
                maxStr = s[left + 1:right]
        for i in range(len(s)):
            left = i
            right = i + 1
            while left >= 0 and right < len(s):
                if s[left] != s[right]:
                    if len(s[left + 1:right]) > len(maxStr):
                        maxStr = s[left + 1:right]
                    break
                left -= 1
                right += 1
            if len(s[left + 1:right]) > len(maxStr):
                maxStr = s[left + 1:right]
        return maxStr