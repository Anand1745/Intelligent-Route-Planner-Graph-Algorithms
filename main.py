import heapq
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt


class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, w):

        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append((v, w))
        self.graph[v].append((u, w))

    def display_graph(self):

        print("\nAdjacency List:\n")

        for node in self.graph:
            print(node, "->", self.graph[node])

    def bfs(self, start):

        visited = set()
        queue = deque([start])

        print("\nBFS Traversal:")

        while queue:

            node = queue.popleft()

            if node not in visited:

                print(node, end=" ")

                visited.add(node)

                for neighbor, _ in self.graph[node]:

                    if neighbor not in visited:
                        queue.append(neighbor)

        print()

    def dfs_util(self, node, visited):

        visited.add(node)

        print(node, end=" ")

        for neighbor, _ in self.graph[node]:

            if neighbor not in visited:
                self.dfs_util(neighbor, visited)

    def dfs(self, start):

        visited = set()

        print("\nDFS Traversal:")

        self.dfs_util(start, visited)

        print()

    def dijkstra(self, start):

        distances = {
            node: float('inf')
            for node in self.graph
        }

        previous = {
            node: None
            for node in self.graph
        }

        distances[start] = 0

        pq = [(0, start)]

        while pq:

            current_distance, current_node = heapq.heappop(pq)

            if current_distance > distances[current_node]:
                continue

            for neighbor, weight in self.graph[current_node]:

                distance = current_distance + weight

                if distance < distances[neighbor]:

                    distances[neighbor] = distance

                    previous[neighbor] = current_node

                    heapq.heappush(
                        pq,
                        (distance, neighbor)
                    )

        return distances, previous

    def shortest_path(self, start, end):

        distances, previous = self.dijkstra(start)

        path = []

        current = end

        while current:

            path.append(current)

            current = previous[current]

        path.reverse()

        return path, distances[end]

    def visualize(self):

        G = nx.Graph()

        for node in self.graph:

            for neighbor, weight in self.graph[node]:

                G.add_edge(node, neighbor, weight=weight)

        pos = nx.spring_layout(G)

        labels = nx.get_edge_attributes(G, 'weight')

        nx.draw(
            G,
            pos,
            with_labels=True,
            node_size=2500
        )

        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels=labels
        )

        plt.title("Intelligent Route Planner")

        plt.show()


def create_city_graph():

    g = Graph()

    g.add_edge("A", "B", 4)
    g.add_edge("A", "C", 2)
    g.add_edge("B", "D", 5)
    g.add_edge("C", "D", 8)
    g.add_edge("C", "E", 10)
    g.add_edge("D", "E", 2)
    g.add_edge("D", "F", 6)
    g.add_edge("E", "F", 3)

    return g


def main():

    graph = create_city_graph()

    graph.display_graph()

    graph.bfs("A")

    graph.dfs("A")

    source = input("\nEnter Source: ")
    destination = input("Enter Destination: ")

    path, distance = graph.shortest_path(
        source,
        destination
    )

    print("\n===== ROUTE SUMMARY =====")

    print(
        "Shortest Path:",
        " -> ".join(path)
    )

    print(
        "Total Distance:",
        distance,
        "km"
    )

    graph.visualize()


if __name__ == "__main__":
    main()