class Solution:
    def reverseWords(self, s: str) -> str:
        b = s.split()
        f = b[::-1]
        w = ''
        for i in f:
            w+=i+' '
        return w.strip()

        