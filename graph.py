#Awais Elahi
#21/02/25
#Code and comments references:
#https://medium.com/@g.shevtsov1989/kruskals-algorithm-in-python-6ea4ff9137b1
#https://dev.to/theramoliya/python-kruskals-algorithm-for-minimum-spanning-trees-2bmb

'''Code for Kruskal's algorithm to find
Minimum Spanning Tree of a given connected,
undirected and weighted graph.'''

# Class to represent a graph
class Graph:
    def __init__(self, vertices):
        self.V = vertices # No. of vertices
        self.graph = [] # Default list to store graph

    # Function to add an edge to the graph
    def add_edge(self, u, v, w):
        self.graph.append([u, v, w])

    def kruskal_mst(self):
        def find(parent, i): # Function to find set of an element i (uses path compression technique)
            if parent[i] == i:
                return i
            return find(parent, parent[i])

        # Function that does union of two sets of x and y
        # (uses union by rank)
        def union(parent, rank, x, y):
            x_root = find(parent, x)
            y_root = find(parent, y)

            # Attach smaller rank tree under root of high rank tree
            # (Union by Rank)
            if rank[x_root] < rank[y_root]:
                parent[x_root] = y_root
            elif rank[x_root] > rank[y_root]:
                parent[y_root] = x_root

            # If ranks are same, then make one as root and increment
            # its rank by one
            else:
                parent[y_root] = x_root
                rank[x_root] += 1

        result = [] #This will store the resultant MST
        i = 0  # An index variable, used for sorted edges
        e = 0 # An index variable, used for result[]

        # Step 1: Sort all the edges in non-decreasing order of their weight
        self.graph = sorted(self.graph, key=lambda item: item[2])
        parent = [i for i in range(self.V)]
        rank = [0] * self.V

        # Number of edges to be taken is equal to V-1
        while e < self.V - 1:
            # Step 2: Pick the smallest edge and increment the index
            # for next iteration
            u, v, w = self.graph[i]
            i += 1
            x = find(parent, u)
            y = find(parent, v)

            # If including this edge does't cause cycle, include it
            # in result and increment the index of result for next edge
            if x != y:
                e += 1
                result.append([u, v, w])
                union(parent, rank, x, y)
            # Else discard the edge

        return result