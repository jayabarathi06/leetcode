class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        n=len(mat)
        sum=0
        for i in range(n):
            for j in range(n):
                if i==j or i+j==(n-1):
                    sum=sum+(mat[i][j])
        return sum
