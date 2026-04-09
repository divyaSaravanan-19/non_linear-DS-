class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def preorder(root):
     if root:
         print(root.data,end=" ")
         preorder(root.left)
         preorder(root.right)
         

#Create Tree 
root=Node(10)
root.left=Node(5)
root.right=Node(12)
root.left.left=Node(4)
root.left.right=Node(15)


print("Preorder Treaversal(Numbers):")
preorder(root)
print("\n")