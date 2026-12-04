class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        result= defaultdict(list)

        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c)-ord("a")]+=1 
            result[tuple(count)].append(s) # TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
        
        return list(result.values())