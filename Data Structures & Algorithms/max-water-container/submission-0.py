class Solution:
    def maxArea(self, height: list[int]) -> int:
        # now lets use two pointer approach i=o and j = len(heights)-1 
        # conditions to move this pointers 
        # first calculate the area, then height[i]> height[j] j-- 
        # elseif height[i]< height[j] i++ 
        # else i++ or j++??

        i, j = 0, len(height)-1 
        max_area = 0

        while i<j:
            area = (j-i) * min(height[i],height[j])
            max_area = max(max_area, area)

            if height[i]> height[j]:
                j-=1
            
            elif height[i]< height[j]:
                i+=1 
            else:
                i+=1

        return max_area






        # worst time complexity two for loops => O(n^2)
        # max_area = 0
        # for i in range(len(height)):
        #     area = 0
        #     for j in range(i+1, len(height)):
        #         area = (j-i) * min(height[i],height[j])
        #         max_area = max(max_area, area)

        # return max_area