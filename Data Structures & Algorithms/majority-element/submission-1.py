class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        numsDict = {}
        for num in nums:
            numsDict[num] = numsDict.get(num, 0) + 1
        return max(numsDict, key = numsDict.get)