class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        d={}
        for ch in nums:
            d[ch]=d.get(ch,0)+1
        for i in range(len(nums)):
            if d[nums[i]]>1:
                return True
        return False
        
                
                

        
            
        