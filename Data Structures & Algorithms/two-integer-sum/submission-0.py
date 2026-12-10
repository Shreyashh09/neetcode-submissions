class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices={} #val -> index

        #in first pass
        for index, value in enumerate(nums):
            diff = target-value

            if diff in indices:
                return [indices[diff],index]
            indices[value]=index

        #in first pass add to dict and then in second find it
        # for i in range(len(nums)):
        #     diff = target-nums[i]

        #     if indices.get(diff)!= None and indices.get(diff)!= i:
        #         return[i,indices.get(diff)]