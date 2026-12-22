class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        minLen = len(strs[0])
        for i in range(len(strs)-1):
            minLen = min(minLen, min(len(strs[i]), len(strs[i+1])))
            overlap = 0
            for j in range(minLen):
                if(strs[i][j] != strs[i+1][j]):
                    minLen = min(minLen, overlap)
                    continue
                overlap += 1
        return strs[0][0:minLen]

"""
        answer = ""    
        minLen = len(strs[0])
        for str in strs:
            minLen = min(minLen, len(str))

        for i in range(minLen):
            char = strs[0][i]
            for str in strs:
                if(char != str[i]): return answer
            answer = answer + char
        
        return answer
        """