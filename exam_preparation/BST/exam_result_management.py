class Node:
    def __init__(self,score):
        self.left=None
        self.score=score
        self.right=None
    
class exam_Score:
    def __init__(self):
        self.root=None
        self.count=0
    
    #question 1
    def insert(self,newnode):
        if self.root is None:
            self.root=newnode
            return
        else:
            temp=self.root
            while temp:
                if newnode.score < temp.score:
                    if temp.left is None:
                        temp.left=newnode
                        return 
                    else:
                        temp=temp.left
                        
                elif newnode.score > temp.score:
                    if temp.right is None:
             
                        temp.right=newnode
                        return
                    else:
                        temp=temp.right
    
    #question 2
    def inorder(self,temp):
        if temp is None:
            return
        else:
            self.inorder(temp.left)
            print(temp.score,end=" ")
            self.count+=1
            self.inorder(temp.right)
     
    # highest and lowest score        
    def highest_lowest(self):
        temp=self.root
        while temp.left:
            temp=temp.left
        print("\nLowest Score:",temp.score)
        
        temp=self.root
        while temp.right:
            temp=temp.right
        print("Highest SCore:",temp.score)
    
    # count all students
    def count_student(self,temp):
        if temp is None:
            return 0
      
        count=0
        if temp.score > 50:
                count=1
        return (count+self.count_student(temp.left)+self.count_student(temp.right))
    
    # search score in tree
    def search_score(self,score_search):
        temp=self.root
        while temp:
            if temp.score == score_search:
                print("Score found:",temp.score)
                return
            elif score_search < temp.score:
                temp=temp.left
            else:
                temp=temp.right
        print("Score not found")
    
    # average score calculate    
    def average(self,temp):
        if temp is None:
            return (0,0)
        left_sum,left_count=self.average(temp.left)
        
        right_sum,right_count=self.average(temp.right)
        
        total=left_sum+right_sum+temp.score
        count=left_count+right_count+1
        return (total,count)
    
                  
e=exam_Score()
e.insert(Node(45)) 
e.insert(Node(78))
e.insert(Node(32))
e.insert(Node(89))
e.insert(Node(56))
e.insert(Node(92))
e.insert(Node(67))
e.insert(Node(34))
e.insert(Node(85))
e.insert(Node(73))
e.insert(Node(61))
e.insert(Node(98))

e.inorder(e.root)

e.highest_lowest()

print("Count of student scoring above 50:",e.count_student(e.root))

e.search_score(61)

# calcualte average score
total,count=e.average(e.root)

if count > 0:
    print("Total:",total)
    print("Studetns:",count)
    print("\nAverage Score:",total/count)
else:
    print("\nTree is empty")             
                
                           
                    
           