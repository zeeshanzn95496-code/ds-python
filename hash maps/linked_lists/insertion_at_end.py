class Node:
    def __init__(self,val):
        self.val=val
        self.next=None
node1=Node(10)
node2=Node(20)
node3=Node(30)


node1.next=node2
node2.next=node3

new_node=Node(40)
node3.next=new_node
head=node1
current=head

while current:
    print(current.val)
    current=current.next