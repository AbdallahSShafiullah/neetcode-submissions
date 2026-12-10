class Solution:

    def encode(self, strs: List[str]) -> str:
        ans=""

        for s in strs:
            ans+=str(len(s))+"#"+s
        return ans

    def decode(self, s: str) -> List[str]:
        ans=[]
      
        while len(s)>0:
            num= int(s[:s.index("#")])
            i=s.index("#")+1
            ans.append(s[i:num+i])
            s=s[num+i:]
            
        return ans
        




