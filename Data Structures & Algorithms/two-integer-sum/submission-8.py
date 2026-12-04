class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        x = 0
        for i in range(len(nums)):
            if target-nums[i] in h.keys():
                return [h[target-nums[i]],i]
            else:
                h[nums[i]]=x
            x = x+1        
        