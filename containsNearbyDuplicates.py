class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        window=set()
        #using sliding window : since i-j<=k means elements should be closer in the range of k

        for i in range(len(nums)):
            if i>k:#means new element is out sliding window
                window.remove(nums[i-k-1])
            if nums[i] in window:
                return True
            window.add(nums[i])
        
        return False