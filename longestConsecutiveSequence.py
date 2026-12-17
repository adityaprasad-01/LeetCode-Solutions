class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        sets=set(nums)
        longest=0
        length=0
        for n in sets:
            #check if n is start of the sequence or not(if n-1 doesn't exist in sets)
            if n-1 not in sets:
                length=1
                while n+length in sets:
                    length+=1
                
                longest=max(longest,length)
        return longest 