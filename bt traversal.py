# DFS recursive

# preorder

from collections import deque


def preoder(root):
    if not root:
        return
    print(root.val)
    preorder(root.left)
    preorder(root.right)


def inorder(root):
    if not root:
        return
    inorder(root.left)
    print(root.val)
    inorder(root.right)


def postorder(root):
    if not root:
        return
    postorder(root.left)
    postorder(root.right)
    print(rool.val)


# DFS iterative

# preorder

stack = [root]
while stack:
    node = stack.pop()
    print(node.val)
    if node.right:
        stack.append(node.right)
    if node.left:
        stack.append(node.left)

# inorder

stack = []
curr = root
while stack or curr:
    while curr:
        stack.append(curr.val)
        curr = curr.left
    curr = stack.pop()
    print(curr.val)
    curr = curr.right

# BFS -queue

queue = deque(root)
while queue:
    node = queue.popleft()
    print(node.val)
    if node.left:
        queue.append(node.left)
    if node.right:
        queue.append(node.right)
