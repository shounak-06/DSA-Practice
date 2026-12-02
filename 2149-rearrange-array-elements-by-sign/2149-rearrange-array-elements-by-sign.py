class Solution(object):
    def rearrangeArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        pos=[]
        neg=[]
        for num in nums:
            if num>0:
                pos.append(num)
            else:
                neg.append(num)
        for i in range(0,len(nums)/2):
            nums[(2*i)]=pos[i]
            nums[(2*i)+1]=neg[i]
        return nums