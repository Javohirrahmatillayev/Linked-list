class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def __str__(self):
        return f"Node => {self.data}"


A = Node('Monday')
B = Node('Tuesday')
C = Node('Wednesday')


# A.next = B
# B.next = C

class LinkedList:
    def __init__(self):
        self.head = None


    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return ""

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node
        return ""


    def display(self):
        if self.head is None:
            print("LList is empty")
            return ""

        current = self.head
        while current:
            print(current.data)
            current = current.next

        return ""

    def prepend(self,data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return ""

        new_node.next = self.head
        self.head = new_node
        return ""

    def insert_after(self,prev_node,data):
        if prev_node is None:
            print("Prev Node is null")
            return ""
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node
        return ""


    def delete(self, data):
        if self.head is None:
            print("LList is empty")
            return ""

        if self.head.data == data:
            self.head = self.head.next
            return ""

        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return ""
            current = current.next

        print("Node not found")
        return ""







linked_list = LinkedList()

linked_list.append('Monday')
linked_list.append('Tuesday')
linked_list.append('Wednesday')
linked_list.prepend('Sunday')
linked_list.delete('Tuesday')
linked_list.display()

# print(linked_list.head)
linked_list.insert_after(linked_list.head.next.next,'Test')
print(linked_list.display())
