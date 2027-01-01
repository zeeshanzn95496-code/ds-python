class Node:
    def __init__(self,val):
        self.val=val
        self.next=None
node1=Node(10)
node2=Node(20)
node3=Node(30)


node1.next=node2
node2.next=node3
head=node1
new_node=Node(40)
current=head

while current.next is not None:
    current=current.next

current.next=new_node


temp = head
while temp is not None:
    print(temp.val, end=" -> ")
    temp = temp.next
print("None")

