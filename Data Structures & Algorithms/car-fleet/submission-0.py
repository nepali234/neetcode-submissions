class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        road = sorted(zip(position, speed), reverse=True)

        count = 1
        curr_time = (target - road[0][0])/road[0][1]


        for p, s in road:
            time = (target - p)/s

            if time > curr_time:
                count += 1
                curr_time = time
        return count
