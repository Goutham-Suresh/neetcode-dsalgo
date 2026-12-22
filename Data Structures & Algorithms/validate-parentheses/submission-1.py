class Solution:
    def isValid(self, s: str) -> bool:
        if(len(s)%2!=0):
            return False
        
        result = []
        for i in s:
            if i in ('(','{','['):
                result.append(i)
            elif i == ')' and result and result[-1] == '(':
                result.pop()
            elif i == '}' and result and result[-1] == '{':
                result.pop()
            elif i == ']' and result and result[-1] == '[':
                result.pop()
            else:
                return False
        
        return not result
    
    def myFirstSolution(self, s: str) -> bool:
        stack = []
        pairs = {')':'(',']':'[','}':'{'}

        for ch in s:
            if ch in pairs:
                if not stack or stack[-1]!=pairs[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)

        return not stack
