class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        res=set()
        rest=[]
       #Timelimit exceed res=[]
        for num in nums:
            if num in res:
                rest.append(num)
            #res.append(num)
            res.add(num)
        return rest
        '''res=[]
        for n in nums:
            index=abs(n)-1
            if nums[index]<0:
                res.append(abs(n))
            else:
                nums[index]=-nums[index]
        return res'''