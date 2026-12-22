class MinStack:

    def __init__(self):
        self.stack = []
        self.minv = []

    def push(self, val: int) -> None:
        if not self.minv or val <= self.minv[-1]: 
            self.minv.append(val)
        self.stack.append(val) 

    def pop(self) -> None:
        if(self.minv[-1] == self.stack.pop()):
            self.minv.pop()
         

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minv[-1]
