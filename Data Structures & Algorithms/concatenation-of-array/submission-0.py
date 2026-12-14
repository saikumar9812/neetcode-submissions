class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        ans=[0]*2*len(nums)
        for i in range(len(ans)):
            ans[i]=nums[i%len(nums)]
        return ans