class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [[0, temperatures[0]]]
        output = [0] * len(temperatures)
        for r in range(1, len(temperatures)):
            while stack and temperatures[r] > stack[-1][-1] :
                index, temp = stack.pop()
                output[index] = r-index
            stack.append([r, temperatures[r]])
        return output

        