class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def postorder(root):
     if root:
         postorder(root.left)
         postorder(root.right)
         print(root.data,end=" ")

#Create Tree 
root=Node(8)
root.left=Node(3)
root.right=Node(10)
root.left.left=Node(1)
root.left.right=Node(6)
root.right.right=Node(14)

print("Postorder Treaversal(Numbers):")
postorder(root)
print("\n")