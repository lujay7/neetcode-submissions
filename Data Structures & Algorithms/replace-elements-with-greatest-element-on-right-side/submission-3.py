class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        minimum = -1
        tracker = 0
        for i in range(len(arr)-1, -1, -1):
            tracker = arr[i]
            arr[i] = minimum
            minimum = max(minimum, tracker)

        return arr



