import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key
        self.color = "#000000"
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            lx = x - 1 / 2 ** layer
            pos[node.left.id] = (lx, y - 1)
            add_edges(graph, node.left, pos, lx, y - 1, layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            rx = x + 1 / 2 ** layer
            pos[node.right.id] = (rx, y - 1)
            add_edges(graph, node.right, pos, rx, y - 1, layer + 1)

def draw_tree(root, title):
    graph = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(graph, root, pos)

    colors = [data["color"] for _, data in graph.nodes(data=True)]
    labels = {node: data["label"] for node, data in graph.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(graph, pos, labels=labels, node_color=colors, node_size=2500, arrows=False)
    plt.show()

def generate_colors(n):
    colors = []
    for i in range(n):
        intensity = int(255 * (i + 1) / n)
        colors.append(f"#{intensity:02x}{intensity:02x}ff")
    return colors

def dfs(root):
    order = []
    def traverse(node):
        if not node:
            return
        order.append(node)
        traverse(node.left)
        traverse(node.right)
    traverse(root)
    return order

def bfs(root):
    order = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return order

root = Node(0)
root.left = Node(4)
root.right = Node(1)
root.left.left = Node(5)
root.left.right = Node(10)
root.right.left = Node(3)

dfs_nodes = dfs(root)
dfs_colors = generate_colors(len(dfs_nodes))
for node, color in zip(dfs_nodes, dfs_colors):
    node.color = color
draw_tree(root, "DFS Traversal")

bfs_nodes = bfs(root)
bfs_colors = generate_colors(len(bfs_nodes))
for node, color in zip(bfs_nodes, bfs_colors):
    node.color = color
draw_tree(root, "BFS Traversal")
