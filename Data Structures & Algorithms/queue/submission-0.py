class LinkedNode:
    def __init__(self,val):
        self.val=val
        self.next=None
        self.prev=None
class Deque:
    
    def __init__(self):
        self.head=LinkedNode(0)
        self.tail=LinkedNode(0)
        self.head.next=self.tail
        self.tail.prev=self.head

    def isEmpty(self) -> bool:
        return self.head.next == self.tail
        
    def append(self, value: int) -> None:
        node=LinkedNode(value)
        node.prev=self.tail.prev
        node.next=self.tail
        self.tail.prev.next=node
        self.tail.prev=node

    def appendleft(self, value: int) -> None:
        node=LinkedNode(value)
        node.next=self.head.next
        node.prev=self.head
        self.head.next.prev=node
        self.head.next=node

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        temp=self.tail.prev
        val=temp.val
        temp.prev.next=self.tail
        self.tail.prev=temp.prev
        return val

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        
        temp=self.head.next
        val=temp.val
        self.head.next=temp.next
        temp.next.prev=self.head
        return val
