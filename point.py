#Awais Elahi
#21/02/25

#Creating Point class and instantiating objects (x and y coordinates).
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Modifying how the object is displayed as a string, to be more readable.
    def __str__(self):
        return f"{self.x}({self.y})"