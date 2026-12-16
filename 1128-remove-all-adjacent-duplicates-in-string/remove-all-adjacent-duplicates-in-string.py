class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for ch in s:
            if len(stack)==0:
                stack.append(ch)
            elif ch!=stack[-1]:
                stack.append(ch)
            else:
                stack.pop()
        return "".join(stack)
        