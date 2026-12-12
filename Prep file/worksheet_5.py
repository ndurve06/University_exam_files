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
    def __init__(self, key):
        self.left = None
        self.right = None
        self.value = key

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert(self.root, key)
    def _insert(self, current_node, key):
        if key < current_node.value:
            if current_node.left is None:
                current_node.left = Node(key)
            else:
                self._insert(current_node.left, key)
        elif key > current_node.value:
            if current_node.right is None:
                current_node.right = Node(key)
            else:
                self._insert(current_node.right, key)
        else:
            print("Key value already in the BST!")

    def search(self, key):
        return self._search(self.root, key)
    def _search(self, current_node, key):
        if current_node is None:
            return False
        if key == current_node.value:
            return True
        elif key < current_node.value:
            return self._search(current_node.left, key)
        else:
            return self._search(current_node.right, key)

    def delete(self, key):
        self.root = self._delete(self.root, key)
    def _delete(self, current_node, key):
        if current_node is None:
            return current_node

        if key < current_node.value:
            current_node.left = self._delete(current_node.left, key)
        elif key > current_node.value:
            current_node.right = self._delete(current_node.right, key)
        else:
            if current_node.left is None:
                temp = current_node.right
                current_node = None
                return temp
            elif current_node.right is None:
                temp = current_node.left
                current_node = None
                return temp
            temp = self._min_value_node(current_node.right)
            current_node.value = temp.value
            current_node.right = self._delete(current_node.right,temp.value)

        return current_node

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def inorder(self):
        self._inorder(self.root)
        print()
    def _inorder(self, current_node):
        if current_node is not None:
            self._inorder(current_node.left)
            print(current_node.value, end=' ')
            self._inorder(current_node.right)

    def preorder(self):
        self._preorder(self.root)
        print() 
    def _preorder(self, current_node):
        if current_node is not None:
            print(current_node.value, end=' ')
            self._preorder(current_node.left)
            self._preorder(current_node.right)

    def postorder(self):
        self._postorder(self.root)
        print() 
    def _postorder(self, current_node):
        if current_node is not None:
            self._postorder(current_node.left)
            self._postorder(current_node.right)
            print(current_node.value, end=' ')

    def bft(self):
        result = []
        queue = [self.root]
        while queue:
            current_node = queue.pop(0)
            if current_node:
                result.append(current_node.value)
                queue.append(current_node.left)
                queue.append(current_node.right)
        print(result)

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
        print(output)

    def inorder_iter(self):
        stack, output = [], []
        current = self.root
        while current or stack:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            output.append(current.value)
            current = current.right
        print(output)

    def postorder_iter(self):
        if not self.root:
            return []
        stack1, stack2 = [self.root], []
        while stack1:
            node = stack1.pop()
            stack2.append(node)
            if node.left:
                stack1.append(node.left)
            if node.right:
                stack1.append(node.right)
        output = []
        while stack2:
            node = stack2.pop()
            output.append(node.value)
        print(output)

    def count_nodes(self):
        return self._count_nodes(self.root)
    def _count_nodes(self, current_node):
        if current_node is None:
            return 0
        return 1 + self._count_nodes(current_node.left) + self._count_nodes(current_node.right)

    def count_leaf_nodes(self):
        return self._count_leaf_nodes(self.root)
    def _count_leaf_nodes(self, current_node):
        if current_node is None:
            return 0
        if current_node.left is None and current_node.right is None:
            return 1
        return self._count_leaf_nodes(current_node.left) + self._count_leaf_nodes(current_node.right)

    def are_identical(self, other_tree):
        return self._are_identical(self.root, other_tree.root)
    def _are_identical(self, node_a, node_b):
        if node_a is None and node_b is None:
            return True
        if node_a is None or node_b is None:
            return False
        if node_a.value != node_b.value:
            return False
        return (self._are_identical(node_a.left, node_b.left) and self._are_identical(node_a.right, node_b.right))

    def inorder_traversal(self, node, nodes):
        if node is not None:
            self.inorder_traversal(node.left, nodes)
            nodes.append(node.value)
            self.inorder_traversal(node.right, nodes)

    def sorted_list_to_bst(self, nodes):
        if not nodes:
            return None
        mid = len(nodes) // 2
        root = Node(nodes[mid])
        root.left = self.sorted_list_to_bst(nodes[:mid])
        root.right = self.sorted_list_to_bst(nodes[mid+1:])
        return root

    def balance_bst(self):
        nodes = []
        self.inorder_traversal(self.root, nodes)
        self.root = self.sorted_list_to_bst(nodes)

    def height(self):
        return self._height(self.root)
    def _height(self, root):
        if root is None:
            return 0
        return max(self._height(root.left), self._height(root.right)) + 1

    def range_sum(self, low, high):
        return self._range_sum(self.root, low, high)
    def _range_sum(self, node, low, high):
        if node is None:
            return 0
        if node.value < low:
            return self._range_sum(node.right, low, high)
        if node.value > high:
            return self._range_sum(node.left, low, high)
        return (node.value
                + self._range_sum(node.left, low, high)
                + self._range_sum(node.right, low, high))

    def sum_nodes(self):
        return self._sum_nodes(self.root)
    def _sum_nodes(self, current_node):
        if current_node is None:
            return 0
        return (current_node.value
                + self._sum_nodes(current_node.left)
                + self._sum_nodes(current_node.right))

    def is_valid_bst(self):
        return self._is_valid_bst(self.root, None, None)

    def _is_valid_bst(self, node, low, high):
        if node is None:
            return True
        if low is not None and node.value <= low:
            return False
        if high is not None and node.value >= high:
            return False
        return (self._is_valid_bst(node.left, low, node.value) and self._is_valid_bst(node.right, node.value, high))

    def kth_smallest(self, k):
        stack = []
        current = self.root
        while current or stack:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            k -= 1
            if k == 0:
                return current.value
            current = current.right
        return None

    def is_balanced(self):
        return self._check(self.root) != -1

    def _check(self, node):
        if node is None:
            return 0
        left_h = self._check(node.left)
        if left_h == -1:
            return -1
        right_h = self._check(node.right)
        if right_h == -1:
            return -1
        if abs(left_h - right_h) > 1:
            return -1
        return 1 + max(left_h, right_h)

    def largest_value_in_bst(self):
        current = self.root
        while current.right is not None:
            current = current.right

        return current.value

    def smallest_value_in_bst(self):
        current = self.root
        while current.left is not None:
            current = current.left
        
        return current.value

    def nth_largest_value_in_bst(self, n):
        if n <= 0:
            return None
        stack = []
        current = self.root
        while current or stack:
            while current:
                stack.append(current)
                current = current.right
            current = stack.pop()
            n -= 1
            if n == 0:
                return current.value
            current = current.left
        return None

    def nodes_with_one_child(self):
        current = self.root
        counter = 0
        stack = []
        while current or stack:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()

            if (current.left is None) != (current.right is None):
                counter += 1 
            current = current.right
        return counter

    def count_greater(self, n):
        counter = 0
        stack = []
        current = self.root
        while current or stack:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            if current.value > n:
                counter += 1
            current = current.right
        return counter

    def sum_leaf_nodes(self):
        def helper(current_node):
            if current_node is None:
                return 0
            if current_node.left is None and current_node.right is None:
                return current_node.value
            return helper(current_node.left) + helper(current_node.right)
        return helper(self.root)


