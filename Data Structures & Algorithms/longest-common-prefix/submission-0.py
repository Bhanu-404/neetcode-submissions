class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        for words in zip(*strs):
            if len(set(words)) == 1:
                prefix += words[0]
            else:
                break
        
        return prefix