class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        road = sorted(zip(position, speed), reverse=True)

        count = 0
        curr_time = 0


        for p, s in road:
            time = (target - p)/s

            if time > curr_time:
                count += 1
                curr_time = time
        return count
