class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        freq_map = defaultdict(list)

        for s in strs:
            count = [0] * 26

            for char in s:

                count[ord(char) - ord("a")] += 1 #adding the frequency of each char

            freq_map[tuple(count)].append(s)

        return list(freq_map.values())