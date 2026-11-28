class LinkedNode:
    def __init__(self,val):
        self.val=val
        self.next=None
class LinkedList:
    
    def __init__(self):
        self.curr=LinkedNode(0)
        self.curr.next=None

    def get(self, index: int) -> int:
        curr=self.curr.next
        while curr and index>0:
            curr=curr.next
            index-=1
        return curr.val if curr else -1 

    def insertHead(self, val: int) -> None:
        node=LinkedNode(val)
        node.next=self.curr.next
        self.curr.next=node
        

    def insertTail(self, val: int) -> None:
        node=LinkedNode(val)
        curr=self.curr
        while curr.next:
            curr=curr.next
        curr.next=node
        

    def remove(self, index: int) -> bool:
        curr=self.curr
        while curr and index>0:
            curr=curr.next
            index-=1
        if curr and curr.next:
            curr.next=curr.next.next
            return True
        return False

    def getValues(self) -> List[int]:
        curr=self.curr.next
        a=[]
        while curr:
            a.append(curr.val)
            curr=curr.next
        return a
