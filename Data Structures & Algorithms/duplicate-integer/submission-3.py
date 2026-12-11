class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hasSeen=set()
        
        for x in nums:
            if x in hasSeen:
                return True
            else:
                hasSeen.add(x)
        return False
