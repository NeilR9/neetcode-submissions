class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = 0
        carPlace = []
        for i in range(len(position)):
            carPlace.append((position[i], speed[i]))
        carPlace.sort()
        #print(carPlace)
        while len(carPlace) > 0:
            #print(position)
            tempPos = []
            curCar = list(carPlace.pop(0))
            fleet += 1
            for i in range(len(carPlace)):
                curPos = carPlace[i][0]
                curSpeed = carPlace[i][1]
                if curSpeed == curCar[1] and curPos > curCar[0] or curSpeed > curCar[1] and curPos == curCar[0]:
                    tempPos.append((curPos, curSpeed))
                    continue
                totalTime = (abs(curPos - curCar[0])) / (abs(curSpeed - curCar[1]))
                pos_a = curPos + curSpeed * totalTime
                pos_b = curCar[0] + curCar[1] * totalTime
                if math.isclose(pos_a, pos_b, rel_tol=1e-9, abs_tol=1e-9):
                    if curPos + curSpeed*(totalTime) <= target:
                        curCar[0] = curPos
                        curCar[1] = curSpeed
                        tempPos = []
                    else:
                        tempPos.append((curPos, curSpeed))
                else:
                    tempPos.append((curPos, curSpeed))
                
            carPlace = tempPos
        return fleet


        
