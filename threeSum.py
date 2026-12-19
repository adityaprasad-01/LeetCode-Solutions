class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        
        res=set() #using set so only unique elements are inserted in the res
        dups=set() #if an element repeats continuously 
        for i in range(len(nums)):
            if nums[i] in dups:
                continue
            dups.add(nums[i])
            hash={}
            k=-nums[i]
            for j in range((i+1),len(nums)):
                y=k-nums[j]
                if y in hash:
                    triplet=tuple(sorted([nums[i],nums[j],y])) #sorted to make the triplets unique
                    res.add(triplet)
                hash[nums[j]]=j
        return [list(t) for t in res]
    
#Alternative solution

# class Solution:
#     def threeSum(self, nums: List[int]) -> List[List[int]]:
#         res = []
#         nums.sort()

#         for i in range(len(nums)):
#             if i > 0 and nums[i] == nums[i-1]:
#                 continue
            
#             j = i + 1
#             k = len(nums) - 1

#             while j < k:
#                 total = nums[i] + nums[j] + nums[k]

#                 if total > 0:
#                     k -= 1
#                 elif total < 0:
#                     j += 1
#                 else:
#                     res.append([nums[i], nums[j], nums[k]])
#                     j += 1

#                     while nums[j] == nums[j-1] and j < k:
#                         j += 1
        
#         return res