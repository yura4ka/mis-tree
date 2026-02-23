import sys
from print_tree import visualize_tree


def read_tree() -> list[list[int]]:
    lines = sys.stdin.read().strip().split("\n")
    n = int(lines[0])
    graph = [[] for _ in range(n)]

    for i in range(1, len(lines)):
        if lines[i].strip():
            children = list(map(lambda x: int(x) - 1, lines[i].split()))
            graph[i - 1] = children

    return graph


def mis_tree(graph: list[list[int]], root: int):
    dp = [[0, 0] for _ in range(len(graph))]

    def dfs(u: int, parent: int):
        include = 1
        exclude = 0

        for v in graph[u]:
            if v == parent:
                continue
            dfs(v, u)
            include += dp[v][0]
            exclude += max(dp[v][0], dp[v][1])

        dp[u][0] = exclude
        dp[u][1] = include

    def reconstruct(u: int, parent: int, parent_included: bool):
        take_u = not parent_included and dp[u][1] > dp[u][0]

        if take_u:
            result.add(u)

        for v in graph[u]:
            if v != parent:
                reconstruct(v, u, take_u)

    result = set()
    dfs(root, -1)
    reconstruct(root, -1, False)

    return max(dp[root]), result


def main():
    graph = read_tree()
    n, result = mis_tree(graph, 0)
    print("Number of nodes in the MIS:", n)
    print("Nodes in the MIS:", result)
    visualize_tree(graph, result, 0)


if __name__ == "__main__":
    main()
