class Solution: 
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output=[]
        #compute the product of everything on the left of nums[i]
        #Compute the product of everythin on the right of nums[i]
        # multiply both sum 

        prefix=1

        for i in range(len(nums)):
            ans=prefix
            output.append(ans)
            prefix*=nums[i]
        
        postfix=1
        for j in range(len(nums)-1,-1,-1):
            output[j]=output[j]*postfix
            postfix*= nums[j]
        
        return output






            
        return output


        







            


        