class Node:
    def __init__(self,value):
        self.left=None
        self.value=value
        self.right=None
        
class BST:
    def __init__(self):
        self.root=None
        self.count=0
        
    def insert(self,newnode):
        if self.root is None:
            self.root=newnode
            return
        else:
            temp=self.root
            while True:
                if newnode.value < temp.value:
                    if temp.left is None:
                        temp.left=newnode
                        return
                    else:
                        temp=temp.left
                elif newnode.value > temp.value:
                    if temp.right is None:
                        temp.right=newnode
                        return
                    else:
                        temp=temp.right
    
    def inorder(self,temp):
        if temp is None:
            return
        else:
            self.inorder(temp.left)
            print(temp.value,end=" ")
            # self.count+=1
            self.inorder(temp.right)
            
    def preorder(self,temp):
        if temp is None:
            return
        else:
            print(temp.value,end=" ")
            if temp.left is None and temp.right is None:
                self.count+=1
            self.preorder(temp.left)
            self.preorder(temp.right)
    
    def postorder(self,temp):
        if temp is None:
            return
        else:
            self.preorder(temp.left)
            self.preorder(temp.right)
            print(temp.value,end=" ")
            if temp.left is not None or temp.right is not None:
                self.count+=1
      
    def min_max(self):
        temp=self.root 
        while temp.left:
            temp=temp.left
        print("minimum value:",temp.value)
       
        
        temp=self.root
        while temp.right:
            temp=temp.right
        print("maximum vlaue:",temp.value)
      
         
b=BST()
b.insert(Node(10))
b.insert(Node(40))
b.insert(Node(5))
b.insert(Node(25))
b.insert(Node(58))
b.insert(Node(-3))
# b.inorder(b.root)
# print("\ntotal nodes:",b.count)

# b.preorder(b.root)
# print("\n leaf nodes count:",b.count)

b.postorder(b.root)
print("\n non leaf nodes count:",b.count)

b.min_max()
        
                        
                    
                
                
            
                