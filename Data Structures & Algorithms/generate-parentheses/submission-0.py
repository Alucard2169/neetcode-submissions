class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []

        def backtracking(openN,closeN,path):
            if openN == closeN == n:
                result.append(path)
                return
            
            if openN < n:
                backtracking(openN + 1, closeN, path + "(")
            if closeN < openN:
                backtracking(openN, closeN + 1, path + ")")
        
        backtracking(0,0,"")
        return result