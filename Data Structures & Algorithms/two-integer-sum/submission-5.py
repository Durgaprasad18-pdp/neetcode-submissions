class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        x = 0
        for i in range(len(nums)):
            one = nums[i]
            more = target-one
            if more in h.keys():
                return [h[more],i]
            else:
                h[one]=x
            x = x+1        
        