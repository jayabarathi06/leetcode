class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        res=set()
       #Timelimit exceed res=[]
        for num in nums:
            if num in res:
                return num
            #res.append(num)
            res.add(num)