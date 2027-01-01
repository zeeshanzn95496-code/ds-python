class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

node1=Node(10)
node2=Node(20)
node3=Node(40)

node1.next=node2
node2.next=node3

head=node1
new_node=Node(30)
current=head

while current.val !=10:
    current=current.next

new_node.next=current.next
current.next=new_node
temp=head

while temp is not None:
    print(temp.val, end=" -> ")
    temp = temp.next
    print("None")
    