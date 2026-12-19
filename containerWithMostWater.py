class Solution:
    def maxArea(self, height: list[int]) -> int:
        
        max_area=0
        start_ind=0
        end_ind=len(height)-1
        while start_ind<end_ind:
            
            max_area=max(max_area,(end_ind-start_ind)*min(height[start_ind],height[end_ind]))
            if height[start_ind]<height[end_ind]:
                start_ind+=1
            else:
                end_ind-=1
        
        return max_area