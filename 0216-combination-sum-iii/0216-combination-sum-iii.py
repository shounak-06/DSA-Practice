class Solution(object):
    def solve(self,last,total,subset,result,n,k):
        if total==n and len(subset)==k:
            result.append(subset[:])
            return
        if total>n or len(subset)>k:
            return
        for i in range(last,10):
            sum=total+i
            subset.append(i)
            self.solve(i+1,sum,subset,result,n,k)
            subset.pop()
    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        result=[]
        subset=[]
        self.solve(1,0,subset,result,n,k)
        return result