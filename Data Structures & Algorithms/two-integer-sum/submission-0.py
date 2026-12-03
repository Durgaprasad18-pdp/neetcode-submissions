class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h=dict()
        i = 0
        ans = []
        for x in nums:
            if target-x in h.keys():
                ans.append(h.get(target-x))
                ans.append(i)
                return ans
            else:
                h[x]=i
            i= i+1
						
        