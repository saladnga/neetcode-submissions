# Time Complexity: O(n)
# Space Complexity: O(n)

class ListNode:

    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class BrowserHistory:

    def __init__(self, homepage: str):
        self.curr = ListNode(homepage)
        self.head = ListNode("")
        self.tail = ListNode("")
        self.head.next = self.curr
        self.curr.next = self.tail
        self.tail.prev = self.curr
        self.curr.prev = self.head    

    def visit(self, url: str) -> None:
        node = ListNode(url)
        self.curr.next = node
        node.next = self.tail
        self.tail.prev = node
        node.prev = self.curr
        self.curr = node

    def back(self, steps: int) -> str:
        while self.curr.prev is not self.head and steps > 0:
            self.curr = self.curr.prev
            steps -= 1
        return self.curr.val;

    def forward(self, steps: int) -> str:
        while self.curr.next is not self.tail and steps > 0:
            self.curr = self.curr.next
            steps -= 1
        return self.curr.val;


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)