class MinStack:

    def __init__(self):
        self.stack=[]
        self.min_stack = []

    def push(self, value: int) -> None:
        if not self.stack:
            self.min_stack.append(value)
            self.stack.append(value)
        else:
            if value <= self.min_stack[-1]:
                self.min_stack.append(value)
            self.stack.append(value)



    def pop(self) -> None:
        if self.stack[-1]==self.min_stack[-1]:
            self.stack.pop()
            self.min_stack.pop()
        else:
            self.stack.pop()

    def top(self) -> int:
        n=len(self.stack)
        return self.stack[n-1]

    def getMin(self) -> int:
        if self.min_stack:
            return self.min_stack[-1]
        else:
            return self.stack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()