class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # make a freq array: with length 26, with each index corresponding to a letter
        # and increment each time a character is seen: 

        freqArr = [0] * 26 # size 26 
        res = collections.defaultdict(list)
        for word in strs: 
            freqArr = [0] * 26
            for char in word: 
                freqArr[ord(char) - ord("a")] += 1
            
            res[tuple(freqArr) ].append(word)

        return list(res.values())

