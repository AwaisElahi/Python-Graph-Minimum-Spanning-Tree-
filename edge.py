#Awais Elahi
#21/02/25

#Creating Edge class and instantiating class objects (start/end coordinates and distance between them).
class Edge:
    def __init__(self, start, end, distance):
        self.start = start
        self.end = end
        self.distance = distance

    #Modifying how the object is displayed as a string, to be more readable.
    def __str__(self):
        return f"{self.start}({self.end}, distance = {self.distance})"