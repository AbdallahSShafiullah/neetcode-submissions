class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Quick check to have a quicker exit
        if len(s)!= len(t):
            return False
        
       
        if collections.Counter(s)!=collections.Counter(t):
                return False
        
        return True

        

        

        
        

        