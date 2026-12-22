class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numDict = {num: i for i, num in enumerate(nums)}

        for i in range(len(nums)):
            num = target-nums[i]
            if(num in numDict):
                index = numDict.get(num)
                if(index == i): continue
                return [min(i, index), max(i, index)]            