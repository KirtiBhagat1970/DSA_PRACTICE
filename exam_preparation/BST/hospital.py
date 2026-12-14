class Node:
    def __init__(self,token):
        self.left=None
        self.token=token
        self.right=None

class Hospital:
    def __init__(self):
        self.root=None
    
    def insert(self,newnode):
        if self.root is None:
            self.root=newnode
            return
        
        temp=self.root
        while temp:
            if newnode.token < temp.token:
                if temp.left is None:
                    temp.left=newnode
                    return
                else:
                    temp=temp.left
            elif newnode.token > temp.token:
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
            print(temp.token)
            self.inorder(temp.right)
    
    def search(self,token_id):
        
        temp=self.root
        while temp:
            if temp.token==token_id:
                print(temp.token,"Found")
                return
            elif token_id < temp.token:
                temp=temp.left
            else:
                temp=temp.right
                
        print("Token not found")
        # if temp is None:
        #     print("Tree is empty")
        #     return
        
        # if temp.token==token_id:
        #     print("Eleemnt found")
        #     return
        # elif temp.token < token_id:
        #     return self.search(temp.left,token_id)
        # else:
        #     return self.search(temp.right,token_id)
            
                      
h=Hospital()
h.insert(Node(50)) 
h.insert(Node(30))  
h.insert(Node(70))  
h.insert(Node(20))    
h.insert(Node(40))  
h.insert(Node(60))  
h.insert(Node(80))  
h.insert(Node(10))  

h.inorder(h.root)

h.search(40)
        
            
            
        