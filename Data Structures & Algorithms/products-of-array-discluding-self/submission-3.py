class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix = [1]*len(nums)
        

        temp = 1
        for i in range(len(nums)):
            
            if i == 0:
                prefix[0]=1
            else:
                temp = temp*nums[i-1]
                prefix[i]=temp

        #print(prefix)
        temp = 1
        for i in range(len(nums)-2,-1,-1):
            
            temp = temp*nums[i+1]
            #print(temp)
            prefix[i]=temp*prefix[i]
        return prefix