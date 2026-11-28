class ListNode:
    def __init__(self,val):
        self.val=val
        self.next=None
        self.prev=None
class MyStack:

    def __init__(self):
        self.head=ListNode(0)
        self.tail=ListNode(0)
        self.head.next=self.tail
        self.tail.prev=self.head

    def push(self, x: int) -> None:
        node=ListNode(x)
        node.next=self.head.next
        node.prev=self.head
        self.head.next.prev=node
        self.head.next=node

    def pop(self) -> int:
        node=self.head.next
        val=node.val
        node.next.prev=self.head
        self.head.next=node.next
        return val

    def top(self) -> int:
        return self.head.next.val

    def empty(self) -> bool:
        return self.head.next == self.tail
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()