class Solution:
    def isValid(self, s: str) -> bool:
        hashMap = {
            ']' : '[', 
            '}' : '{', 
            ')' : '('
        }

        stack = []

        for c in s:
            if c in ('(', '[', '{'):
                stack.append(c)
            else:
                if not stack: return False
                if hashMap[c]!=stack[-1]:
                    return False
                else:
                    stack.pop()
        return True if not stack else False