class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        # two pointers: one at each end
        # calculate the amount of water at each iteration
        # move the pointer with the shorter bar
        
        left, right = 0, len(heights) - 1
        maxVol = -1
        while ( left < right):

            #calculate current amount of water: 
            currHeight = min(heights[left], heights[right])
            currVol = currHeight * (right - left)

            # update maxVol
            maxVol = max(maxVol, currVol)

            # increment: 
            if heights[left] <= heights[right]:
                left+= 1
            else:
                right -= 1
            
        return maxVol




            