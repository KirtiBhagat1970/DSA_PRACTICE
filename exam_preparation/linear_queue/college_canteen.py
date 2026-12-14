class Node:
    def __init__(self,order_id,s_name,food_item,quantity):
        self.order_id=order_id
        self.s_name=s_name
        self.food_item=food_item
        self.quantity=quantity
        self.next=None
    
class canteen:
    def __init__(self):
        self.front=None
        self.rear=None
        self.count=0
        self.max=5
        
    def enqueue(self,order_id,s_name,food_item,quantity):
        
        if self.count==self.max:
            print("Queue is full")
            return
        
        newnode=Node(order_id,s_name,food_item,quantity)
        
        if self.rear is None:
            self.rear=self.front=newnode
            return
        else:
            self.rear.next=newnode
            self.rear=newnode
        self.count+=1
        print("Order added successfully")
    
    def search(self,orderid):
        temp=self.front
        while temp:
            if temp.order_id==orderid:
                print("Order found")
                print("Order details:",temp.order_id,temp.s_name,temp.food_item,temp.quantity)
                return
            temp=temp.next
        print("order not found")        
    
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return
        
        temp=self.front
        print("Completed order:",temp.order_id,temp.s_name,temp.food_item,temp.quantity)
        self.front=self.front.next
        self.count-=1
        if self.front is None:
            self.rear=None
                
    def count_order(self):
        temp=self.front
        count=0
        while temp:
            count+=1  
            temp=temp.next
        print("Total orders:",count)   
    
    def next_order(self):
        if self.front is None:
            print("No pending order")
        temp=self.front
        print("Next order:",temp.order_id,temp.s_name,temp.food_item,temp.quantity)
                    
    def print(self):
        temp=self.front
        if temp is None:
            print("No pending order")
            return
        while temp:
            print("Order details:",temp.order_id,temp.s_name,temp.food_item,temp.quantity)
            temp=temp.next
            
c=canteen()
c.enqueue(1,"Kirti","pasta",2)
c.enqueue(2,"nandini","pizza",1)
c.enqueue(3,"anuja","fraies",3)
c.enqueue(4,"janvhi","biryani",2)
c.enqueue(5,"prajakta","pasta",4)
        
c.print()

c.search(1)
c.dequeue()
c.count_order()
c.next_order()
     
