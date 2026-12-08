class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        res=[]
        for n in nums:
            index=abs(n)-1
            if nums[index]<0:
                res.append(abs(n))
            else:
                nums[index]=-nums[index]
        return res