class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        arr = list(s)
        for char in arr:
            if char in ("(", "{", "["):
                stack.append(char)
            elif not stack:
                return False
            elif char == ")" and stack[-1] == "(":
                stack.pop()
            elif char == "}" and stack[-1] == "{":
                stack.pop()
            elif char == "]" and stack[-1] == "[":
                stack.pop()
            else:
                return False
        if stack:
            return False
        return True
