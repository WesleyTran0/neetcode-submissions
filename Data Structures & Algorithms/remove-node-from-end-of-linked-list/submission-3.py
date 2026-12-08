# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None
        if not head.next:
            head = head.next
            return head
        
        dummy = ListNode(0, head)
        front = dummy
        for i in range(n):
            head = head.next
        
        while head:
            front = front.next
            head = head.next
        
        
        front.next = front.next.next

        return dummy.next

