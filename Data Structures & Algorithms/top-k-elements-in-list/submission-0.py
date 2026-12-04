class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(int)

        for i in nums:
            res[i]+=1

        sorted_data = dict(sorted(res.items(), key=lambda item: item[1], reverse=True)[:k])
        return list(sorted_data)
