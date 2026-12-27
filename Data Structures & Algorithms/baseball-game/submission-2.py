class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for operation in operations:
            if operation == "+":
                stack.append(int(stack[-1]) + int(stack[-2]))
            elif operation == "C":
                stack.pop()
            elif operation == "D":
                stack.append(int(stack[-1]) * 2)
            else:
                stack.append(int(operation))
        sum = 0
        for score in stack:
            sum += score
        return sum