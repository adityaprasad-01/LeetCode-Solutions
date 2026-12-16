class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res=[]
        hash={}
        for str in strs:
            sorted_s=tuple(sorted(str))
            if sorted_s not in hash:
                hash[sorted_s]=[]
            hash[sorted_s].append(str)
        
        return list(hash.values())