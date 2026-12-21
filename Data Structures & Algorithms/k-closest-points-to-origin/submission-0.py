import math
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        result = []
        heap = []
        for curPoint in points:
            heap.append((math.sqrt((curPoint[0])**2 + (curPoint[1])**2), curPoint))
        heapq.heapify(heap)
        curIndex = 0
        while curIndex < k:
            curEle = heapq.heappop(heap)
            result.append(curEle[1])
            curIndex += 1
        return result
