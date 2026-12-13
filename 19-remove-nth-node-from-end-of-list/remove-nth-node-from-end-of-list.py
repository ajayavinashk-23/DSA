# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head

        count = 0
        curr = head
        while curr:
            count+=1
            curr =curr.next
        prev = dummy
        for _ in range(count-n):
            prev = prev.next
        prev.next = prev.next.next
        return dummy.next



        
        
        

        