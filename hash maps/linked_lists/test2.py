class Node:
    def __init__(self,value):
        self.value=value
        self.next=None

node1=Node(100)
node2=Node(200)
node3=Node(300)

node1.next=node2
node2.next=node3


head=node1
current=head

while current:
    print(current.value)
    current=current.next
    