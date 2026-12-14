class Solution:
    def isBalanced(self, num: str) -> bool:
        even = []
        for i in range(0,len(num),2):
            even.append(int(num[i]))
        odd = []
        for i in range(1,len(num),2):
            odd.append(int(num[i]))
        return sum(odd)==sum(even)

        