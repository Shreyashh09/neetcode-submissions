class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #logic ---> add all elements to set from the list ... if len(list)==len(set) return true

        # numbers = set(nums)
        # if len(nums)== len(numbers):
        #     return False
        # else :
        #     return True

        return len(set(nums)) < len(nums)