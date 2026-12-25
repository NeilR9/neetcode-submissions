class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #numCount = {}
        numCount = set()
        duplicate = False
        for curNum in nums:
            #if numCount.get(curNum, "NA") != "NA":
            if curNum in numCount:
                duplicate = True
                break
            numCount.add(curNum)
        return duplicate