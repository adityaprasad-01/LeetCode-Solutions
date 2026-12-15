class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        visited=set()
        for n in nums:
            if n not in visited:
                visited.add(n)
            else:return True
        
        return False