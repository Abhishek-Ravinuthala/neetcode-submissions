class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i not in ("+", "/", "*", "-"):
                stack.append(i)
            else:
                a = int(stack.pop())
                b = int(stack.pop())

                if i=='+':
                    stack.append(a+b)
                if i=='-':
                    stack.append(b-a)
                if i=='*':
                    stack.append(b*a)
                if i=='/':
                    division = b//a
                    if division < 0 and division!=b/a:
                        division +=1
                    stack.append(division)
        return int(stack[0])