# doubly linked list
class Node:
    def __init__(self,val):
        self.val = val
        self.next = None
        self.prev = None

class MyLinkedList:
    def __init__(self):
        self.head = Node(-1)
        self.tail = Node(-1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, index: int) -> int:
        curr = self.head.next
        for _ in range(index):
            if curr == self.tail: return -1
            curr = curr.next
        
        if curr is self.tail: return -1
        return curr.val

    def addAtHead(self, val: int) -> None:
        newNode = Node(val)
        newNode.next = self.head.next
        newNode.prev = self.head

        self.head.next.prev = newNode
        self.head.next = newNode        

    def addAtTail(self, val: int) -> None:
        newNode = Node(val)
        newNode.next = self.tail
        newNode.prev = self.tail.prev

        self.tail.prev.next= newNode
        self.tail.prev = newNode

    def addAtIndex(self, index: int, val: int) -> None:
        newNode = Node(val)
        curr = self.head
        
        for _ in range(index):
            if curr == self.tail: return
            curr = curr.next

        if curr is self.tail: return

        newNode.next = curr.next
        newNode.prev = curr
        curr.next.prev = newNode
        curr.next = newNode

    def deleteAtIndex(self, index: int) -> None:
        curr = self.head.next
        
        for _ in range(index):
            if curr == self.tail: return
            curr = curr.next

        if curr is self.tail: return

        curr.next.prev = curr.prev
        curr.prev.next = curr.next


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index) 
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)