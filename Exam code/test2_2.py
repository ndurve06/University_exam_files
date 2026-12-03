def build(values):
    bst = BST()
    for value in values:
        bst.insert(value)
    return bst

def to_list(bst):
    output = []
    bst.inorder_traversal(bst.root, output)
    return output

def preorder_list(node):
    if node is None:
        return []
    return [node.value] + preorder_list(node.left) + preorder_list(node.right)

class Node:
    def __init__(self, target):
        self.left = None
        self.right = None
        self.value = target

class BST:
    def __init__(self):
        self.root = None
    
    def insert(self, target):
        if self.root is None:
            self.root = Node(target)
        else:
            self._insert(self.root, target)
    def _insert(self, current_node, target):
        if target < current_node.value:
            if current_node.left is None:
                current_node.left = Node(target)
            else:
                self._insert(current_node.left, target)
        elif target > current_node.value:
            if current_node.right is None:
                current_node.right = Node(target)
            else:
                self._insert(current_node.right, target)
        else:
            print("target value already in the BST!")
        
    def preorder(self):
        self._preorder(self.root)
        print() 
    def _preorder(self, current_node):
        if current_node is not None:
            print(current_node.value, end=' ')
            self._preorder(current_node.left)
            self._preorder(current_node.right)
    
    def preorder_iter(self):
        if not self.root:
            return []
        stack, output = [self.root], []
        while stack:
            node = stack.pop()
            if node:
                output.append(node.value)
                if node.right:
                    stack.append(node.right)
                if node.left:
                    stack.append(node.left)
        return output
    
    def search(self, target):
        return self._search(self.root, target)
    def _search(self, current_node, target):
        if current_node is None:
            print(current_node)
            return False
        if target == current_node.value:
            print(current_node.value)
            return True
        elif target < current_node.value:
            print(current_node.value)
            return self._search(current_node.left, target)
        else:
            print(current_node.value)
            return self._search(current_node.right, target)

        

bst = build([10, 5, 15, 3, 7, 12, 18])
print(bst.preorder_iter())
bst.search(12)

print()
bst2 = build([10, 4, 15, 2, 6, 13, 17, 14])
print(bst2.preorder_iter())
bst2.search(14)