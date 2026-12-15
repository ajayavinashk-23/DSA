class Solution:
    def clearDigits(self, s: str) -> str:
        stack = []
        for ch in s:
            if ch not in ['0','1','2','3','4','5','6','7','8','9']:
                stack.append(ch)
            else:
                stack.pop()
        return "".join(stack)


        