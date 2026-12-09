class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n=len(grid)
        res=[]
        for i in range(n):
            for j in range(n):
                index=abs(grid[i][j])-1
                row=index//n
                col=index%n
                if grid[row][col]<0:
                    res.append(abs(grid[i][j]))
                else:
                    grid[row][col]=-grid[row][col]
        for i in range(n):
            for j in range(n):
                if grid[i][j]>0:
                    res.append(i*n+(j+1))
        return res