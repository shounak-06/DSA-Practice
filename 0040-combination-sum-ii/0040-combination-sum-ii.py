class Solution(object):
    def backtrack(self,candidates,index,target,subset,result):
       # n=len(nums)
        if target==0:
            result.append(subset[:])
            return
        '''if total<0:
            return
        if index>=len(candidates):
            return'''
        for i in range(index,len(candidates)):
            if i>index and candidates[i]==candidates[i-1]:
                continue
            if candidates[i]>target:
                break
            subset.append(candidates[i])
            sum=target-candidates[i]
            self.backtrack(candidates,i+1,sum,subset,result)
            subset.pop()
    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        candidates.sort()
        result=[]
        index=0
        #total=target
        subset=[]
        self.backtrack(candidates,index,target,subset,result)
        return result