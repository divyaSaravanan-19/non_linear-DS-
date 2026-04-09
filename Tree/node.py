class Node:
    def __init__(self,data):
        self.data=data  #store data
        self.left=None  #left child
        self.right=None  #roght child

#create single node
n1=Node(10)
print(n1.data)