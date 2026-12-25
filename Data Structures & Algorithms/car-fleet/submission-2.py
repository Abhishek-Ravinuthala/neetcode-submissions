class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        positions = sorted(zip(position, speed), reverse=True)
        fleet = 0
        stack = []
        for i in range(len(positions)):
            if i==0: 
                stack.append((target-positions[i][0])/positions[i][1])
                continue

            while stack and (target-positions[i][0])/positions[i][1] > stack[-1]:
                stack.append((target-positions[i][0])/positions[i][1])
        return len(stack)
