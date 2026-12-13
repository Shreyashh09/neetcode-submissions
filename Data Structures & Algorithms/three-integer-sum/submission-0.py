class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans_set = set()

        for i in range(len(nums)):

            seen = set()

            for j in range(i+1, len(nums)):

                target = -(nums[i]+nums[j])

                if target in seen:
                    triplet = tuple(sorted([nums[i], nums[j], target]))
                    ans_set.add(triplet)

                else:
                    seen.add(nums[j])

        return list(ans_set)