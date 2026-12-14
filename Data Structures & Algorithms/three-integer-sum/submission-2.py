class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        #[-4,-1,-1,0,1,2]

        #-4: -1, 2

        # after hint 3: 
        
        nums.sort()
        output = []
        for i, a in enumerate(nums):
            if i > 0 and a == nums[i - 1]:
                continue

            left,right = i+1, len(nums) - 1

            while left < right:

                sum = a + nums[left] + nums[right]

                if sum < 0:
                    left += 1
                elif sum > 0:
                    right -= 1
                else:
                    output.append( [a, nums[left], nums[right]] )

                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1

        return output 

            
