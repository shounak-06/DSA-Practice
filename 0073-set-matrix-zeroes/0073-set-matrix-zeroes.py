class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        r=len(matrix)
        c=len(matrix[0])
        rowmatrix=[0 for _ in range(r)]
        colmatrix=[0 for _ in range(c)]
        for i in range(0,r):
            for j in range(0,c):
                if matrix[i][j]==0:
                    rowmatrix[i]=-1
                    colmatrix[j]=-1
        for i in range(0,r):
            for j in range(0,c):
                if rowmatrix[i]==-1 or colmatrix[j]==-1:
                    matrix[i][j]=0