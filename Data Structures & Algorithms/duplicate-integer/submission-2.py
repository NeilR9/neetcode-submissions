class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numCount = {}
        duplicate = False
        for curNum in nums:
            if numCount.get(curNum, "NA") != "NA":
                duplicate = True
                break
            numCount[curNum] = 1
        return duplicate