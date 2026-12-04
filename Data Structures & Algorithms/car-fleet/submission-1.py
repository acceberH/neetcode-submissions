class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        prev_time = 0
        cars = sorted(zip(position, speed), reverse=True)
        
        for p,s in cars:
            time = (target-p)/s
            if time>prev_time:
                fleets+=1
                prev_time=time
        return fleets
                
