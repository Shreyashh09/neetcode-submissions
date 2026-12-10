class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        output = [1]*len(nums)
        

        temp = 1
        for i in range(1,len(nums)):
        
            temp = temp*nums[i-1]
            output[i]=temp

        #print(prefix)
        temp = 1
        for i in range(len(nums)-2,-1,-1):
            
            temp = temp*nums[i+1]
            #print(temp)
            output[i]=temp*output[i]
        return output