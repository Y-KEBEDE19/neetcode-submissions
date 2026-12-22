class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix = defaultdict(list)
        suffix = defaultdict(list)

        
        length = len(nums)
        
        #prefix: product of all the numbers before index i: 
        #suffix: product of all the numbers after i
        
        #building the prefix sum:
        prefix_product = 1
        for i in range(length):
            prefix[i] = prefix_product

            prefix_product *= nums[i]
            #print(prefix[i])
        
        #building the suffix sum: 
        suffix_product = 1
        for i in range( length - 1 , -1 , -1):
            suffix[i] = suffix_product

            suffix_product *= nums[i]
            #print(suffix[i])

        res = [0] * length
        for i in range(length):
            res[i] = prefix[i] * suffix[i]

        return res