bsta = build([10, 5, 15, 18, 3, 7])
print(bsta.largest_value_in_bst())
print(bsta.smallest_value_in_bst())
print(bsta.nodes_with_one_child())
print(bsta.count_greater(7))
print(bsta.sum_leaf_nodes())


"""bst = BST()
bst.insert(10)
bst.insert(5)
bst.insert(15)
bst.insert(18)
bst.insert(3)
bst.insert(7)
print(bst.range_sum(7, 15))
print()
print(bst.sum_nodes())
print()
print(bst.is_valid_bst())
bst.root.left.left = Node(6)
print(bst.is_valid_bst())

bst2 = build([5, 3, 8, 2, 4, 9])
print(bst2.kth_smallest(1))
print(bst2.kth_smallest(8))

bst3 = build([4, 2, 6, 1, 3, 5, 7])
print(bst3.is_balanced())

bst4 = build([1, 2, 3])
print(bst4.is_balanced())
bst4.balance_bst()
print(bst4.is_balanced())"""


"""bst = BST()
bst.insert(50)
bst.insert(30)
bst.insert(20)
bst.insert(40)
bst.insert(70)
bst.insert(60)
bst.insert(80)
print("Inorder traversal:")
bst.inorder()
print("Preorder traversal:")
bst.preorder()
print("Postorder traversal:")
bst.postorder()
print("Breadth-first traversal:")
bst.bft()
print("Is 40 in the tree?", bst.search(40))
print("Is 100 in the tree?", bst.search(100))
print("Deleting 20")
bst.delete(20)
print("Inorder traversal after deleting 20:")
bst.inorder()

print("Iterative inorder traversal:")
bst.inorder_iter()
print("Iterative preorder traversal:")
bst.preorder_iter()
print("Iterative postorder traversal:")
bst.postorder_iter()

print("Number of nodes in the BST:", bst.count_nodes())

print("Number of leaf nodes in the BST:", bst.count_leaf_nodes())

bst1 = BST()
bst1.insert(1)
bst1.insert(2)
bst1.insert(3)
bst2 = BST()
bst2.insert(2)
bst2.insert(3)
bst2.insert(1)
bst3 = BST()
bst3.insert(1)
bst3.insert(2)
bst3.insert(3)
print("The BST 1 and BST 2 are identical? ", bst1.are_identical(bst2))
print("The BST 1 and BST 3 are identical? ", bst1.are_identical(bst3))

bst = BST()
bst.insert(1)
bst.insert(2)
bst.insert(3)
bst.insert(4)
bst.insert(5)
bst.insert(6)
print("Height of the BST before operations:", bst.height())
print("Preorder traversal:")
bst.preorder()
bst.balance_bst()
print("Height of the BST after operations:", bst.height())
print("Preorder traversal:")
bst.preorder()"""