class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS = [0]*26
        countT = [0]*26

        for char in s:
            countS[ord(char) - ord("a")] += 1
        for char in t:
            countT[ord(char) - ord("a")] += 1
        
        return str(countS) == str(countT)