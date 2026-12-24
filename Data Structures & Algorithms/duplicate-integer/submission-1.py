import collections 
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) == len(set(nums)):
            return False 
        return True 
        # count = Counter(nums)
        # for k in count.keys():
        #     if count[k]>1:
        #         return True
        # return False