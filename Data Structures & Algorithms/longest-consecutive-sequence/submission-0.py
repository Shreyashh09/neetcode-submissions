class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_length = 0
        hash_set = set()
        
        for i in nums:
            hash_set.add(i)
        
        for i in nums:
            if i-1 in hash_set:
                continue
            else:
                length=1
                while i+1 in hash_set:
                    length +=1
                    i=i+1

            max_length= max(max_length,length)
        
        return max_length