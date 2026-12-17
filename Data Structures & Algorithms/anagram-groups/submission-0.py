class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count_dict = defaultdict(list)

        for word in strs:
            counts = [0] * 26
            for char in word:
                counts[ord(char) - ord('a')] += 1
            
            count_dict[tuple(counts)].append(word)
        
        return list(count_dict.values())