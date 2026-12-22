class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s)  <= 1:
            return len(s)
        charList = {}
        for curChar in s:
            if charList.get(curChar, "Not Found") == "Not Found":
                charList[curChar] = 1
        distinctChar = list(charList.keys())
        maxLen = 0
        for curChar in distinctChar:
            left = 0
            right = 0
            curK = 0
            curLen = 0
            while right < len(s):
                if s[right] == curChar:
                    curLen += 1
                    right += 1
                elif curK < k:
                    curK += 1
                    curLen += 1
                    right += 1
                else:
                    maxLen = max(maxLen, curLen)
                    if left == right:
                        right += 1
                    if left < len(s) and s[left] != curChar and curK > 0:
                        curK -= 1
                    left += 1
                    if curLen > 0:
                        curLen -= 1
            maxLen = max(maxLen, curLen)
        return maxLen


                
            

