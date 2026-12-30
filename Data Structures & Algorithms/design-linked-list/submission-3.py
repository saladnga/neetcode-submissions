# Time Complexity: O(n)
# Space Complexity: O(n)

class ListNode:

    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class MyLinkedList:

    def __init__(self):
        self.head = ListNode(0)
        self.tail = ListNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, index: int) -> int:
        curr = self.head.next
        while curr is not self.tail and index > 0:
            curr = curr.next
            index -= 1
        if curr is not self.tail and index == 0:
            return curr.val
        return -1

    def addAtHead(self, val: int) -> None:
        node, prv, nxt = ListNode(val), self.head, self.head.next
        node.next = nxt
        nxt.prev = node
        node.prev = prv
        prv.next = node

    def addAtTail(self, val: int) -> None:
        node, prv, nxt = ListNode(val), self.tail.prev, self.tail
        prv.next = node
        node.next = nxt
        nxt.prev = node
        node.prev = prv

    def addAtIndex(self, index: int, val: int) -> None:
        curr = self.head
        while curr.next is not self.tail and index > 0:
            curr = curr.next
            index -= 1
        if index == 0:
            node, nxt = ListNode(val), curr.next
            node.next = nxt
            nxt.prev = node
            node.prev = curr
            curr.next = node      

    def deleteAtIndex(self, index: int) -> None:
        curr = self.head.next
        while curr is not self.tail and index > 0:
            curr = curr.next
            index -= 1
        if curr is not self.tail and index == 0:
            prv, nxt = curr.prev, curr.next
            prv.next = nxt
            nxt.prev = prv
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)