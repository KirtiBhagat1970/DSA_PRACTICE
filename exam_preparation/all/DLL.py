class Node:
    def init(self,s_id,s_name,status):
        self.s_id=s_id
        self.s_name=s_name
        self.status=status
        self.prev=None
        self.next=None

class College:
    def init(self):
        self.head=None

# 1. Add student at end
def add(self,newnode):
    if self.head is None:
        self.head=newnode
        return

    temp=self.head

    while temp.next:
        temp=temp.next

    temp.next=newnode
    newnode.prev=temp

# 2. Add student at beginning
def add_beginning(self,newnode):
    if self.head is None:
        self.head=newnode
        return

    newnode.next=self.head
    self.head.prev=newnode
    self.head=newnode

# 3. Insert student at specific position
def insert_node(self,pos,s_id,s_name,status):
    if pos<1:
        print("Invalid position")
        return

    newnode=Node(s_id,s_name,status)

    if pos==1:
        newnode.next=self.head

        if self.head is not None:
            self.head.prev=newnode

        self.head=newnode
        return

    temp=self.head
    curr_pos=1

    while curr_pos<pos-1 and temp is not None:
        temp=temp.next
        curr_pos+=1

    if temp is None:
        print("Invalid position")
        return

    newnode.next=temp.next
    newnode.prev=temp

    if temp.next is not None:
        temp.next.prev=newnode

    temp.next=newnode

# 4. Search student
def search(self,id):
    if self.head is None:
        print("Student list is empty")
        return

    temp=self.head

    while temp:
        if temp.s_id==id:
            print(temp.s_id,temp.s_name,temp.status)
            return

        temp=temp.next

    print("Student ID not found")

# 5. Update attendance
def update_attendance(self,id,status):
    if status.lower() not in ["present","absent"]:
        print("Invalid attendance status")
        return

    temp=self.head

    while temp:
        if temp.s_id==id:
            temp.status=status.capitalize()
            print("Attendance updated successfully")
            return

        temp=temp.next

    print("Student ID not found")

# 6. Delete student
def delete_node(self,id):
    if self.head is None:
        print("Student list is empty")
        return

    temp=self.head

    while temp:
        if temp.s_id==id:

            if temp.prev is not None:
                temp.prev.next=temp.next
            else:
                self.head=temp.next

            if temp.next is not None:
                temp.next.prev=temp.prev

            print("Student deleted successfully")
            return

        temp=temp.next

    print("Student ID not found")

# 7. Display forward
def display(self):
    if self.head is None:
        print("Student list is empty")
        return

    temp=self.head
    count=0

    while temp:
        print(temp.s_id,temp.s_name,temp.status)
        count+=1
        temp=temp.next

    print("Total students:",count)

# 8. Display backward
def reverse_display(self):
    if self.head is None:
        print("Student list is empty")
        return

    temp=self.head

    while temp.next:
        temp=temp.next

    print("Students in reverse order:")

    while temp:
        print(temp.s_id,temp.s_name,temp.status)
        temp=temp.prev

# 9. Count students
def count(self):
    temp=self.head
    count=0

    while temp:
        count+=1
        temp=temp.next

    print("Total students:",count)

# 10. Display absent students
def absent_student(self):
    if self.head is None:
        print("Student list is empty")
        return

    temp=self.head
    found=False

    while temp:
        if temp.status.lower()=="absent":
            print(temp.s_id,temp.s_name,temp.status)
            found=True

        temp=temp.next

    if found==False:
        print("No absent students")

# 11. Display present students
def present_student(self):
    if self.head is None:
        print("Student list is empty")
        return

    temp=self.head
    found=False

    while temp:
        if temp.status.lower()=="present":
            print(temp.s_id,temp.s_name,temp.status)
            found=True

        temp=temp.next

    if found==False:
        print("No present students")

# Main program

c=College()

c.add(Node(1,"Kirti","Present"))
c.add(Node(2,"Anuja","Absent"))
c.add(Node(3,"Nandini","Present"))
c.add(Node(4,"Janvi","Absent"))
c.add(Node(5,"Durva","Present"))

print("\nAll Students:")
c.display()

print("\nAdd at beginning:")
c.add_beginning(Node(6,"Priya","Present"))
c.display()

print("\nInsert at position 3:")
c.insert_node(3,7,"Sakshi","Absent")
c.display()

print("\nSearch Student:")
c.search(2)

print("\nUpdate Attendance:")
c.update_attendance(2,"Present")

print("\nDelete Student:")
c.delete_node(3)

print("\nAbsent Students:")
c.absent_student()

print("\nPresent Students:")
c.present_student()

print("\nCount Students:")
c.count()

print("\nReverse Display:")
c.reverse_display()