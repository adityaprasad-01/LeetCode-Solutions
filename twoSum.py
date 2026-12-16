class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash={}
        # we will use a hash map to store the indices of elements and we will search for complement of the element in hash table which will take O(1) and overall O(n) 
        for i in range(len(nums)):
            y=target-nums[i]
            if y in hash and hash[y]!=i:
                return [i,hash[y]]
            hash[nums[i]]=i
