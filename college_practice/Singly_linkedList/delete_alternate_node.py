class Node:
    def __init__(self,val):
        self.data=val  # store the value in node
        self.next=None # next node address is none
        
class Linkedlist:
    def __init__(self):
            self.head=None #initialize linked list is empty
    def append(self,new_node):
        if self.head==None: #check if linked list is empty
            self.head=new_node #make new node as head
        else:
            temp=self.head #start from head
            while temp.next: #traverse till last node
                temp=temp.next #move to next node
            temp.next=new_node #add new node as head
             
    # def  delfirst_last(self):
    #     temp=None
    def del_alternate(self):
        prev=self.head
        temp=self.head.next
        while prev and temp:
            prev.next=temp.next
            temp=None
            prev=prev.next
            if prev:
                temp=prev.next
    def print(self):
            temp=self.head #start from head
            while temp: #traverse till last node
                print(temp.data) #move to next node
                temp=temp.next #add new node at the end
    def print(self):
        print()
        print("last element:")

list=Linkedlist()
n1=Node(10)
n2=Node(20)
n3=Node(30)
list.append(n1)
list.append(n2)
list.append(n3)
list.append(Node(40))
list.print()
        