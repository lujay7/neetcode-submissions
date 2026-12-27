class MinStack:

    def __init__(self):
        self.data = []
        self.minData = []

    def push(self, val: int) -> None:
        self.data.append(val)
        val = min(val, self.minData[-1] if self.minData else val)
        self.minData.append(val)

    def pop(self) -> None:
        self.data.pop()
        self.minData.pop()
        
    def top(self) -> int:
        return self.data[-1]

    def getMin(self) -> int:
        return self.minData[-1]
        
