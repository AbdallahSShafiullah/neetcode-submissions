class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        nums=set(nums)
        longest=0

        for x in nums:
            if x-1 not in nums:
                length=1
                
                while x+1 in nums:
                    length+=1
                    x+=1
                longest=max(longest,length)
        return longest
            
            




                


            


























        




        