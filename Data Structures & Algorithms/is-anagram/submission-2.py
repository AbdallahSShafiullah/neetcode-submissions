class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        temp_s=set(s)
        for x in temp_s:
            if s.count(x)!=t.count(x):
                return False
        return True
       

        
        

        