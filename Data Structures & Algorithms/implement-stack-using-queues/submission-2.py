class ListNode:
    def __init__(self,val):
        self.val=val
        self.next=None
class Queue:
    def __init__(self):
        self.head=ListNode(0)
        self.tail=ListNode(0)
        self.head.next=self.tail
        self.tail.next=None
        self._size=0

    def push(self, val: int) -> None:
        self.tail.val=val
        dummy=ListNode(0)
        self.tail.next=dummy
        self.tail=dummy
        self._size+=1
        
    def pop(self) -> int:
        node=self.head.next
        val=node.val
        self.head.next=node.next
        self._size-=1
        return val
        
    def peek(self) -> int:
        return self.head.next.val

    def size(self) -> int:
        return self._size
        
    def empty(self) -> bool:
        return self.head.next==self.tail

class MyStack:

    def __init__(self):
        self.q=Queue()

    def push(self, x: int) -> None:
        self.q.push(x)
        for _ in range(self.q.size()-1):
            self.q.push(self.q.pop())
        

    def pop(self) -> int:
        return self.q.pop()
        
    def top(self) -> int:
        return self.q.peek()
        

    def empty(self) -> bool:
        return self.q.empty()
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()