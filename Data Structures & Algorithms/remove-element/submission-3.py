class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for i in range(len(nums)):
            if(nums[i-k] == val):
                nums[i-k], nums[len(nums)-k-1] = nums[len(nums)-k-1], nums[i-k]
                k += 1
        
        return len(nums)-k

        
        