class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        d={}
        for index,ele in enumerate(nums):
            d[ele]=index
        for old,new in operations:
            nums[d[old]] = new
            d[new]=d[old]
        return nums