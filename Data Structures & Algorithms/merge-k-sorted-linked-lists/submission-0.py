# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # if len(lists)==0:
        #     return '[]'
        arr = []
        for link in lists:
            while link:
                arr.append(link.val)
                link = link.next
        arr.sort()

        sortedLL = ListNode(0)
        curr = sortedLL

        for i in arr:
            curr.next= ListNode(i)
            curr = curr.next
        curr.next = None

        return sortedLL.next

                
