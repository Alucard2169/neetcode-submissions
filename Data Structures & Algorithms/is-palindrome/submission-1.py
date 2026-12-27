class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""
        for ch in s:
            if ch.isalnum():
                newStr += ch.lower()
        start = 0
        end = len(newStr) - 1
        while start < end:
            if newStr[start] != newStr[end]:
                return False
            start += 1
            end -= 1
             
        return True