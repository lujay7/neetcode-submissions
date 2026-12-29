class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l = min(len(word1), len(word2))
        word = ""
        for w1, w2 in zip(word1, word2):
            word = word + w1 + w2
        
        return word + word1[l:] + word2[l:]