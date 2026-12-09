class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d={}
        for n in nums:
            d[n]=d.get(n,0)+1
        for i in d:
            if(d[i]>len(nums)//2):
                return i