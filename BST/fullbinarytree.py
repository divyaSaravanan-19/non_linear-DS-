#Node class
class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

#Function to count leaf nodes
def count_leaves(root):
    if root is None:
        return 0
    
    #if leaf node
    if root.left is None and root.right is None:
        return 1
    
    return count_leaves(root.left) + count_leaves(root.right)
root=Node("A")
root.left = Node("B")
root.right=Node("C")
root.left.left=Node("D")
root.left.right=Node("E")
root.right.left=Node("F")
root.right.right=Node("G")
print("leaf nodes:",count_leaves(root))