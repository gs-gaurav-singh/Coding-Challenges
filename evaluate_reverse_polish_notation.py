class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        
        stack = []
        operators = ["+", "-", "*", "/"]

        for token in tokens:
            if token in operators:
                a = stack.pop()
                b = stack.pop()
                if token == "+":
                    stack.append(int(b+a))
                elif token == "-":
                    stack.append(int(b-a))
                elif token == "*":
                    stack.append(int(b*a))
                elif token == "/":
                    stack.append(int(b/a))
            else:
                stack.append(int(token))

        return stack[0]
            
