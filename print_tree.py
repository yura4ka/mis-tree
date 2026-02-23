import networkx as nx
import matplotlib.pyplot as plt


def hierarchy_pos(G, root, width=1.0, vert_gap=0.2, vert_loc=0, xcenter=0.5):
    def _hierarchy_pos(G, root, left, right, vert_loc, pos, parent=None):
        pos[root] = ((left + right) / 2, vert_loc)
        children = list(G.neighbors(root))
        if parent is not None:
            children.remove(parent)
        if len(children) != 0:
            dx = (right - left) / len(children)
            nextx = left
            for child in children:
                pos = _hierarchy_pos(
                    G, child, nextx, nextx + dx, vert_loc - vert_gap, pos, root
                )
                nextx += dx
        return pos

    return _hierarchy_pos(G, root, 0, width, vert_loc, {})


def visualize_tree(adj_list, highlight, root=0):
    G = nx.Graph()

    # Add edges from adjacency list
    for node, neighbors in enumerate(adj_list):
        for neighbor in neighbors:
            G.add_edge(node, neighbor)

    # Use spring layout for positioning
    pos = hierarchy_pos(G, root)

    # Draw the graph
    colors = ["lightcoral" if node in highlight else "lightblue" for node in G.nodes()]
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=colors,
        node_size=2000,
        font_size=12,
        font_weight="bold",
        edge_color="gray",
    )

    plt.title("Tree Visualization")
    plt.show()
