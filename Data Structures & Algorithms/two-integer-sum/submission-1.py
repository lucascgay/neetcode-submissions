class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}
        
        for index, num in enumerate(nums):
            numtwo = target - num
            if numtwo in seen:
                indextwo = seen[numtwo]
                return [min(index, indextwo), max(index, indextwo)]
            if num not in seen:
                seen[num] = index
            
            