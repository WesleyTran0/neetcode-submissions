# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        front = ListNode(0, head)
        dummy = front
        # align
        for i in range(n):
            head = head.next
        
        while head:
            front = front.next
            head = head.next
        
        front.next = front.next.next

        return dummy.next
