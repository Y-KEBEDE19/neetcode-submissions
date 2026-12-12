class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # plan: 
        # a frequency map of type list
        # if a number 
        
        map = {}

        for n in nums:
            if n in map: # means it exists in our map
                map[n] += 1 # increase freq_count
            else:
                map[n] = 0 # initalize it, 

        
        # now print k most frequent elements: 
        output = []
        for i in range (k):

            freq_amount = -1; 
            freqNum = -1

            for key in map:
                
                if map[key] > freq_amount:
                    freqNum = key
                    freq_amount = map[key] # most frequency for any # we've seen so far

            del map[freqNum]
            output.append(freqNum)

        return output    