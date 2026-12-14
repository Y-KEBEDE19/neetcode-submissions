class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # hash-map: with the freq of each character in the string as the key

        map = defaultdict(list)
        
        
        for s in strs:
            freq_key = [0] * 26 
            for char in s:

                freq_key[ord(char) - ord("a")] += 1

            map[tuple(freq_key)].append(s)

        return list( map.values() )




