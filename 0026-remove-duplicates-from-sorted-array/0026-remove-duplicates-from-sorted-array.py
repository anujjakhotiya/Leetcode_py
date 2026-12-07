class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        idx=0
        x=nums[0]
        for i in range(1,len(nums)):
            if (x!=nums[i]):
                idx+=1
                nums[idx]=nums[i]
                x=nums[i]
        return idx+1

