class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1={}
        d2={}
        for ch in s:
            d1[ch]=d1.get(ch,0)+1
        for i in t:
            d2[i]=d2.get(i,0)+1
        return d1==d2