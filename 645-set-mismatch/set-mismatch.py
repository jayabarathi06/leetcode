class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        res=[]
        for n in nums:
            index=abs(n)-1
            if nums[index]<0:
                res.append(abs(n))
            else:
                nums[index]=-nums[index]
        for i in range(len(nums)):
            if (nums[i]>0):
                res.append(i+1)   
        return res