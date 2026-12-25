class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def resolve(one,two,operator):
            if operator == "+":
                return one + two
            elif operator == "-":
                return two - one
            elif operator == "*":
                return one * two
            else:
                return int(two/one)
            
        stack = []

        for token in tokens:
            if len(token) == 1 and ord(token) < 48:
                numOne = stack.pop()
                numTwo = stack.pop()

                result = resolve(numOne,numTwo, token)
                stack.append(result)
            else:
                stack.append(int(token))
        
        return stack[-1]