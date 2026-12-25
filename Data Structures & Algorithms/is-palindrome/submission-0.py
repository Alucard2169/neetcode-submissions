class Solution:
    def isPalindrome(self, s: str) -> bool:
        temp = "".join(e for e in s if e.isalnum()).lower()

        start = 0
        end = len(temp) - 1

        while start < end:
            if temp[start] != temp[end]:
                return False
            start += 1
            end -= 1
        return True