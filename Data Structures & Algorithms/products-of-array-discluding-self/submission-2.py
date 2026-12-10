class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix = [1]*len(nums)
        postfix = [1]*len(nums)
        output = []

        temp = 1
        for i in range(len(nums)):
            
            if i == 0:
                prefix[0]=1
            else:
                temp = temp*nums[i-1]
                prefix[i]=temp

        #print(prefix)
        temp = 1
        for i in range(len(nums)-1,-1,-1):
            if i == len(nums)-1:
                postfix[i]=1
            else:
                temp = temp*nums[i+1]
                postfix[i]=temp
        #print(postfix)
        for i in range(len(nums)):
            output.append(prefix[i]*postfix[i])

        return output
