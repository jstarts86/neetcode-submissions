class ListNode:
    def __init__(self,val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head
    
    def get(self, index: int) -> int:
        current_index = 0
        current_node = self.head.next
        while(current_node):
            if current_index == index:
                return current_node.val
            current_node = current_node.next
            current_index += 1
        return -1
        

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.head.next
        self.head.next = new_node
        if new_node.next is None:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        new_node = ListNode(val)
        self.tail.next = new_node
        self.tail = new_node

    def remove(self, index: int) -> bool:
        current_index = 0
        current_node = self.head
        while current_node and current_index < index:
            current_node = current_node.next
            current_index += 1 
        if current_node and current_node.next:
            if current_node.next == self.tail:
                self.tail = current_node
            current_node.next = current_node.next.next
            return True
        return False

    def getValues(self) -> List[int]:
        current_index = 0
        current_node = self.head.next
        value_list = []
        while(current_node):
            value_list.append(current_node.val)
            print(f"current value of node in index {current_index} is {current_node.val}")
            current_node = current_node.next
            current_index += 1
        return value_list
        
