class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack = []
        for ch in s:
            if ch=='#':
                if stack:

                    stack.pop()
            else:
                stack.append(ch)
        w = []
        for ch in t:
            if ch=='#':
                if w:

                    w.pop()
            else:
                w.append(ch)
        return stack==w
    
