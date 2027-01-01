class Node:
    def __init__(self,val):
        self.val=val
        self.next=next

node1=Node(10)
node2=Node(20)
node3=Node(30)
node1.next=node2
node2.next=node3
node3.next=None

print(node1.val)
print(node1.next.val)
print(node2.val)
print(node2.next.val)
print(node3.val)
print(node3.next)