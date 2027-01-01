class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

node1 = Node(100)
node2 = Node(200)
node3 = Node(300)

node1.next = node2
node2.prev = node1
node2.next = node3
node3.prev = node2

# Forward traversal
current = node1
while current:
    print(current.value)
    current = current.next

# Backward traversal from the tail
current = node3
while current:
    print(current.value)
    current = current.prev
