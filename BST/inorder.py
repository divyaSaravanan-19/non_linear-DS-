class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

#function to insert node in BST
def insert(root,key):
    if root is None:
        return Node(key)
    if key<root.data:
        root.left=insert(root.left,key)
    else:
        root.right=insert(root.right,key)
    return root

#Function for inorder treversal (to check BST)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end=" ")
        inorder(root.right)

#create BST
root=None
values=[10,5,15,2,7,20]

for v in values:
    root=insert(root,v)
#Output inorder traversal
print("Inorder Traversal (sorted BST):" )
inorder(root)