class Solution:
    def isValid(self, s: str) -> bool:
        s_stack = []
        para_dict = {')':'(',']':'[','}':'{'}
        for x in s:
            if x in '({[':
                s_stack.append(x)
            elif x in ')}]' and len(s_stack) != 0 and s_stack[-1] == para_dict[x]:
                s_stack.pop()
            else:
                return False
        if len(s_stack) == 0:
            return True
        else:
            return False
