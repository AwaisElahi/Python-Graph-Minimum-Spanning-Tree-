#Awais Elahi
#21/02/25

#Importing required modules/packages.
import math
import matplotlib.pyplot as plt
from hashlib import sha256

#Importing classes from other project files.
from point import Point
from edge import Edge
from graph import Graph

#Defining Distance function, which is a calculation using two sets of two coordinates.
def Distance(p1, p2):
    return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2)

'''Defining Neighbours function which loops through all points and returns all neighbours 
(defined as under a chosen distance and not itself, i.e >0) and adds them to an empty list called "result". '''
def Neighbours(origin, distance, points):
    result = []
    for point in points:
        D = Distance(origin, point)
        if D <= distance and D > 0:
            result.append(Edge(origin, point, D))
    return result



'''Defining a function to check for duplicate edges (the line between two points) by checking if the start point 
for one edge is the same as the end point for another edge (and vice versa) for all edges in the list of edges.
Any returned results will be duplicate edges but going in the reverse direction (B to A instead of A to B.) '''
def edge_exists(edge, egdes):
    results = False
    for e in edges:
        if same_point(e.start, edge.end) and same_point(e.end, edge.start):
            results = True
    return results

#Defining a function to check if two coordinates are the same, that will be used as part of the above function.
def same_point(point1, point2):
    return point1.x == point2.x and point1.y == point2.y

#Setting the y coordinate list using the provided values.
y_list = [20,93,72,35,54,95,25,37,29,72,65,66,49,43,35,61,97,66,64,22,83,69,19,21,69,40,35,81,15,41,74,12,3,65,31,12,48,68,41,40,99,13,70,30,20,35,84,96,1,93,61,83,24,27,93,86,96,43,10,51,27,87,40,35,83,44,15,89,71,79,25,84,43,49,66,0,88,80,4,3,74,10,41,45,75,34,41,44,50,99,41,37,26,6,94,94,76,48,32,42]

#Setting the x coordinate list using generated values of 1 to 100.
x_list = [i for i in range(1, 101)]

#Creating a concatenated string of all y coordinates.
y_string = ''.join(str(y) for y in y_list)

#Printing the concatenated string of y coordinates.
print (y_string)

#Using a SHA256 checksum on the concatenated string of y coordinates and printing the output.
print(sha256(y_string.encode('utf-8')).hexdigest())

#Making a new list of paired x and y coordinates and printing the output.
p_list = list(zip(x_list, y_list))
print (p_list)

#Creating a list of Points objects using the x/y pairs.
objects = [Point(x, y) for x, y in p_list]

#Settings an empty list of edges.
edges = []

'''For each point in the objects list, check for neighbours within 20 units of distance.
If the edge doesn't already exist, add it to the list of edges.'''
for point in objects:
    neighbours = Neighbours(point, 20, objects)
    for neighbour in neighbours:
        if not edge_exists(neighbour, edges):
            edges.append(neighbour)

#Printing each edge in the list of edges
for edge in edges:
    print(edge)

g = Graph(100)
for edge in edges: #adding every edge to graph object
    g.add_edge(edge.start.x-1, edge.end.x-1, edge.distance) #subtracting 1 to match array index positions, as it starts from 0 not 1

mst = g.kruskal_mst()
for u, v, weight in mst: #u starting coordinate, v = ending coordinate, of edges
    x =[objects[u].x, objects[v].x] #getting x coordinates for start and end of edge
    y = [objects[u].y, objects[v].y] #getting y coordinates for start and end of edge
    plt.plot(x, y, marker = 'o', color = 'b', markerfacecolor = 'r') #plotting MST and formatting appearance
    print(f"Edge: {u} - {v}, Weight: {weight}")

plt.show() #display the completed MST plot



