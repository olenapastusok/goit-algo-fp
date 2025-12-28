import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root, title=""):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

# --- Логіка генерації кольорів ---
def generate_colors(n):
    """Генерує список з n кольорів від темного до світлого у форматі HEX."""
    colors = []
    for i in range(n):
        # Розраховуємо яскравість (від 30 до 230, щоб не був зовсім чорним або білим)
        brightness = int(30 + (200 * i / (n if n > 1 else 1)))
        # Формуємо HEX-код для синього відтінку (можна змінити компоненти для іншого кольору)
        hex_color = f'#{brightness:02x}{brightness // 2 + 50:02x}f0'
        colors.append(hex_color)
    return colors

# --- Обхід у ширину (BFS) через чергу ---
def bfs_visualization(root):
    if not root:
        return
    
    queue = deque([root])
    visited_order = []
    
    while queue:
        node = queue.popleft()
        visited_order.append(node)
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
            
    colors = generate_colors(len(visited_order))
    for i, node in enumerate(visited_order):
        node.color = colors[i]

# --- Обхід у глибину (DFS) через стек ---
def dfs_visualization(root):
    if not root:
        return
    
    stack = [root]
    visited_order = []
    
    while stack:
        node = stack.pop()
        visited_order.append(node)
        
        # Додаємо спочатку правого нащадка, щоб лівий був зверху стеку
        # і оброблявся першим (стандартний порядок DFS)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
            
    colors = generate_colors(len(visited_order))
    for i, node in enumerate(visited_order):
        node.color = colors[i]

# --- Створення дерева ---
def create_sample_tree():
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)
    return root

# Візуалізація BFS
root_bfs = create_sample_tree()
bfs_visualization(root_bfs)
draw_tree(root_bfs, "BFS Traversal (Breadth-First Search)")

# Візуалізація DFS
root_dfs = create_sample_tree()
dfs_visualization(root_dfs)
draw_tree(root_dfs, "DFS Traversal (Depth-First Search)")