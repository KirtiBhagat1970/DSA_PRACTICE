class Node:
    def __init__(self,val):
        self.data=val  # store the value in node
        self.next=None # next node address is none
        
class linkedlist:
    def reverse(self,prev):
        self.head=prev
    def findmid_del(self):
        temp=temp1=self.head
        while temp1 and temp1.next:
            prev=temp
            temp=temp.next
            temp1=temp1.next.next
        print("Middle node:",temp.data)
        prev.next=temp.next
        temp=None
    def delfirst_last(self):
        temp1=self.head 
        temp1=None
        prev=None
        temp=self.head=self.head.next
        while(temp.next):
            prev=temp
            temp=temp.next
        prev.next=None
        temp=None
    def print(self):
        print("list element:")
        
list=linkedlist()
n1=Node(10)
n2=Node(20)
n3=Node(30)
n4=Node(40)
list.append(n1)
list.append(n2)
list.append(n3)
list.append(n4)
list.print()