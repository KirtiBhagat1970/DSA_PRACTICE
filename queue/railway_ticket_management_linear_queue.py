class Node:
    #create node
    def __init__(self,pid,pname,no_of_ticket):
        self.pid=pid
        self.pname=pname
        self.no_of_ticket=no_of_ticket
        self.next=None
    
class railway_ticket:
    def __init__(self):
        self.front=None
        self.rear=None
        self.count=0
        
    #insert passenger
    def enqueue(self,pid,pname,no_of_ticket):
        newnode=Node(pid,pname,no_of_ticket)
        if self.rear is None:
            self.rear=self.front=newnode
            
        else:
            self.rear.next=newnode
            self.rear=newnode
        self.count+=1
    
    #delete  passenger
    def dequeue(self):
        temp=self.front
        print("Remove passenger after booking is completed:",temp.pid,temp.pname,temp.no_of_ticket)  
        self.front=self.front.next
        if self.front is None:
            self.rear=None
        self.count-=1
    
    #count total passengers
    def count_passenger(self):
        print("total passengers:",self.count)   
    
    #display all passengers   
    def print(self):
        temp=self.front
        while temp:
            print(temp.pid,temp.pname,temp.no_of_ticket)
            temp=temp.next
    
    def search_id(self,id):
        temp=self.front
        if temp.pid==id:
            print("Passenger Found")
            print(temp.pid,temp.pname,temp.no_of_ticket)
        else:
            print("Passenger not found")
    
    def update_id(self,id):
        temp=self.front
        while temp:
            if temp.pid==id:
                temp.pid=106
                temp.pname="Sandhya"
                temp.no_of_ticket=5
                print("update passenger data:",temp.pid,temp.pname,temp.no_of_ticket)
                return
            temp=temp.next
        print("Passenger not found")
            
    def max_ticket(self):
        temp=self.front
        max=0
        if temp.no_of_ticket > 0:
            max=temp.no_of_ticket
            max_ticket=max
            print("max ticket:",max_ticket)
        self.front=self.front.next
    
    def min_ticket(self):
        if self.front is None:
            print("Queue is empty")
            return
        temp=self.front
        min=temp.no_of_ticket
        while temp:
            if temp.no_of_ticket < min:
                min=temp.no_of_ticket
                min_ticket=min
            temp=temp.next
        print("min ticket:",min_ticket)
                   
            
    # def count_passenger(self):
    #     count=0
    #     temp=self.front
    #     while temp:
    #         count+=1
    #         temp=temp.next
    #     print("Total passenger:",count)   

r=railway_ticket()
r.enqueue(101,"Kirti",2)    
r.enqueue(102,"Anuja",3)  
r.enqueue(103,"janvahi",4)  
r.enqueue(104,"durva",2)  
r.enqueue(105,"nandini",1)

r.print()    

# r.count_passenger()  
r.count_passenger()
r.dequeue()
r.count_passenger()
# r.count_passenger()

r.search_id(102)

r.update_id(102)

r.max_ticket()

r.min_ticket()
        