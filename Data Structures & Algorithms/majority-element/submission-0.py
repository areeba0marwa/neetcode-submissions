import collections
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        ctr = Counter(nums)
        maj_element = max(ctr, key=ctr.get)
        return maj_element