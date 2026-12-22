class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numDict = {num: i for i, num in enumerate(nums)}

        for i in range(len(nums)):
            if(target-nums[i] in numDict):
                if(numDict.get(target-nums[i]) == i): continue
                one = min(i, numDict.get(target-nums[i]))
                two = max(i, numDict.get(target-nums[i]))
                return [one, two]            