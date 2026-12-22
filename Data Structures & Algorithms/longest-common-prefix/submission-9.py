class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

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