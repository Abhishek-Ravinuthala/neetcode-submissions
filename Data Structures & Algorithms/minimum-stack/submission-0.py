class MinStack:

    def __init__(self):
        self.stack  = []
        self.minStack = []
        heapq.heapify(self.minStack)

    def push(self, val: int) -> None:
        self.stack.append(val)
        heapq.heappush(self.minStack, val)

    def pop(self) -> None:
        element = self.stack.pop()
        self.minStack.remove(element)
        heapq.heapify(self.minStack)
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[0]
        
