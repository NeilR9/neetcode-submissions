import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        target = len(nums) - k
        i = 0
        while i < target:
            heapq.heappop(nums)
            i += 1
        return nums[0]