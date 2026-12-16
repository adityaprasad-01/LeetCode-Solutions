class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash={}
        if len(s)!=len(t):
            return False
        
        for ch in s:
            if ch not in hash:
                hash[ch]=0
            hash[ch]+=1
        for ch in t:
            if ch not in hash:
                return False
            hash[ch]-=1
        
        for values in hash.values():
            if values!=0:
                return False
        
        return True