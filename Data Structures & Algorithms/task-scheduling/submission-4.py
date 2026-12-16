class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freqList = {}
        for i in range(len(tasks)):
            if freqList.get(tasks[i], "Not Found") == "Not Found":
                freqList[tasks[i]] = -1
                continue
            freqList[tasks[i]] -= 1
        heap = []
        for task, freq in freqList.items():
            heap.append((freq,task))
        heapq.heapify(heap)
        minCycle = 0
        coolDown = -1
        tempList = []
        i = 0
        while i < len(tasks): 
            if not heap and coolDown < n:
                #print("Idle")
                minCycle += 1
                coolDown += 1
                continue
            elif coolDown == n:
                for curEle in tempList:
                    heapq.heappush(heap, curEle)
                coolDown = -1
                tempList = []
                continue
            item = heapq.heappop(heap)
            if freqList[item[1]] + 1 < 0:
                freqList[item[1]] += 1
                tempList.append((freqList[item[1]], item[1]))
            #print(item[1])
            minCycle += 1
            coolDown += 1
            i += 1
        return minCycle


        
        