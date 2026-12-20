class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        road = sorted(zip(position, speed), reverse=True)
        count = 0
        curr_time = 0

        for p, s in road:
            t = (target - p)/s

            if t > curr_time:
                count +=1 
                curr_time = t
        return count