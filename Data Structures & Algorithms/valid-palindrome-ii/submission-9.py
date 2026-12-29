class Solution:
    def validPalindrome(self, s: str) -> bool:
        s1 = s2 = ""
        s1bool = s2bool = True

        for i in range(len(s)//2):
            if s[i] != s[len(s)-i-1]:
                s1 = s[:i] + s[i+1:]
                s2 = s[:len(s)-i-1] + s[len(s)-i:]
                break

        if s1 == "" and s2 == "":
            return True

        for i in range(len(s1)//2):
            if s1[i] != s1[len(s1)-i-1]:
                s1bool = False
            if s2[i] != s2[len(s2)-i-1]:
                s2bool = False
        
        return s1bool or s2bool