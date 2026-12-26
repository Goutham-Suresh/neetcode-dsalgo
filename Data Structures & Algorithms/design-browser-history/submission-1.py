class Node:
    def __init__(self,val):
        self.val = val
        self.next = None
        self.prev= None

class BrowserHistory:
    def __init__(self, homepage: str):
        self.head = Node(homepage)
        self.tail = Node(-1)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.currrent = self.head

    # Visits url from the current page. It clears up all the forward history. (Insert after current)
    def visit(self, url: str) -> None:
        newNode = Node(url)
        newNode.next = self.tail
        newNode.prev = self.currrent

        self.currrent.next = newNode
        self.tail.prev = newNode
        self.currrent = newNode

    # history operation in step back
    def back(self, steps: int) -> str:
        curr = self.currrent

        for _ in range(steps):
            if curr is self.head:
                break
            curr = curr.prev
        
        self.currrent = curr
        return curr.val
        
    # history operation in step
    def forward(self, steps: int) -> str:
        curr = self.currrent

        for _ in range(steps):
            if curr.next is self.tail:
                break
            curr = curr.next
        
        self.currrent = curr
        return curr.val

class CleanerBrowserHistory:
    def __init__(self, homepage: str):
        self.curr = Node(homepage)

    def visit(self, url: str) -> None:
        self.curr.next = Node(url, self.curr)   # also drops the forward history
        self.curr = self.curr.next

    def back(self, steps: int) -> str:
        while steps and self.curr.prev:
            self.curr = self.curr.prev
            steps -= 1
        return self.curr.val

    def forward(self, steps: int) -> str:
        while steps and self.curr.next:
            self.curr = self.curr.next
            steps -= 1
        return self.curr.val
        
# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)