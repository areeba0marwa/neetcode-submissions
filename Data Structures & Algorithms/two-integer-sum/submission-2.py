class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # index= []
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i]+nums[j] == target:
        #             index.append(i)
        #             index.append(j)
        #             return sorted(index)

        d = {}
        for i in range(len(nums)):
            k = target - nums[i]
            if k in d:
                return [d[k],i]
            else:
                d[nums[i]] = i
                
        