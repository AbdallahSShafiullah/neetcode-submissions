class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts=Counter(nums)

        ans=[]

        for i in range(k):

            key,val= max(counts.items(), key=lambda item: item[1])
            ans.append(key)
            del counts[key]

        return ans
           





        