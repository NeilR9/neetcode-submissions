class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = nums[0]
        zeroNum = False
        zeroCount = 0
        if nums[0] == 0:
            zeroCount += 1
            product = 1
            zeroNum = True
        for curNum in nums[1:]:
            if curNum == 0:
                zeroNum = True
                zeroCount += 1
                continue
            product *= curNum
        result = []
        if zeroCount > 1:
            product = 0
        for curNum in nums:
            if zeroNum:
                if curNum != 0:
                    result.append(0)
                else:
                    result.append(product)
                continue
            result.append(product // curNum)
        return result