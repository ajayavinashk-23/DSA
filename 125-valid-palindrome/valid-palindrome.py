class Solution:
    def isPalindrome(self, s: str) -> bool:
        a = ''
        for ch in s:
            if ch.isalnum():
                a+=ch
        return a.lower()==a.lower()[::-1]


        