class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:


        ans={}

        for x in strs:
            key="".join(sorted(x))

            if key not in ans:
                ans[key]=[]
            
            ans[key].append(x)
        
       
        return list(ans.values())









        