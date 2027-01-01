class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x

        while True:
            middle = (left + right) // 2
            if middle * middle <= x and (middle + 1) * (middle + 1) > x:
                return middle
            elif middle * middle < x and (middle + 1) * (middle + 1) <= x:
                left = middle + 1
            else:
                right = middle - 1