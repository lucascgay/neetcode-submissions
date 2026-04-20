class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}
        
        for index, num in enumerate(nums):
            if (target - num) in seen:
                indextwo = seen[target - num]
                return [min(index, indextwo), max(index, indextwo)]
            if num not in seen:
                seen[num] = index
            
            