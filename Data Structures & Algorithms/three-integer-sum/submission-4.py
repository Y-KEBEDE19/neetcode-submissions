class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()

        # [ -4 , -1 , -1 , 0 , 1 , 2 ]
        # [                          ]
        # [                          ]
        length = len(nums)

        # strategy: briefly glanced at hint 3

        # iterate through sorted list with the current index as i
        # have j be i+1 and k be length - 1 
        # while nums(j) + nums(k) != -nums(i)
        # if j + k < i: j + 1 
        # if j + k > i: k - 1 

        # output: 

        res = []
        j,k = 0,0
        
        for i in range(length):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            j = i + 1
            
            k = length - 1

            # skip duplicate values of i: 
            

            #initalizing :
            print(nums[i])
            while j < k:
                
                if nums[j] + nums[k] < -nums[i]:
                    j += 1
                elif nums[j] + nums[k] > -nums[i]:
                    k -= 1
                else:
                    # add this triplet to our result
                    res.append([nums[i],nums[j],nums[k]])

                    # increment both: 
                    j += 1
                    k -= 1

                    while j < k and nums[j] == nums[j-1]:
                        j += 1
                    
        return res





            