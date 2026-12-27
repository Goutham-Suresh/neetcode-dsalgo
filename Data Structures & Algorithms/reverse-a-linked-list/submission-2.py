# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    # Iterative Solution : Time: O(n), Space: O(1)
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        return prev

    def recursiveReverse(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return
        
        newHead = head # New linkedList
        if head.next:
            newHead = self.recursiveReverse(head.next)
            head.next.next = head
        head.next = None

        return newHead

